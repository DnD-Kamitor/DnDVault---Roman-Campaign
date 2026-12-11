import com.thoughtworks.xstream.XStream;
import com.thoughtworks.xstream.security.AnyTypePermission;
import java.awt.geom.*;
import java.awt.*;
import java.awt.image.BufferedImage;
import java.nio.file.*;
import java.io.File;
import javax.imageio.ImageIO;

/* AreaTool: read a serialized java.awt.geom.Area (XStream XML, inner <curves>), apply ops, write back.
   usage: AreaTool roundtrip in.xml out.xml
          AreaTool edit in.xml out.xml  [sub|add|set] x y w h ...   (set = replace by union of rects)
          AreaTool mask in.xml out.png x0 y0 x1 y1 scale            (white = inside area) */
public class AreaTool {
  static XStream xs() { XStream x = new XStream(); x.addPermission(AnyTypePermission.ANY); return x; }
  static Area read(String f) throws Exception {
    String s = Files.readString(Path.of(f));
    s = s.replaceFirst("^\\s*<[A-Za-z]+>", "<java.awt.geom.Area>").replaceFirst("</[A-Za-z]+>\\s*$", "</java.awt.geom.Area>");
    Object o = xs().fromXML(s);
    return (Area) o;
  }
  static void write(Area a, String f) throws Exception { Files.writeString(Path.of(f), xs().toXML(a)); }
  public static void main(String[] a) throws Exception {
    String cmd = a[0];
    if (cmd.equals("roundtrip")) { write(read(a[1]), a[2]); return; }
    if (cmd.equals("edit")) {
      Area ar = a[1].equals("-") ? new Area() : read(a[1]);
      for (int i = 3; i < a.length; i += 5) {
        Area r = new Area(new Rectangle2D.Double(Double.parseDouble(a[i+1]), Double.parseDouble(a[i+2]), Double.parseDouble(a[i+3]), Double.parseDouble(a[i+4])));
        if (a[i].equals("sub")) ar.subtract(r); else ar.add(r);
      }
      write(ar, a[2]);
      Rectangle2D b = ar.getBounds2D(); System.out.println("bounds " + b);
      return;
    }
    if (cmd.equals("conn")) {
      Area ar = read(a[1]); int c0=Integer.parseInt(a[2]), r0=Integer.parseInt(a[3]), c1=Integer.parseInt(a[4]), r1=Integer.parseInt(a[5]);
      int W=c1-c0+1, H=r1-r0+1; int[][] lab=new int[H][W]; boolean[][] blk=new boolean[H][W];
      for(int r=0;r<H;r++)for(int c=0;c<W;c++){ blk[r][c]=ar.contains((c0+c)*100+50,(r0+r)*100+50); lab[r][c]=-1; }
      int n=0; int[][] d4={{1,0},{-1,0},{0,1},{0,-1}}; int[][] d8={{1,0},{-1,0},{0,1},{0,-1},{1,1},{1,-1},{-1,1},{-1,-1}}; int[][] d=System.getenv("N4")!=null?d4:d8;
      for(int r=0;r<H;r++)for(int c=0;c<W;c++){ if(blk[r][c]||lab[r][c]>=0) continue; java.util.ArrayDeque<int[]> q=new java.util.ArrayDeque<>(); q.add(new int[]{r,c}); lab[r][c]=n;
        while(!q.isEmpty()){ int[] p=q.poll(); for(int[] dd:d){ int rr=p[0]+dd[1], cc=p[1]+dd[0]; if(rr<0||cc<0||rr>=H||cc>=W||blk[rr][cc]||lab[rr][cc]>=0) continue;
          double x0=(c0+p[1])*100+50,y0=(r0+p[0])*100+50,x1=(c0+cc)*100+50,y1=(r0+rr)*100+50;
          Path2D pl=new Path2D.Double(); double nx=-(y1-y0), ny=(x1-x0); double L=Math.hypot(nx,ny); nx=nx/L*0.5; ny=ny/L*0.5;
          pl.moveTo(x0+nx,y0+ny); pl.lineTo(x1+nx,y1+ny); pl.lineTo(x1-nx,y1-ny); pl.lineTo(x0-nx,y0-ny); pl.closePath();
          Area seg=new Area(pl); seg.intersect(ar); if(!seg.isEmpty()) continue; lab[rr][cc]=n; q.add(new int[]{rr,cc}); } } n++; }
      String al="ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789";
      StringBuilder sb=new StringBuilder("     "); for(int c=0;c<W;c++) sb.append((c0+c)%10); sb.append("\n");
      for(int r=0;r<H;r++){ sb.append(String.format("%4d ",r0+r)); for(int c=0;c<W;c++) sb.append(blk[r][c]?'#':al.charAt(lab[r][c]%al.length())); sb.append("\n"); }
      System.out.print(sb);
      return;
    }
    if (cmd.equals("mask")) {
      Area ar = read(a[1]);
      double x0 = Double.parseDouble(a[3]), y0 = Double.parseDouble(a[4]), x1 = Double.parseDouble(a[5]), y1 = Double.parseDouble(a[6]), sc = Double.parseDouble(a[7]);
      int W = (int)((x1-x0)*sc), H = (int)((y1-y0)*sc);
      BufferedImage im = new BufferedImage(W, H, BufferedImage.TYPE_BYTE_GRAY);
      Graphics2D g = im.createGraphics();
      g.scale(sc, sc); g.translate(-x0, -y0); g.setColor(Color.WHITE); g.fill(ar);
      ImageIO.write(im, "png", new File(a[2]));
      return;
    }
  }
}
