import sys,cairo
sys.path.insert(0,'/home/claude/whyforia-ep008/graphics/motion')
import people08 as P
s=cairo.ImageSurface(cairo.FORMAT_RGB24,1920,1080);c=cairo.Context(s)
c.set_source_rgb(0.86,0.9,0.98);c.paint()
def lab(t,x,y):
    c.select_font_face("Bebas Neue");c.set_font_size(40);e=c.text_extents(t);c.move_to(x-e.width/2,y);c.set_source_rgb(0.1,0.1,0.2);c.show_text(t)
for i,(k,p,l) in enumerate((("dan24","pad","DOUĂ MÂINI"),("dan24","pad_one_up","O MÂNĂ, LA PIEPT"),("dan24","pad_one","O MÂNĂ, PE LÂNGĂ CORP"),("dan80","pad","DAN 80, DOUĂ MÂINI"))):
    x=260+i*470;P.person(c,k,x,1000,0.82,pose=p,mood="flat",look=(0,0.5));lab(l,x,1050)
s.write_to_png('/tmp/ep008_pad_poses.png')
