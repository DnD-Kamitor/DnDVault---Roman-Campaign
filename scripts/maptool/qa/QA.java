import java.awt.*;
import javax.swing.*;
import java.nio.file.*;
import java.util.*;
import net.rptools.maptool.client.*;
import net.rptools.maptool.client.ui.zone.renderer.ZoneRenderer;
import net.rptools.maptool.server.ServerConfig;
import net.rptools.maptool.server.ServerPolicy;
import net.rptools.maptool.model.*;
import net.rptools.maptool.model.player.*;

/** QA harness: polls <out>/cmd.txt; each new line is a command. Results -> stdout "QA ..." and <out>/ack (line count). */
public class QA {
  static String out; static int port = Integer.getInteger("qa.port", 51320);
  static void ui(Runnable r) { try { EventQueue.invokeAndWait(r); } catch (Throwable t) { log("UIERR " + t); } }
  static void log(String s) { System.out.println("QA " + s); System.out.flush(); }
  static ZoneRenderer zr(String name) { for (ZoneRenderer r : MapTool.getFrame().getZoneRenderers()) if (r.getZone().getName().equals(name)) return r; return null; }
  static void texts(Component c, StringBuilder sb) {
    if (c instanceof JLabel) sb.append(((JLabel) c).getText()).append(" | ");
    if (c instanceof javax.swing.text.JTextComponent) sb.append(((javax.swing.text.JTextComponent) c).getText()).append(" | ");
    if (c instanceof AbstractButton) sb.append("[btn ").append(((AbstractButton) c).getText()).append("] ");
    if (c instanceof Container) for (Component k : ((Container) c).getComponents()) texts(k, sb);
  }
  static void exec(String line) {
    String[] p = line.split(" ", 2); String c = p[0]; String a = p.length > 1 ? p[1] : "";
    switch (c) {
      case "server": ui(() -> { try {
          ServerConfig cfg = new ServerConfig("ChrisGM", "gmpw", "plpw", port, "", "localhost", false, false);
          Campaign cp = MapTool.getCampaign(); MapTool.disconnect(); MapTool.stopServer();
          ServerPolicy pol = new ServerPolicy(); pol.setUseStrictTokenManagement(a.contains("strict")); pol.setAutoRevealOnMovement(true); pol.setRestrictedImpersonation(true); pol.setPlayersCanRevealVision(true); log("policy strict=" + pol.useStrictTokenManagement());
          MapTool.startServer("ChrisGM", cfg, false, pol, cp,
            PlayerDatabaseFactory.getDefaultPlayerDatabase("plpw", "gmpw"), new LocalPlayer("ChrisGM", Player.Role.GM, "gmpw"));
          log("server started"); } catch (Throwable t) { log("ERR " + t); } }); break;
      case "connect": ui(() -> { try { String[] q = a.split("\\|");  // NAME or NAME|PORT|PASSWORDFILE (a real server's player password, read from a local file, never logged)
          String cn = q[0].isEmpty() ? "Player1" : q[0]; int cp = q.length > 1 ? Integer.parseInt(q[1]) : port; String pw = q.length > 2 ? Files.readString(Paths.get(q[2])).trim() : "plpw";
          AppActions.connectToServer(cn, pw, new RemoteServerConfig.Socket("localhost", cp)); log("connect called"); } catch (Throwable t) { log("ERR " + t); } }); break;
      case "map": ui(() -> { ZoneRenderer r = zr(a); if (r == null) log("nomap " + a); else { MapTool.getFrame().setCurrentZoneRenderer(r); log("map " + a); } }); break;
      case "center": ui(() -> { String[] q = a.split(" "); ZoneRenderer r = MapTool.getFrame().getCurrentZoneRenderer();
          r.setScale(Double.parseDouble(q[2])); r.centerOn(new ZonePoint(Integer.parseInt(q[0]), Integer.parseInt(q[1]))); r.repaint(); log("center " + a); }); break;
      case "cmd": ui(() -> { try { MapTool.getFrame().getCommandPanel().commitCommand(a); log("cmd ok"); } catch (Throwable t) { log("ERR " + t); } }); break;
      case "macro": EventQueue.invokeLater(() -> { try { String[] q = a.split("\\|");
          ZoneRenderer r = zr(q[0]); if (r != MapTool.getFrame().getCurrentZoneRenderer()) MapTool.getFrame().setCurrentZoneRenderer(r);
          Token t = r.getZone().getTokenByName(q[1]); if (t == null) { log("notoken " + q[1]); return; }
          for (MacroButtonProperties m : t.getMacroList(true)) { String lb = m.getLabel() == null ? "" : m.getLabel().replaceAll("<[^>]+>", "").trim();
            if (lb.startsWith(q[2])) { m.executeMacro(t.getId()); log("macro ran " + a); return; } }
          log("nomacro " + a); } catch (Throwable t) { log("ERR " + t); } }); break;
      case "macros": ui(() -> { String[] q = a.split("\\|"); Token t = zr(q[0]).getZone().getTokenByName(q[1]); StringBuilder sb = new StringBuilder();
          if (t != null) for (MacroButtonProperties m : t.getMacroList(true)) sb.append(m.getLabel()).append(" ; "); log("macros " + sb); }); break;
      case "select": ui(() -> { ZoneRenderer r = MapTool.getFrame().getCurrentZoneRenderer(); Token t = r.getZone().getTokenByName(a); if (t == null) { log("notoken"); return; }
          r.centerOnAndSetSelected(t); log("selected " + a); }); break;
      case "chat": ui(() -> { try { Files.writeString(Paths.get(out, a), MapTool.getFrame().getCommandPanel().getMessageHistory()); log("chat " + a); } catch (Throwable t) { log("ERR " + t); } }); break;
      case "clearchat": ui(() -> { try { MapTool.getFrame().getCommandPanel().clearMessagePanel(); log("cleared"); } catch (Throwable t) { log("ERR " + t); } }); break;
      case "windows": ui(() -> { for (Window w : Window.getWindows()) if (w.isShowing()) { StringBuilder sb = new StringBuilder(); texts(w, sb);
          String ti = (w instanceof Frame) ? ((Frame) w).getTitle() : (w instanceof Dialog) ? ((Dialog) w).getTitle() : "";
          log("WIN '" + ti + "' " + w.getClass().getSimpleName() + " " + w.getBounds() + " :: " + sb.toString().replace("\n", " ").substring(0, Math.min(300, sb.length()))); } }); break;
      case "closedialogs": ui(() -> { for (Window w : Window.getWindows()) if (w instanceof Dialog && w.isShowing()) { log("closing " + ((Dialog) w).getTitle()); w.setVisible(false); w.dispose(); } }); break;
      case "link": ui(() -> { java.util.regex.Matcher mm = java.util.regex.Pattern.compile("href=\"(macro://[^\"]*" + a + "[^\"]*)\"").matcher(MapTool.getFrame().getCommandPanel().getMessageHistory());
          String h = null; while (mm.find()) h = mm.group(1).replace("&amp;", "&");
          if (h == null) { log("nolink"); return; } log("runlink " + h); try { net.rptools.maptool.client.functions.MacroLinkFunction.runMacroLink(h); } catch (Throwable t) { log("ERR " + t); } }); break;
      case "render": ui(() -> { try { ZoneRenderer r = MapTool.getFrame().getCurrentZoneRenderer(); int w = r.getWidth(), h = r.getHeight();
          java.awt.image.BufferedImage img = new java.awt.image.BufferedImage(w, h, java.awt.image.BufferedImage.TYPE_INT_RGB);
          Graphics2D g = img.createGraphics(); r.paint(g); g.dispose(); javax.imageio.ImageIO.write(img, "png", new java.io.File(out, a)); log("render " + a); } catch (Throwable t) { log("ERR " + t); } }); break;
      case "path": ui(() -> { ZoneRenderer r = MapTool.getFrame().getCurrentZoneRenderer(); Zone z = r.getZone(); StringBuilder sb = new StringBuilder();
          for (String pr : a.split(";")) { String[] q = pr.trim().split(" "); if (q.length < 4) continue;
            CellPoint s0 = new CellPoint(Integer.parseInt(q[0]), Integer.parseInt(q[1])); CellPoint t0 = new CellPoint(Integer.parseInt(q[2]), Integer.parseInt(q[3]));
            try (net.rptools.maptool.client.walker.ZoneWalker w = z.getGrid().createZoneWalker()) { w.setFootprint(z.getGrid().getDefaultFootprint());
              java.lang.reflect.Method m = net.rptools.maptool.client.walker.astar.AbstractAStarWalker.class.getDeclaredMethod("calculatePath", CellPoint.class, CellPoint.class); m.setAccessible(true);
              @SuppressWarnings("unchecked") java.util.List<CellPoint> cp = (java.util.List<CellPoint>) m.invoke(w, s0, t0); if (cp == null) cp = new java.util.ArrayList<>(); CellPoint last = cp.isEmpty() ? null : cp.get(cp.size() - 1);
              boolean ok = last != null && last.x == t0.x && last.y == t0.y;
              sb.append(pr.trim()).append(" => ").append(ok ? "OK" : "BLOCKED").append(" len=").append(cp.size()).append(" last=").append(last == null ? "-" : last.x + "," + last.y).append(" | "); }
            catch (Exception e) { sb.append(pr).append(" ERR ").append(e).append(" | "); } }
          log("path " + sb); }); break;
      case "links": ui(() -> { StringBuilder sb = new StringBuilder(); java.util.List<JEditorPane> panes = new java.util.ArrayList<>();
          for (Window w : Window.getWindows()) if (w.isShowing()) collectPanes(w, panes);
          for (JEditorPane ep : panes) { if (!(ep.getDocument() instanceof javax.swing.text.html.HTMLDocument)) continue; if (!ep.isShowing()) continue;
            javax.swing.text.html.HTMLDocument hd = (javax.swing.text.html.HTMLDocument) ep.getDocument(); Point o = ep.getLocationOnScreen();
            String txt0; try { txt0 = hd.getText(0, Math.min(hd.getLength(), 40)).replace("\n", " "); } catch (Exception e) { txt0 = "?"; }
            if (!a.isEmpty() && !txt0.contains(a)) { try { if (!hd.getText(0, hd.getLength()).contains(a)) continue; } catch (Exception e) { continue; } }
            sb.append("PANE[").append(txt0).append("] ");
            for (javax.swing.text.html.HTMLDocument.Iterator it = hd.getIterator(javax.swing.text.html.HTML.Tag.A); it.isValid(); it.next()) {
              try { int s0 = it.getStartOffset(), e0 = it.getEndOffset(); String t = hd.getText(s0, e0 - s0); java.awt.geom.Rectangle2D r0 = ep.modelToView2D(s0), r1 = ep.modelToView2D(Math.max(s0, e0 - 1));
                if (r0 == null) continue; int cx = (int) (o.x + (r0.getX() + (r1.getY() == r0.getY() ? r1.getMaxX() : r0.getX() + 10)) / 2); int cy = (int) (o.y + r0.getCenterY());
                sb.append("{").append(t).append("@").append(cx).append(",").append(cy).append("}"); } catch (Exception e) { } } sb.append(" || "); }
          log("links " + sb); }); break;
      case "links5": { final java.util.List<javafx.embed.swing.JFXPanel> fx = new java.util.ArrayList<>(); final java.util.Map<javafx.embed.swing.JFXPanel, Point> loc = new java.util.HashMap<>();
          ui(() -> { for (Window w : Window.getWindows()) if (w.isShowing()) collectFx(w, fx); for (javafx.embed.swing.JFXPanel jp : fx) if (jp.isShowing()) loc.put(jp, jp.getLocationOnScreen()); });
          final StringBuilder sb = new StringBuilder(); final java.util.concurrent.CountDownLatch lat = new java.util.concurrent.CountDownLatch(1);
          javafx.application.Platform.runLater(() -> { try { for (javafx.embed.swing.JFXPanel jp : loc.keySet()) { javafx.scene.Scene sc = jp.getScene(); if (sc == null) continue;
                for (javafx.scene.Node n : sc.getRoot().lookupAll("*")) if (n instanceof javafx.scene.web.WebView) { javafx.scene.web.WebEngine en = ((javafx.scene.web.WebView) n).getEngine();
                  Object body = en.executeScript("document.body ? document.body.innerText.slice(0,4000) : ''"); if (!a.isEmpty() && (body == null || !body.toString().contains(a))) continue;
                  javafx.geometry.Bounds b = n.localToScene(n.getBoundsInLocal()); Point o = loc.get(jp);
                  Object js = en.executeScript("JSON.stringify(Array.from(document.querySelectorAll('a')).map(function(x){var r=x.getBoundingClientRect();return [x.textContent.trim(), Math.round(r.left+r.width/2), Math.round(r.top+r.height/2)];}))");
                  sb.append("PANE@").append(o.x).append(",").append(o.y).append(" ").append(js).append(" || ");
                  sb.append("OFF ").append((int) b.getMinX()).append(",").append((int) b.getMinY()).append(" || "); } } } catch (Throwable t) { sb.append("ERR " + t); } lat.countDown(); });
          try { lat.await(10, java.util.concurrent.TimeUnit.SECONDS); } catch (InterruptedException e) { }
          log("links5 " + sb); } break;
      case "text5": { final java.util.List<javafx.embed.swing.JFXPanel> fx = new java.util.ArrayList<>(); final java.util.Map<javafx.embed.swing.JFXPanel, Point> loc = new java.util.HashMap<>();
          ui(() -> { for (Window w : Window.getWindows()) if (w.isShowing()) collectFx(w, fx); for (javafx.embed.swing.JFXPanel jp : fx) if (jp.isShowing()) loc.put(jp, jp.getLocationOnScreen()); });
          final StringBuilder sb = new StringBuilder(); final java.util.concurrent.CountDownLatch lat = new java.util.concurrent.CountDownLatch(1);
          javafx.application.Platform.runLater(() -> { try { for (javafx.embed.swing.JFXPanel jp : loc.keySet()) { javafx.scene.Scene sc = jp.getScene(); if (sc == null) continue;
                for (javafx.scene.Node n : sc.getRoot().lookupAll("*")) if (n instanceof javafx.scene.web.WebView) { javafx.scene.web.WebEngine en = ((javafx.scene.web.WebView) n).getEngine();
                  Object body = en.executeScript("document.body ? document.body.innerText.slice(0,4000) : ''"); if (!a.isEmpty() && (body == null || !body.toString().contains(a))) continue;
                  javafx.geometry.Bounds b = n.localToScene(n.getBoundsInLocal()); Point o = loc.get(jp);
                  Object js = en.executeScript("document.title + ' :: ' + document.body.innerText.replace(/\\s+/g,' ').slice(0,1500) + ' :: IMG=' + Array.from(document.images).map(function(m){return m.naturalWidth+'x'+m.naturalHeight;}).join(',')");
                  sb.append("PANE@").append(o.x).append(",").append(o.y).append(" ").append(js).append(" || ");
                  sb.append("OFF ").append((int) b.getMinX()).append(",").append((int) b.getMinY()).append(" || "); } } } catch (Throwable t) { sb.append("ERR " + t); } lat.countDown(); });
          try { lat.await(10, java.util.concurrent.TimeUnit.SECONDS); } catch (InterruptedException e) { }
          log("text5 " + sb); } break;
      case "gmbtn": ui(() -> { for (MacroButtonProperties m : MapTool.getCampaign().getGmMacroButtonPropertiesArray()) if (a.equals(m.getLabel())) { m.executeMacro(); log("gmbtn ran " + a); return; } log("gmbtn none " + a); }); break;
      case "js5": { String[] q = a.split(":::", 2); final java.util.List<javafx.embed.swing.JFXPanel> fx = new java.util.ArrayList<>(); final java.util.Map<javafx.embed.swing.JFXPanel, Point> loc = new java.util.HashMap<>();
          ui(() -> { for (Window w : Window.getWindows()) if (w.isShowing()) collectFx(w, fx); for (javafx.embed.swing.JFXPanel jp : fx) if (jp.isShowing()) loc.put(jp, jp.getLocationOnScreen()); });
          final StringBuilder sb = new StringBuilder(); final java.util.concurrent.CountDownLatch lat = new java.util.concurrent.CountDownLatch(1);
          javafx.application.Platform.runLater(() -> { try { for (javafx.embed.swing.JFXPanel jp : loc.keySet()) { javafx.scene.Scene sc = jp.getScene(); if (sc == null) continue;
                for (javafx.scene.Node n : sc.getRoot().lookupAll("*")) if (n instanceof javafx.scene.web.WebView && n.isVisible()) { javafx.scene.web.WebEngine en = ((javafx.scene.web.WebView) n).getEngine();
                  Object hit = en.executeScript("document.querySelector('" + q[0] + "') ? 1 : 0"); if (!"1".equals(String.valueOf(hit))) continue; Point o = loc.get(jp);
                  sb.append("ORG ").append(o.x).append(" ").append(o.y).append(" RES ").append(en.executeScript(q[1])).append(" || "); } } } catch (Throwable t) { sb.append("ERR " + t); } lat.countDown(); });
          try { lat.await(10, java.util.concurrent.TimeUnit.SECONDS); } catch (InterruptedException e) { }
          log("js5 " + sb); } break;
      case "tokens": ui(() -> { ZoneRenderer r = MapTool.getFrame().getCurrentZoneRenderer(); int gs = r.getZone().getGrid().getSize(); StringBuilder sb = new StringBuilder();
          for (Token t : r.getZone().getAllTokens()) if (a.isEmpty() || t.getName().contains(a)) sb.append(t.getName()).append("@").append(t.getX()/gs).append(",").append(t.getY()/gs).append(" L=").append(t.getLayer()).append(" vis=").append(t.isVisible()).append(" sz=").append(t.getFootprint(r.getZone().getGrid()).getName()).append(" own=").append(t.isOwner("Player1")).append("; ");
          log("tokens " + sb); }); break;
      case "init": ui(() -> { ZoneRenderer r = MapTool.getFrame().getCurrentZoneRenderer(); InitiativeList il = r.getZone().getInitiativeList(); StringBuilder sb = new StringBuilder("hideNPC=" + il.isHideNPC() + " ");
          for (InitiativeList.TokenInitiative ti : il.getTokens()) sb.append(ti.getToken() == null ? "?" : ti.getToken().getName()).append(":").append(ti.getState()).append("; "); log("init " + sb); }); break;
      case "showinit": ui(() -> { try { MapTool.getFrame().getDockingManager().showFrame("INITIATIVE"); log("init shown"); } catch (Throwable t) { log("ERR " + t); } }); break;
      case "frame": ui(() -> { try { MapTool.getFrame().getDockingManager().showFrame(a); log("frame " + a); } catch (Throwable t) { log("ERR " + t); } }); break;
      case "hideframe": ui(() -> { try { MapTool.getFrame().getDockingManager().hideFrame(a); log("hid " + a); } catch (Throwable t) { log("ERR " + t); } }); break;
      case "frames": ui(() -> { try { Object dm = MapTool.getFrame().getDockingManager(); log("frames " + dm.getClass().getMethod("getAllFrameNames").invoke(dm)); } catch (Throwable t) { log("ERR " + t); } }); break;
      case "ops": ui(() -> { try { log(Ops.run(a)); } catch (Throwable t) { log("OPSERR " + t); t.printStackTrace(System.out); } }); break;
      case "mts": ui(() -> { try { MapTool.getFrame().getCommandPanel().commitCommand(Files.readString(Paths.get(a))); log("mts ok"); } catch (Throwable t) { log("ERR " + t); } }); break;
      case "save": ui(() -> { try { net.rptools.maptool.util.PersistenceUtil.saveCampaign(MapTool.getCampaign(), new java.io.File(a)); log("saved " + a); } catch (Throwable t) { log("ERR " + t); } }); break;
      case "runmacros": new Thread(() -> { try { String[] q = a.split("\\|", 3); final java.util.List<MacroButtonProperties> ms = new ArrayList<>(); final Token[] tk = new Token[1];
          ui(() -> { ZoneRenderer r = zr(q[0]); if (r != MapTool.getFrame().getCurrentZoneRenderer()) MapTool.getFrame().setCurrentZoneRenderer(r); if (q[1].equals("@campaign")) ms.addAll(MapTool.getCampaign().getMacroButtonPropertiesArray()); else if (q[1].equals("@gm")) ms.addAll(MapTool.getCampaign().getGmMacroButtonPropertiesArray()); else { tk[0] = r.getZone().getTokenByName(q[1]); if (tk[0] != null) ms.addAll(tk[0].getMacroList(true)); } });
          if (tk[0] == null && !q[1].startsWith("@")) { log("RM notoken " + q[1]); return; }
          String skip = q.length > 2 ? q[2] : "$^";
          for (MacroButtonProperties m : ms) { String lb = m.getLabel() == null ? "" : m.getLabel().replaceAll("<[^>]+>", "").trim();
            if (lb.matches(skip)) { log("RM skip " + q[1] + " :: " + lb); continue; }
            final int[] before = new int[1]; ui(() -> before[0] = MapTool.getFrame().getCommandPanel().getMessageHistory().length());
            EventQueue.invokeLater(() -> { try { if (tk[0] == null) m.executeMacro(); else m.executeMacro(tk[0].getId()); } catch (Throwable t) { log("RM EXC " + lb + " " + t); } });
            Thread.sleep(1500); final StringBuilder dl = new StringBuilder();
            ui(() -> { for (Window w : Window.getWindows()) if (w instanceof Dialog && w.isShowing() && ((Dialog) w).isModal()) { StringBuilder sb = new StringBuilder(); texts(w, sb); dl.append("[" + ((Dialog) w).getTitle() + ": " + sb.toString().replace("\n"," ").substring(0, Math.min(160, sb.length())) + "] "); w.setVisible(false); w.dispose(); } });
            Thread.sleep(400); final String[] delta = new String[1];
            ui(() -> { String h = MapTool.getFrame().getCommandPanel().getMessageHistory(); delta[0] = h.length() >= before[0] ? h.substring(before[0]) : h; });
            String txt = delta[0].replaceAll("<[^>]+>", " ").replaceAll("&nbsp;", " ").replaceAll("\\s+", " ").trim();
            boolean err = txt.matches("(?is).*(error|exception|unknown|not found|cannot|invalid|undefined).*");
            log("RM " + (err ? "ERRMSG " : "ok ") + q[1] + " :: " + lb + " :: dlg=" + dl + " :: " + txt.substring(0, Math.min(220, txt.length()))); }
          log("RM done " + q[1]); } catch (Throwable t) { log("RM ERR " + t); } }).start(); break;
      case "watch": new net.rptools.maptool.events.MapToolEventBus().getMainEventBus().register(new Object() {
          @com.google.common.eventbus.Subscribe void a(net.rptools.maptool.model.zones.TokensAdded e) { for (Token t : e.tokens()) log("EV added " + t.getName() + " " + t.getId() + " zone=" + e.zone().getName()); }
          @com.google.common.eventbus.Subscribe void r(net.rptools.maptool.model.zones.TokensRemoved e) { for (Token t : e.tokens()) log("EV removed " + t.getName() + " " + t.getId() + " zone=" + e.zone().getName()); }
          // round 15: every token update this client receives or makes (setLibProperty, moves, ...). Used to count load-time writes while others connect.
          @com.google.common.eventbus.Subscribe void c(net.rptools.maptool.model.zones.TokensChanged e) { for (Token t : e.tokens()) log("EV changed " + t.getName() + " zone=" + e.zone().getName()); } });
        log("watching"); break;
      case "zones": ui(() -> { StringBuilder sb = new StringBuilder(); ZoneRenderer cur = MapTool.getFrame().getCurrentZoneRenderer();
          for (ZoneRenderer r : MapTool.getFrame().getZoneRenderers()) sb.append(r.getZone().getName()).append("=").append(r.getZone().isVisible() ? "visible" : "HIDDEN").append("; ");
          log("zones cur=" + (cur == null ? "none" : cur.getZone().getName()) + " :: " + sb); }); break;
      case "isgm": log("isgm " + MapTool.getPlayer().isGM() + " name=" + MapTool.getPlayer().getName()); break;
      default: log("unknown " + c);
    }
  }
  public static void main(String[] args) throws Exception {
    out = System.getProperty("qa.out", "/tmp"); port = Integer.getInteger("qa.port", 51320);
    new Thread(() -> {
      java.nio.file.Path cf = Paths.get(out, "cmd.txt"); int done = 0;
      while (true) {
        try { Thread.sleep(500);
          if (!Files.exists(cf)) continue;
          java.util.List<String> ls = Files.readAllLines(cf);
          while (done < ls.size()) { String l = ls.get(done++).trim(); if (!l.isEmpty() && !l.startsWith("#")) { log(">> " + l); try { exec(l); } catch (Throwable t) { log("ERR " + t); } }
            Files.writeString(Paths.get(out, "ack"), String.valueOf(done)); }
        } catch (Throwable t) { log("LOOPERR " + t); }
      }
    }).start();
    LaunchInstructions.main(args);
  }
  static void collectPanes(Container c, java.util.List<JEditorPane> out) { for (Component k : c.getComponents()) { if (k instanceof JEditorPane) out.add((JEditorPane) k); if (k instanceof Container) collectPanes((Container) k, out); } }
  static void collectFx(Container c, java.util.List<javafx.embed.swing.JFXPanel> out) { for (Component k : c.getComponents()) { if (k instanceof javafx.embed.swing.JFXPanel) out.add((javafx.embed.swing.JFXPanel) k); if (k instanceof Container) collectFx((Container) k, out); } }
}
