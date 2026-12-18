import sys,cairo
sys.path.insert(0,'/home/claude/whyforia-ep008/graphics/motion')
import people08 as P
s=cairo.ImageSurface(cairo.FORMAT_RGB24,1920,1080);c=cairo.Context(s)
c.set_source_rgb(0.86,0.9,0.98);c.paint()
def lab(t,x,y):
    c.select_font_face("Bebas Neue");c.set_font_size(30);e=c.text_extents(t);c.move_to(x-e.width/2,y);c.set_source_rgb(0.1,0.1,0.2);c.show_text(t)
row1=[("dan24","DAN 24","pad","grin"),("dan30","DAN 30","stand","smile"),("dan40","DAN 40","stand","flat"),("dan50","DAN 50","stand","flat"),("dan60","DAN 60","stand","sad"),("dan80","DAN 80","stand","sad")]
for i,(k,l,p,m) in enumerate(row1):
    x=170+i*316;P.person(c,k,x,500,0.4,pose=p,mood=m);lab(l,x,530)
row2=[("maya24","MAYA","stand","smile"),("maya24","MAYA + LEO","carrier_bags","worried"),("leo5","LEO 5","stand","smile"),("leo7","LEO 7","ball","smile"),("leo14","LEO 14","pad","sad"),("leo18","LEO 18","stand","flat"),("leo34","LEO 34","phone","smile"),("sam24","SAM","stand","grin"),("mom","MOM","tray","smile"),("dad","DAD","stand","smile")]
for i,(k,l,p,m) in enumerate(row2):
    x=95+i*192;P.person(c,k,x,1040,0.4,pose=p,mood=m);lab(l,x,1070)
s.write_to_png('/tmp/ep008_cast_sheet.png')
