import com.google.gson.*;
import java.awt.*;
import java.awt.geom.*;
import java.nio.file.*;
import java.util.*;
import net.rptools.lib.MD5Key;
import net.rptools.maptool.client.MapTool;
import net.rptools.maptool.client.ui.zone.renderer.ZoneRenderer;
import net.rptools.maptool.model.*;

/** Applies a JSON list of edits to the open campaign through MapTool's own model (so no XStream link can break). Harness command: ops FILE.
 *  Every op is idempotent: "add"/"copy" replace an earlier token with the same name on that map. */
public class Ops {
  static final Map<String, MD5Key> IMG = new HashMap<>();
  static String s(JsonObject o, String k, String d) { return o.has(k) && !o.get(k).isJsonNull() ? o.get(k).getAsString() : d; }
  static int i(JsonObject o, String k, int d) { return o.has(k) ? o.get(k).getAsInt() : d; }
  static boolean b(JsonObject o, String k, boolean d) { return o.has(k) ? o.get(k).getAsBoolean() : d; }
  static Zone zone(String n) { for (ZoneRenderer r : MapTool.getFrame().getZoneRenderers()) if (r.getZone().getName().equals(n)) return r.getZone(); throw new RuntimeException("no map " + n); }
  static Token tok(Zone z, String n) { for (Token t : z.getAllTokens()) if (t.getName().equals(n)) return t; return null; }
  static Token need(Zone z, String n) { Token t = tok(z, n); if (t == null) throw new RuntimeException("no token " + n + " on " + z.getName()); return t; }
  static MD5Key img(String f) throws Exception { if (f.matches("[0-9a-f]{32}")) return new MD5Key(f); if (!IMG.containsKey(f)) { String nm = Paths.get(f).getFileName().toString().replaceAll("\\.[^.]+$", "");
      Asset a = Asset.createImageAsset(nm, Files.readAllBytes(Paths.get(f))); AssetManager.putAsset(a); IMG.put(f, a.getMD5Key()); } return IMG.get(f); }
  static void light(Token t, String spec) { String[] q = spec.split("\\|"); for (CategorizedLights.Category c : MapTool.getCampaign().getLightSources().getCategories()) if (q[0].equals("*") || c.name().equals(q[0])) for (LightSource l : c.lights()) if (l.getName().equals(q[1])) { t.removeLightSource(l.getId()); t.addLightSource(l.getId()); return; } throw new RuntimeException("no light " + spec); }
  /** GM-only ring that follows the token (unique light source, type aura). */
  static void gmAura(Token t, double feet, String rgba) { for (LightSource l : new ArrayList<>(t.getUniqueLightSources())) { t.removeLightSource(l.getId()); t.removeUniqueLightSource(l.getId()); }
    long v = Long.parseLong(rgba, 16); Light li = new Light(ShapeType.CIRCLE, 0, feet, 0, 360, new net.rptools.maptool.model.drawing.DrawableColorPaint(new Color((int) v, true)), 100, true, false);
    LightSource l = LightSource.createRegular("GM ring " + (int) feet + " ft", new GUID(), LightSource.Type.AURA, false, true, java.util.List.of(li)); t.addUniqueLightSource(l); t.addLightSource(l.getId()); }

  static void apply(Zone z, Token t, JsonObject o) throws Exception {
    if (o.has("img")) { t.setImageAsset(null, img(s(o, "img", ""))); if (b(o, "portrait", false)) t.setPortraitImage(img(s(o, "img", ""))); }
    if (o.has("w")) t.setWidth(i(o, "w", 100)); if (o.has("h")) t.setHeight(i(o, "h", 100));
    if (o.has("snap")) t.setSnapToGrid(b(o, "snap", true)); if (o.has("scale")) t.setSnapToScale(b(o, "scale", true));
    if (o.has("x")) t.setX(i(o, "x", 0)); if (o.has("y")) t.setY(i(o, "y", 0));
    if (o.has("layer")) t.setLayer(Zone.Layer.valueOf(s(o, "layer", "TOKEN")));
    if (o.has("visible")) t.setVisible(b(o, "visible", true));
    if (o.has("rename")) t.setName(s(o, "rename", "")); if (o.has("gmName")) t.setGMName(s(o, "gmName", "")); if (o.has("label")) t.setLabel(s(o, "label", ""));
    if (o.has("notes")) t.setNotes(s(o, "notes", "")); if (o.has("gmNotes")) t.setGMNotes(s(o, "gmNotes", "")); if (o.has("gmAppend") && (t.getGMNotes() == null || !t.getGMNotes().contains(s(o, "gmAppend", "")))) t.setGMNotes((t.getGMNotes() == null ? "" : t.getGMNotes() + "\n\n") + s(o, "gmAppend", ""));
    if (o.has("footprint")) for (TokenFootprint f : z.getGrid().getFootprints()) if (f.getName().equalsIgnoreCase(s(o, "footprint", ""))) t.setFootprint(z.getGrid(), f);
    if (o.has("shape")) t.setShape(Token.TokenShape.valueOf(s(o, "shape", "SQUARE")));
    if (o.has("opacity")) t.setTokenOpacity(o.get("opacity").getAsFloat());
    if (o.has("clearlights")) t.clearLightSources(); if (o.has("light")) light(t, s(o, "light", ""));
    if (o.has("gmaura")) gmAura(t, o.get("gmaura").getAsDouble(), s(o, "auracolor", "40FF2010"));
    if (o.has("halo")) { String h = s(o, "halo", ""); t.setHaloColor(h.isEmpty() ? null : Color.decode(h)); }
    if (o.has("z")) t.setZOrder(i(o, "z", 0));
    if (o.has("props")) for (Map.Entry<String, JsonElement> e : o.getAsJsonObject("props").entrySet()) t.setProperty(e.getKey(), e.getValue().getAsString());
    if (o.has("states")) for (Map.Entry<String, JsonElement> e : o.getAsJsonObject("states").entrySet()) t.setState(e.getKey(), e.getValue().getAsBoolean());
    if (o.has("resetprops")) for (JsonElement e : o.getAsJsonArray("resetprops")) t.resetProperty(e.getAsString());   // back to the campaign default (computed) value
    // token VBL/MBL: one rectangle [x, y, w, h] in the token's own coordinates (0,0 = top left of the token), not map coordinates
    if (o.has("tokenwall")) { JsonArray q = o.getAsJsonArray("tokenwall"); Area a = new Area(new Rectangle(q.get(0).getAsInt(), q.get(1).getAsInt(), q.get(2).getAsInt(), q.get(3).getAsInt()));
      for (Zone.TopologyType tt : Zone.TopologyType.values()) t.setMaskTopology(tt, null); for (String tt : s(o, "walltypes", "WALL_VBL,MBL").split(",")) t.setMaskTopology(Zone.TopologyType.valueOf(tt), new Area(a)); }
    if (b(o, "nomacros", false)) t.deleteAllMacros(true);
    if (o.has("macrodelete")) for (MacroButtonProperties q : new ArrayList<>(t.getMacroList(true))) if (q.getLabel() != null && q.getLabel().matches(s(o, "macrodelete", "$^"))) t.deleteMacro(q.getIndex());
    if (o.has("macrorename")) for (Map.Entry<String, JsonElement> e : o.getAsJsonObject("macrorename").entrySet()) { int n = 0; for (MacroButtonProperties q : t.getMacroList(true)) if (e.getKey().equals(q.getLabel()) || e.getValue().getAsString().equals(q.getLabel())) { q.setLabel(e.getValue().getAsString()); t.saveMacro(q); n++; } if (n == 0) throw new RuntimeException("macrorename: no " + e.getKey()); }
    if (o.has("macros")) for (JsonElement e : o.getAsJsonArray("macros")) { JsonObject m = e.getAsJsonObject(); MacroButtonProperties p = null;
        for (MacroButtonProperties q : t.getMacroList(true)) if (s(m, "label", "").equals(q.getLabel())) p = q;
        if (p == null) p = new MacroButtonProperties(t.getMacroNextIndex());
        p.setLabel(s(m, "label", "")); p.setCommand(s(m, "command", "")); p.setGroup(s(m, "group", "")); p.setColorKey(s(m, "color", "maroon")); p.setFontColorKey("white"); p.setAutoExecute(true); p.setApplyToTokens(false); p.setSaveLocation("Token"); if (b(m, "trusted", false)) p.setAllowPlayerEdits(false); t.saveMacro(p); }
    if (o.has("macrosub")) for (JsonElement e : o.getAsJsonArray("macrosub")) { JsonObject m = e.getAsJsonObject(); int n = 0;
        for (MacroButtonProperties q : t.getMacroList(true)) if (q.getLabel() != null && q.getLabel().startsWith(s(m, "label", "")) && (q.getCommand().contains(s(m, "put", "")) || q.getCommand().contains(s(m, "find", "")))) { if (!q.getCommand().contains(s(m, "put", ""))) { q.setCommand(q.getCommand().replace(s(m, "find", ""), s(m, "put", ""))); t.saveMacro(q); } n++; }
        if (n == 0 && !b(m, "optional", false)) throw new RuntimeException("macrosub: nothing found in " + t.getName() + " / " + s(m, "label", "")); }
  }

  static Path2D poly(JsonArray a) { Path2D p = new Path2D.Double(); for (int k = 0; k < a.size(); k++) { JsonArray q = a.get(k).getAsJsonArray(); if (k == 0) p.moveTo(q.get(0).getAsDouble(), q.get(1).getAsDouble()); else p.lineTo(q.get(0).getAsDouble(), q.get(1).getAsDouble()); } p.closePath(); return p; }

  static String run(String file) throws Exception {
    JsonArray l = JsonParser.parseString(Files.readString(Paths.get(file))).getAsJsonArray(); Map<String, Integer> st = new TreeMap<>();
    for (JsonElement e : l) { JsonObject o = e.getAsJsonObject(); String op = s(o, "op", ""); Zone z = o.has("map") ? zone(s(o, "map", "")) : null; st.merge(op, 1, Integer::sum);
      try { switch (op) {
        case "add": { Token old = tok(z, s(o, "name", "")); if (old != null) z.removeToken(old.getId()); Token t = new Token(s(o, "name", ""), img(s(o, "img", ""))); t.setType(Token.Type.NPC); t.setShape(Token.TokenShape.TOP_DOWN); t.setPropertyType("Basic"); t.setOwnedByAll(false); apply(z, t, o); z.putToken(t); break; }
        case "copy": { Token src = need(zone(s(o, "frommap", s(o, "map", ""))), s(o, "from", "")); Token t = new Token(src, false); Token old = tok(z, s(o, "name", "")); if (old != null && old != src) z.removeToken(old.getId());
          t.setName(s(o, "name", "")); t.setExposedAreaGUID(new GUID()); t.setAllStates(false); apply(z, t, o); z.putToken(t); break; }
        case "set": { Token t = need(z, s(o, "name", "")); apply(z, t, o); z.putToken(t); break; }
        case "delete": { Token t = tok(z, s(o, "name", "")); if (t != null) z.removeToken(t.getId()); break; }
        case "wall": { Path2D p = poly(o.getAsJsonArray("points")); Area a = b(o, "fill", false) ? new Area(p) : new Area(new BasicStroke((float) i(o, "thick", 16), BasicStroke.CAP_BUTT, BasicStroke.JOIN_MITER).createStrokedShape(p));
          for (String tt : s(o, "types", "WALL_VBL,MBL").split(",")) z.updateMaskTopology(a, b(o, "erase", false), Zone.TopologyType.valueOf(tt)); break; }
        case "label": { for (net.rptools.maptool.model.Label x : new ArrayList<>(z.getLabels())) if (x.getLabel().equals(s(o, "text", ""))) z.removeLabel(x.getId());
          if (b(o, "remove", false)) break; net.rptools.maptool.model.Label x = new net.rptools.maptool.model.Label(s(o, "text", ""), i(o, "x", 0), i(o, "y", 0)); x.setFontSize(i(o, "size", 22)); x.setForegroundColor(Color.decode(s(o, "fg", "#f3e3bd"))); x.setBackgroundColor(Color.decode(s(o, "bg", "#1d1512"))); x.setShowBackground(true); z.putLabel(x); break; }
        case "gmmacro": { MacroButtonProperties p = null; java.util.List<MacroButtonProperties> ms = new ArrayList<>(MapTool.getCampaign().getGmMacroButtonPropertiesArray());
          for (MacroButtonProperties q : ms) if (s(o, "label", "").equals(q.getLabel())) p = q; if (p == null) { p = new MacroButtonProperties(MapTool.getCampaign().getGmMacroButtonNextIndex()); ms.add(p); }
          p.setSaveLocation("GmPanel"); p.setLabel(s(o, "label", "")); p.setCommand(s(o, "command", "")); p.setGroup(s(o, "group", "S7")); p.setColorKey(s(o, "color", "maroon")); p.setFontColorKey("white"); p.setAutoExecute(true); p.setAllowPlayerEdits(false); MapTool.getCampaign().setGmMacroButtonPropertiesArray(ms); break; }
        case "gmmacrodelete": { java.util.List<MacroButtonProperties> ms = new ArrayList<>(MapTool.getCampaign().getGmMacroButtonPropertiesArray()); int n0 = ms.size(); ms.removeIf(q -> q.getLabel() != null && q.getLabel().matches(s(o, "match", "$^"))); MapTool.getCampaign().setGmMacroButtonPropertiesArray(ms); st.merge("gm buttons removed", n0 - ms.size(), Integer::sum); break; }
        case "gmmacrosub": { java.util.List<MacroButtonProperties> ms = new ArrayList<>(MapTool.getCampaign().getGmMacroButtonPropertiesArray()); int n = 0;
          for (MacroButtonProperties q : ms) if (q.getLabel() != null && q.getLabel().startsWith(s(o, "label", "")) && (q.getCommand().contains(s(o, "find", "")) || q.getCommand().contains(s(o, "put", "")))) { if (!q.getCommand().contains(s(o, "put", ""))) q.setCommand(q.getCommand().replace(s(o, "find", ""), s(o, "put", ""))); n++; }
          if (n == 0) throw new RuntimeException("gm button not found"); MapTool.getCampaign().setGmMacroButtonPropertiesArray(ms); break; }
        default: throw new RuntimeException("unknown op " + op); }
      } catch (Exception x) { throw new RuntimeException("op " + o.toString().substring(0, Math.min(160, o.toString().length())) + " -> " + x, x); } }
    return "ops ok " + st; }
}
