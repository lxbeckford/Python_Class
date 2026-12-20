# -*- coding: utf-8 -*-
"""
Created on Sun Oct 19 12:50:52 2025

@author: User
"""

import FreeCAD as App, Part

def box(L,W,H):
    return Part.makeBox(L,W,H)
def cyl(R,H):
    return Part.makeCylinder(R,H)
def move(s,x = 0,y = 0,z = 0):
    s.translate(App.vector(x,y,z))
    return s
def fuse_all(items):
    s=items[0]
    for t in items[1:]:
        s=s.fuse(t)
        return s
        
    
    
plate = box(60,40,4)
holes =[]
for j in range (3):
    for i in range(5):
        holes.append(move(cyl)(2.5,4), 10+i*10, 10+j*10,0)
        

plate_with_holes = plate.cut(fuse_all(holes))
Part.show(plate_with_holes)