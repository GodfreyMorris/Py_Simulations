from part import *
from material import *
from section import *
from assembly import *
from step import *
from interaction import *
from load import *
from mesh import *
from optimization import *
from job import *
from sketch import *
from visualization import *
from connectorBehavior import *
import math
import os

#set working directory
os.chdir(r"G:\Godey\Python_Simulations\160_60_ZR17_profile2\160_60_ZR17Crown2\ALL_FOLDERS\folder_0")

#variables #POSITION MUST NOT CHANGE
ply1_points=((304.9674, 0.00), (302.6619, -20.6002), (295.7768, -40.1564), (285.2806, -58.046), (271.6389, -73.67), (257.3113, -77.8622), (245.1021, -69.2722), (236.9022, -56.3545), (223.4054, -49.2402))

############################################236.5
Belt_end_point=(276.2737, -71.7636)
Taw_end_point=(273.3113, -82)
Rim_end_point=239.8507
######################ply1 creation
#create sketch
mdb.models['Model-1'].ConstrainedSketch(name='PLY1', sheetSize=200.0)
mdb.models['Model-1'].sketches['PLY1'].Spline(points=ply1_points)
#offset adjustment
mdb.models['Model-1'].sketches['PLY1'].dragEntity(entity=mdb.models['Model-1'].sketches['PLY1'].vertices.findAt(ply1_points[0],),points=(ply1_points[0],(ply1_points[0][0], 0.0)))
#create axisymmetric model
mdb.models['Model-1'].sketches['PLY1'].sketchOptions.setValues(viewStyle=AXISYM)
mdb.models['Model-1'].sketches['PLY1'].ConstructionLine(point1=(0.0, -100.0), point2=(0.0, 100.0))
#create part
mdb.models['Model-1'].Part(dimensionality=AXISYMMETRIC, name='PLY1', twist=ON,type=DEFORMABLE_BODY)
mdb.models['Model-1'].parts['PLY1'].BaseWire(sketch=mdb.models['Model-1'].sketches['PLY1'])
#create set
mdb.models['Model-1'].parts['PLY1'].Set(edges=mdb.models['Model-1'].parts['PLY1'].edges.findAt(((ply1_points[2][0], ply1_points[2][1], 0.0),)), name='PLY1')
#create materials
mdb.models['Model-1'].Material(name='POLYESTER')
mdb.models['Model-1'].materials['POLYESTER'].Elastic(table=((850, 0.45), ))
#create section
mdb.models['Model-1'].SurfaceSection(name='PLY1', useDensity=OFF)
mdb.models['Model-1'].sections['PLY1'].RebarLayers(layerTable=(LayerProperties(barArea=0.362984, orientationAngle=1, barSpacing=1.49412, layerName='PLY1', material='POLYESTER'), ), rebarSpacing=CONSTANT)
#section assignment
mdb.models['Model-1'].parts['PLY1'].SectionAssignment(offset=0.0, offsetField='', offsetType=MIDDLE_SURFACE, region=mdb.models['Model-1'].parts['PLY1'].sets['PLY1'], sectionName='PLY1', thicknessAssignment=FROM_SECTION)
#create instance
mdb.models['Model-1'].rootAssembly.Instance(dependent=OFF, name='PLY1', part=mdb.models['Model-1'].parts['PLY1'])
#create fine mesh
mdb.models['Model-1'].rootAssembly.seedPartInstance(deviationFactor=0.1, minSizeFactor=0.1, regions=(mdb.models['Model-1'].rootAssembly.instances['PLY1'], ), size=0.1)
mdb.models['Model-1'].rootAssembly.generateMesh(regions=(mdb.models['Model-1'].rootAssembly.instances['PLY1'], ))
#fine mesh ply1 coordinates
ply1_coordinates=[]
for ply1_nodes in range(len (mdb.models['Model-1'].rootAssembly.instances['PLY1'].nodes)):
	ply1_coordinates.append(mdb.models['Model-1'].rootAssembly.instances['PLY1'].nodes[ply1_nodes].coordinates)
#delete fine mesh
mdb.models['Model-1'].rootAssembly.deleteMesh(regions=(mdb.models['Model-1'].rootAssembly.instances['PLY1'], ))
#create mesh
mdb.models['Model-1'].rootAssembly.seedPartInstance(deviationFactor=0.1, minSizeFactor=0.1, regions=(mdb.models['Model-1'].rootAssembly.instances['PLY1'], ), size=3.0)
mdb.models['Model-1'].rootAssembly.setElementType(elemTypes=(ElemType(elemCode=SFMGAX1, elemLibrary=STANDARD), ), regions=(mdb.models['Model-1'].rootAssembly.instances['PLY1'].sets['PLY1']))
mdb.models['Model-1'].rootAssembly.generateMesh(regions=(mdb.models['Model-1'].rootAssembly.instances['PLY1'], ))

######################ply2 creation
#create sketch
mdb.models['Model-1'].ConstrainedSketch(name='PLY2', sheetSize=200.0)
mdb.models['Model-1'].sketches['PLY2'].Spline(points=ply1_points)
s = mdb.models['Model-1'].sketches['PLY2']
g, v = s.geometry, s.vertices
base_geometry=mdb.models['Model-1'].sketches['PLY2'].geometry.findAt(ply1_points[1],).id
s.offset(distance=0.92, objectList=(g[base_geometry], ), side=LEFT)
s.delete(objectList=(g[base_geometry], ))
#offset adjustment
ply_2_vertices_list=mdb.models['Model-1'].sketches['PLY2'].vertices.keys()
ply_2_y_coord_list=[]
for ply_2_vertices in ply_2_vertices_list:
	ply_2_y_coord_list.append(s.vertices[ply_2_vertices].coords[1])
ply_2_abs_y_coord_list=[abs(ele) for ele in ply_2_y_coord_list]
minimum_value_position = ply_2_abs_y_coord_list.index(min(ply_2_abs_y_coord_list))
mdb.models['Model-1'].sketches['PLY2'].dragEntity(entity=s.vertices[ply_2_vertices_list[minimum_value_position]],points=(s.vertices[ply_2_vertices_list[minimum_value_position]].coords,(s.vertices[ply_2_vertices_list[minimum_value_position]].coords[0], 0.0)))
#create axisymmetric model
mdb.models['Model-1'].sketches['PLY2'].sketchOptions.setValues(viewStyle=AXISYM)
mdb.models['Model-1'].sketches['PLY2'].ConstructionLine(point1=(0.0, -100.0), point2=(0.0, 100.0))
#create part
mdb.models['Model-1'].Part(dimensionality=AXISYMMETRIC, name='PLY2', twist=ON,type=DEFORMABLE_BODY)
mdb.models['Model-1'].parts['PLY2'].BaseWire(sketch=mdb.models['Model-1'].sketches['PLY2'])
#create set
mdb.models['Model-1'].parts['PLY2'].Set(edges=mdb.models['Model-1'].parts['PLY2'].edges.findAt(mdb.models['Model-1'].parts['PLY2'].edges[0].pointOn), name='PLY2')
mdb.models['Model-1'].parts['PLY2'].sets['PLY2']
#create section
mdb.models['Model-1'].SurfaceSection(name='PLY2', useDensity=OFF)
mdb.models['Model-1'].sections['PLY2'].RebarLayers(layerTable=(LayerProperties(barArea=0.362984, orientationAngle=-1, barSpacing=1.49412, layerName='PLY2', material='POLYESTER'), ), rebarSpacing=CONSTANT)
#section assignment
mdb.models['Model-1'].parts['PLY2'].SectionAssignment(offset=0.0, offsetField='', offsetType=MIDDLE_SURFACE, region=mdb.models['Model-1'].parts['PLY2'].sets['PLY2'], sectionName='PLY2', thicknessAssignment=FROM_SECTION)
#create instance
mdb.models['Model-1'].rootAssembly.Instance(dependent=OFF, name='PLY2', part=mdb.models['Model-1'].parts['PLY2'])
#create fine mesh
mdb.models['Model-1'].rootAssembly.seedPartInstance(deviationFactor=0.1, minSizeFactor=0.1, regions=(mdb.models['Model-1'].rootAssembly.instances['PLY2'], ), size=0.1)
mdb.models['Model-1'].rootAssembly.generateMesh(regions=(mdb.models['Model-1'].rootAssembly.instances['PLY2'], ))
#fine mesh ply2 coordinates
ply2_coordinates=[]
for ply2_nodes in range(len (mdb.models['Model-1'].rootAssembly.instances['PLY2'].nodes)):
	ply2_coordinates.append(mdb.models['Model-1'].rootAssembly.instances['PLY2'].nodes[ply2_nodes].coordinates)
#delete fine mesh
mdb.models['Model-1'].rootAssembly.deleteMesh(regions=(mdb.models['Model-1'].rootAssembly.instances['PLY2'], ))
#create mesh
mdb.models['Model-1'].rootAssembly.seedPartInstance(deviationFactor=0.1, minSizeFactor=0.1, regions=(mdb.models['Model-1'].rootAssembly.instances['PLY2'], ), size=3.0)
mdb.models['Model-1'].rootAssembly.setElementType(elemTypes=(ElemType(elemCode=SFMGAX1, elemLibrary=STANDARD), ), regions=(mdb.models['Model-1'].rootAssembly.instances['PLY2'].sets['PLY2']))
mdb.models['Model-1'].rootAssembly.generateMesh(regions=(mdb.models['Model-1'].rootAssembly.instances['PLY2'], ))
######################belt_1 creation
#create sketch
mdb.models['Model-1'].ConstrainedSketch(name='BELT_1', sheetSize=200.0)
belt_1_points=ply1_points
mdb.models['Model-1'].sketches['BELT_1'].Spline(points=belt_1_points)
s = mdb.models['Model-1'].sketches['BELT_1']
g, v = s.geometry, s.vertices
base_geometry=mdb.models['Model-1'].sketches['BELT_1'].geometry.findAt(belt_1_points[1],).id
s.offset(distance=1.81, objectList=(g[base_geometry], ), side=LEFT)
s.delete(objectList=(g[base_geometry], ))
TRIM_list=mdb.models['Model-1'].sketches['BELT_1'].vertices.keys()
TRIM_x_coord=[]
for TRIM in TRIM_list:
	TRIM_x_coord.append(mdb.models['Model-1'].sketches['BELT_1'].vertices[TRIM].coords[0])
TRIM_id=TRIM_list[TRIM_x_coord.index(min(TRIM_x_coord, key=abs))]
TRIM_coord=mdb.models['Model-1'].sketches['BELT_1'].vertices[TRIM_id].coords
TRIM_geometry_id=mdb.models['Model-1'].sketches['BELT_1'].geometry.findAt((TRIM_coord),).id
s.Line(point1=(Belt_end_point[0],0), point2=(Belt_end_point[0],-100))
s.autoTrimCurve(curve1=g[TRIM_geometry_id], point1=TRIM_coord)
s.delete(objectList=(g[g.findAt((Belt_end_point[0],0.0),).id], ))
#offset adjustment
belt_vertices_list=mdb.models['Model-1'].sketches['BELT_1'].vertices.keys()
belt_y_coord_list=[]
for belt_vertices in belt_vertices_list:
	belt_y_coord_list.append(s.vertices[belt_vertices].coords[1])
belt_abs_y_coord_list=[abs(ele) for ele in belt_y_coord_list]
minimum_value_position = belt_abs_y_coord_list.index(min(belt_abs_y_coord_list))
mdb.models['Model-1'].sketches['BELT_1'].dragEntity(entity=s.vertices[belt_vertices_list[minimum_value_position]],points=(s.vertices[belt_vertices_list[minimum_value_position]].coords,(s.vertices[belt_vertices_list[minimum_value_position]].coords[0], 0.0)))
#create axisymmetric model
mdb.models['Model-1'].sketches['BELT_1'].sketchOptions.setValues(viewStyle=AXISYM)
mdb.models['Model-1'].sketches['BELT_1'].ConstructionLine(point1=(0.0, -100.0), point2=(0.0, 100.0))
#create part
mdb.models['Model-1'].Part(dimensionality=AXISYMMETRIC, name='BELT_1', twist=ON,type=DEFORMABLE_BODY)
mdb.models['Model-1'].parts['BELT_1'].BaseWire(sketch=mdb.models['Model-1'].sketches['BELT_1'])
#create set
mdb.models['Model-1'].parts['BELT_1'].Set(edges=mdb.models['Model-1'].parts['BELT_1'].edges.findAt(mdb.models['Model-1'].parts['BELT_1'].edges[0].pointOn), name='BELT_1')
mdb.models['Model-1'].parts['BELT_1'].sets['BELT_1']
#create materials
mdb.models['Model-1'].Material(name='STEEL')
mdb.models['Model-1'].materials['STEEL'].Elastic(table=((170000, 0.3), ))
#create section
mdb.models['Model-1'].SurfaceSection(name='BELT_1', useDensity=OFF)
mdb.models['Model-1'].sections['BELT_1'].RebarLayers(layerTable=(LayerProperties(barArea=0.664424, orientationAngle=90, barSpacing=1.81429, layerName='BELT_1', material='STEEL'), ), rebarSpacing=CONSTANT)
#section assignment
mdb.models['Model-1'].parts['BELT_1'].SectionAssignment(offset=0.0, offsetField='', offsetType=MIDDLE_SURFACE, region=mdb.models['Model-1'].parts['BELT_1'].sets['BELT_1'], sectionName='BELT_1', thicknessAssignment=FROM_SECTION)
#create instance
mdb.models['Model-1'].rootAssembly.Instance(dependent=OFF, name='BELT_1', part=mdb.models['Model-1'].parts['BELT_1'])
#create fine mesh
mdb.models['Model-1'].rootAssembly.seedPartInstance(deviationFactor=0.1, minSizeFactor=0.1, regions=(mdb.models['Model-1'].rootAssembly.instances['BELT_1'], ), size=0.1)
mdb.models['Model-1'].rootAssembly.generateMesh(regions=(mdb.models['Model-1'].rootAssembly.instances['BELT_1'], ))
#fine mesh belt coordinates
belt_1_coordinates=[]
for belt_nodes in range(len (mdb.models['Model-1'].rootAssembly.instances['BELT_1'].nodes)):
	belt_1_coordinates.append(mdb.models['Model-1'].rootAssembly.instances['BELT_1'].nodes[belt_nodes ].coordinates)
#delete fine mesh
mdb.models['Model-1'].rootAssembly.deleteMesh(regions=(mdb.models['Model-1'].rootAssembly.instances['BELT_1'], ))
#create mesh
mdb.models['Model-1'].rootAssembly.seedPartInstance(deviationFactor=0.1, minSizeFactor=0.1, regions=(mdb.models['Model-1'].rootAssembly.instances['BELT_1'], ), size=3.0)
mdb.models['Model-1'].rootAssembly.setElementType(elemTypes=(ElemType(elemCode=SFMGAX1, elemLibrary=STANDARD), ), regions=(mdb.models['Model-1'].rootAssembly.instances['BELT_1'].sets['BELT_1']))
mdb.models['Model-1'].rootAssembly.generateMesh(regions=(mdb.models['Model-1'].rootAssembly.instances['BELT_1'], ))

######################rubber region creation
#v1v3_coordinates
mdb.models['Model-1'].ConstrainedSketch(name='v1v3', sheetSize=200.0)
mdb.models['Model-1'].sketches['v1v3'].Spline(points=ply1_points)
s = mdb.models['Model-1'].sketches['v1v3']
g, v = s.geometry, s.vertices
base_geometry=mdb.models['Model-1'].sketches['v1v3'].geometry.findAt(ply1_points[2],).id
s.offset(distance=9.03, objectList=(g[base_geometry], ), side=LEFT)
s.delete(objectList=(g[base_geometry], ))
v1v3_list=mdb.models['Model-1'].sketches['v1v3'].vertices.keys()
v1v3_x_coord=[]
for v1v3 in v1v3_list:
	v1v3_x_coord.append(mdb.models['Model-1'].sketches['v1v3'].vertices[v1v3].coords[0])
v_1_id=v1v3_list[v1v3_x_coord.index(max(v1v3_x_coord, key=abs))]  #dont use these id on other sketches
v_1_coord=mdb.models['Model-1'].sketches['v1v3'].vertices[v_1_id].coords

v_3_id=v1v3_list[v1v3_x_coord.index(min(v1v3_x_coord, key=abs))]
v_3_coord=mdb.models['Model-1'].sketches['v1v3'].vertices[v_3_id].coords
v_3_geometry_id=mdb.models['Model-1'].sketches['v1v3'].geometry.findAt((v_3_coord),).id

s.Line(point1=(Taw_end_point[0],0), point2=(Taw_end_point[0],-100))
s.autoTrimCurve(curve1=g[v_3_geometry_id], point1=v_3_coord)
s.delete(objectList=(g[g.findAt((Taw_end_point[0],0.0),).id], ))

#second auto trim
v1v3_list=mdb.models['Model-1'].sketches['v1v3'].vertices.keys()
v1v3_x_coord=[]
for v1v3 in v1v3_list:
	v1v3_x_coord.append(mdb.models['Model-1'].sketches['v1v3'].vertices[v1v3].coords[0])

v_3a_id=v1v3_list[v1v3_x_coord.index(min(v1v3_x_coord, key=abs))]
v_3a_coord=mdb.models['Model-1'].sketches['v1v3'].vertices[v_3a_id].coords
v_3a_geometry_id=mdb.models['Model-1'].sketches['v1v3'].geometry.findAt((v_3a_coord),).id

if v_3a_coord[0]<Taw_end_point[0]-1:
	s.Line(point1=(Taw_end_point[0],0), point2=(Taw_end_point[0],-100))
	s.autoTrimCurve(curve1=g[v_3a_geometry_id], point1=v_3a_coord)
	s.delete(objectList=(g[g.findAt((Taw_end_point[0],0.0),).id], ))

#v3_id
v1v3_list=mdb.models['Model-1'].sketches['v1v3'].vertices.keys()
v1v3_x_coord=[]
for v1v3 in v1v3_list:
	v1v3_x_coord.append(mdb.models['Model-1'].sketches['v1v3'].vertices[v1v3].coords[0])
lower_spline_coord_1_id=v1v3_list[v1v3_x_coord.index(min(v1v3_x_coord, key=abs))]
lower_spline_coord_1=mdb.models['Model-1'].sketches['v1v3'].vertices[lower_spline_coord_1_id].coords
del mdb.models['Model-1'].sketches['v1v3']

#v2v4_coordinates
mdb.models['Model-1'].ConstrainedSketch(name='v2v4', sheetSize=200.0)
mdb.models['Model-1'].sketches['v2v4'].Spline(points=ply1_points)
s = mdb.models['Model-1'].sketches['v2v4']
g, v = s.geometry, s.vertices
base_geometry=mdb.models['Model-1'].sketches['v2v4'].geometry.findAt(ply1_points[2],).id
s.offset(distance=2, objectList=(g[base_geometry], ), side=RIGHT)
s.delete(objectList=(g[base_geometry], ))
v2v4_list=mdb.models['Model-1'].sketches['v2v4'].vertices.keys()
v2v4_x_coord=[]
for v2v4 in v2v4_list:
	v2v4_x_coord.append(mdb.models['Model-1'].sketches['v2v4'].vertices[v2v4].coords[0])
v_2_id=v2v4_list[v2v4_x_coord.index(max(v2v4_x_coord, key=abs))]
v_2_coord=mdb.models['Model-1'].sketches['v2v4'].vertices[v_2_id].coords

v_4_id=v2v4_list[v2v4_x_coord.index(min(v2v4_x_coord, key=abs))]
v_4_coord=mdb.models['Model-1'].sketches['v2v4'].vertices[v_4_id].coords
del mdb.models['Model-1'].sketches['v2v4']

#offset ply
mdb.models['Model-1'].ConstrainedSketch(name='RUBBER', sheetSize=200.0)
mdb.models['Model-1'].sketches['RUBBER'].Spline(points=ply1_points)
s = mdb.models['Model-1'].sketches['RUBBER']
g, v = s.geometry, s.vertices
base_geometry=mdb.models['Model-1'].sketches['RUBBER'].geometry.findAt(ply1_points[2],).id
s.offset(distance=9.03, objectList=(g[base_geometry], ), side=LEFT)
s.delete(objectList=(g[base_geometry], ))

#offset adjustment
v_1_geometry_id=mdb.models['Model-1'].sketches['RUBBER'].geometry.findAt((v_1_coord),).id
mdb.models['Model-1'].sketches['RUBBER'].dragEntity(entity=mdb.models['Model-1'].sketches['RUBBER'].vertices.findAt((v_1_coord),),points=(v_1_coord,(v_1_coord[0], 0.0)))

v_3_geometry_id=mdb.models['Model-1'].sketches['RUBBER'].geometry.findAt((v_3_coord),).id

#trim sketches
s.Line(point1=(Taw_end_point[0],0), point2=(Taw_end_point[0],-100))
s.autoTrimCurve(curve1=g[v_3_geometry_id], point1=v_3_coord)

#delete line
s.delete(objectList=(g[g.findAt((Taw_end_point[0],0.0),).id], ))

#second auto trim
A_list=mdb.models['Model-1'].sketches['RUBBER'].vertices.keys()
A_x_coord=[]
for A in A_list:
	A_x_coord.append(mdb.models['Model-1'].sketches['RUBBER'].vertices[A].coords[0])

v_3a_id=A_list[A_x_coord.index(min(A_x_coord, key=abs))]
v_3a_coord=mdb.models['Model-1'].sketches['RUBBER'].vertices[v_3a_id].coords
v_3a_geometry_id=mdb.models['Model-1'].sketches['RUBBER'].geometry.findAt((v_3a_coord),).id

if v_3a_coord[0]<Taw_end_point[0]-1:
	s.Line(point1=(Taw_end_point[0],0), point2=(Taw_end_point[0],-100))
	s.autoTrimCurve(curve1=g[v_3a_geometry_id], point1=v_3a_coord)
	s.delete(objectList=(g[g.findAt((Taw_end_point[0],0.0),).id], ))

#inner
mdb.models['Model-1'].sketches['RUBBER'].Spline(points=ply1_points)
base_geometry=mdb.models['Model-1'].sketches['RUBBER'].geometry.findAt(ply1_points[2],).id
s.offset(distance=2, objectList=(g[base_geometry], ), side=RIGHT)
s.delete(objectList=(g[base_geometry], ))

v_2_geometry_id=mdb.models['Model-1'].sketches['RUBBER'].geometry.findAt((v_2_coord),).id
mdb.models['Model-1'].sketches['RUBBER'].dragEntity(entity=mdb.models['Model-1'].sketches['RUBBER'].vertices.findAt((v_2_coord),),points=(v_2_coord,(v_2_coord[0], 0.0)))

#lower spline
lower_spline_coord_2=(lower_spline_coord_1[0]-5,lower_spline_coord_1[1]+0.5)
lower_spline_coord_3=(v_4_coord[0]-(7*math.sin(math.radians(30))),v_4_coord[1]-(7*math.cos(math.radians(30))))

#lines to join the spline
s.Line(point1=(v_1_coord[0],0.0), point2=(v_2_coord[0],0.0))
s.Line(point1=v_4_coord, point2=lower_spline_coord_3)

#offset end line to safe the ply inside the rubber domain
initial_vertices_list=mdb.models['Model-1'].sketches['RUBBER'].vertices.keys()
line_midpoint=((v_4_coord[0]+lower_spline_coord_3[0])/2,(v_4_coord[1]+lower_spline_coord_3[1])/2)
offset_geometry_line=mdb.models['Model-1'].sketches['RUBBER'].geometry.findAt(line_midpoint,)
s.offset(distance=3, objectList=(offset_geometry_line, ), side=RIGHT)
changed_vertices_list=mdb.models['Model-1'].sketches['RUBBER'].vertices.keys() #after offset the shoulder end line, collect the vertices.
offset_line_vertices_list = [i for i in changed_vertices_list if i not in initial_vertices_list]
offset_line_coord_list=[]
for vertices_id in offset_line_vertices_list:
	 offset_line_coord_list.append(mdb.models['Model-1'].sketches['RUBBER'].vertices[vertices_id].coords)
offset_line_y_coord_list=[offset_line_coord_list[0][1],offset_line_coord_list[1][1]]

#v_5_coord creation
maximum_value_position = offset_line_y_coord_list.index(max(offset_line_y_coord_list, key=abs))
v_5_coord=offset_line_coord_list[maximum_value_position]

#v_6_coord creation
minimum_value_position = offset_line_y_coord_list.index(min(offset_line_y_coord_list, key=abs))
v_6_coord=offset_line_coord_list[minimum_value_position]

s.Line(point1=v_6_coord, point2=v_4_coord)
lower_spline=(lower_spline_coord_1,lower_spline_coord_2,v_5_coord)
mdb.models['Model-1'].sketches['RUBBER'].Spline(points=lower_spline)
s.delete(objectList=(offset_geometry_line, ))

#part creation
mdb.models['Model-1'].sketches['RUBBER'].sketchOptions.setValues(viewStyle=AXISYM)
mdb.models['Model-1'].sketches['RUBBER'].ConstructionLine(point1=(0.0, -100.0), point2=(0.0, 100.0))
mdb.models['Model-1'].Part(name='RUBBER', dimensionality=AXISYMMETRIC, type=DEFORMABLE_BODY, twist=ON)
mdb.models['Model-1'].parts['RUBBER'].BaseShell(sketch=mdb.models['Model-1'].sketches['RUBBER'])
#create set
mdb.models['Model-1'].parts['RUBBER'].Set(faces=mdb.models['Model-1'].parts['RUBBER'].faces.findAt(((ply1_points[2][0],ply1_points[2][1], 0.0),)), name='RUBBER')
#create materials
#create materials
mdb.models['Model-1'].Material(name='RUBBER')
mdb.models['Model-1'].materials['RUBBER'].Elastic(table=((2, 0.45), ))
#create section
mdb.models['Model-1'].HomogeneousSolidSection(name='RUBBER', material='RUBBER', thickness=None)
#section assignment
mdb.models['Model-1'].parts['RUBBER'].SectionAssignment(region=mdb.models['Model-1'].parts['RUBBER'].sets['RUBBER'], sectionName='RUBBER', offset=0.0, offsetType=MIDDLE_SURFACE, offsetField='', thicknessAssignment=FROM_SECTION)
#create instance
mdb.models['Model-1'].rootAssembly.Instance(dependent=OFF, name='RUBBER', part=mdb.models['Model-1'].parts['RUBBER'])
#MESH 
a = mdb.models['Model-1'].rootAssembly
edges_1 = a.instances['RUBBER'].edges
a.seedEdgeByNumber(edges=edges_1.findAt(((v_2_coord[0],0,0),)), number=25, constraint=FINER)
a.seedEdgeByNumber(edges=edges_1.findAt(((v_1_coord[0],0,0),)), number=15, constraint=FINER)
a.seedEdgeByNumber(edges=edges_1.findAt(((lower_spline_coord_3[0],lower_spline_coord_3[1],0),)), number=10, constraint=FINER)
a.generateMesh(regions=(a.instances['RUBBER'], ))
#MESH TYPE
a.setElementType(regions=(a.instances['RUBBER'].faces.findAt(((ply1_points[2][0],ply1_points[2][1], 0.0),)), ), elemTypes=(ElemType(elemCode=CGAX4H, elemLibrary=STANDARD), ElemType(elemCode=CGAX3H, elemLibrary=STANDARD)))


##########################embedding script
###set code
def point_inside_polygon(x, y, poly, include_edges=True):
    n = len(poly)
    inside = False
    p1x, p1y = poly[0]
    for i in range(1, n + 1):
        p2x, p2y = poly[i % n]
        if p1y == p2y:
            if y == p1y:
                if min(p1x, p2x) <= x <= max(p1x, p2x):                     # point is on horisontal edge
                    inside = include_edges
                    break
                elif x < min(p1x, p2x):  # point is to the left from current edge
                    inside = not inside
        else:  # p1y!= p2y
            if min(p1y, p2y) <= y <= max(p1y, p2y):
                xinters = (y - p1y) * (p2x - p1x) / float(p2y - p1y) + p1x
                if x == xinters:  # point is right on the edge
                    inside = include_edges
                    break
                if x < xinters:  # point is to the left from current edge
                    inside = not inside
        p1x, p1y = p2x, p2y
    return inside

def host_element_selection(rebar_layer): #Find the host 2D elements which support the rebar elements  
    nearest_nodes=[]
    for i in range(len(rebar_layer)):  #Find nearst node for each point on the list
        x=rebar_layer[i][0]
        y=rebar_layer[i][1]
        nearest_nodes.append(mdb.models['Model-1'].rootAssembly.instances['RUBBER'].nodes.getClosest(coordinates=(x, y, 0),).label)
    all_connected_elements=[]
    for i in nearest_nodes:   #Find the connected elements with the nearest node found above
        all_connected_elements.append(mdb.models['Model-1'].rootAssembly.instances['RUBBER'].nodes[i-1].getElements())
    all_element_labels=[]    
    for i in range(len(all_connected_elements)):
        element_labels=[]
        for j in range(len(all_connected_elements[i])):
            element_labels.append(all_connected_elements[i][j].label)
        all_element_labels.append(element_labels)
    all_connected_nodes=[]
    all_connected_node_label=[]
    all_connected_node_coords=[]
    for i in range(len(all_element_labels)):   #Get the nodes of each element  and then find the coordinate of each node
        connected_nodes=[]
        connected_node_label=[]
        connected_node_coordinates=[]
        for j in range(len(all_element_labels[i])):
            connected_nodes.append(mdb.models['Model-1'].rootAssembly.instances['RUBBER'].elements[all_element_labels[i][j]-1].getNodes())       
            temp_label=[]
            temp_coords=[]
            for k in range(len(connected_nodes[j])):
                temp_label.append(connected_nodes[j][k].label)
                temp_coords.append((mdb.models['Model-1'].rootAssembly.instances['RUBBER'].nodes[temp_label[k]-1].coordinates[0],mdb.models['Model-1'].rootAssembly.instances['RUBBER'].nodes[temp_label[k]-1].coordinates[1]))
            connected_node_label.append(temp_label)
            connected_node_coordinates.append(temp_coords)
        all_connected_nodes.append(connected_nodes)
        all_connected_node_label.append(connected_node_label)
        all_connected_node_coords.append(connected_node_coordinates)
    selected_elements=[]
    for i in range(len(all_connected_node_coords)):
        x=rebar_layer[i][0];y=rebar_layer[i][1]
        for j in range(len(all_connected_node_coords[i])):
            poly=all_connected_node_coords[i][j]
            result=point_inside_polygon(x, y, poly)
            if(result==True):
                selected_elements.append(all_element_labels[i][j])  
    return selected_elements         

def Remove(duplicate): #Remove duplicate elements in the selected elements as the spacing between points is 1mm, thus a lot of duplicate elements are encountered
    final_list = [] 
    for num in duplicate: 
        if num not in final_list: 
            final_list.append(num) 
    return final_list 

rebar_layer_list=[ply1_coordinates,ply2_coordinates,belt_1_coordinates]

temp_list=[]
for rebar_layer in rebar_layer_list: #5-->  ply1, ply2, Belt1
    temp_selected_elements=host_element_selection(rebar_layer)
    final_selected_elements=Remove(temp_selected_elements)
    temp_list.append(final_selected_elements) #Temp list has the host element labels of all Rebars 

#Creating host element Set for each Rebar
obj=[]
element_list=temp_list[0]
for i in range(len(element_list)):
    obj.append(mdb.models['Model-1'].rootAssembly.instances['RUBBER'].elements[element_list[i]-1:element_list[i]])
mdb.models['Model-1'].rootAssembly.Set(elements=obj, name='PLY1_EMBED')

element_list=temp_list[1]
obj=[]
for i in range(len(element_list)):
    obj.append(mdb.models['Model-1'].rootAssembly.instances['RUBBER'].elements[element_list[i]-1:element_list[i]])
mdb.models['Model-1'].rootAssembly.Set(elements=obj, name='PLY2_EMBED')

element_list=temp_list[2]
obj=[]
for i in range(len(element_list)):
    obj.append(mdb.models['Model-1'].rootAssembly.instances['RUBBER'].elements[element_list[i]-1:element_list[i]])
mdb.models['Model-1'].rootAssembly.Set(elements=obj, name='BELT_1_EMBED')

####################################ply1 first four elements list
belt_1_crown_elements=mdb.models['Model-1'].rootAssembly.instances['BELT_1'].elements.getByBoundingBox(265,-40,0,307,10,0)
mdb.models['Model-1'].rootAssembly.Set(elements=belt_1_crown_elements,name='BELT_1_CROWN_ELEMENTS')

####################################ply2 first four elements list
belt_1_shoulder_elements=mdb.models['Model-1'].rootAssembly.instances['BELT_1'].elements.getByBoundingBox(265,-75,0,307,-40.99,0)
mdb.models['Model-1'].rootAssembly.Set(elements=belt_1_shoulder_elements,name='BELT_1_SHOULDER_ELEMENTS')

####################################sidewall elements list
first_point=Rim_end_point+5
last_point=Belt_end_point[0]-5
sidewall_elements=mdb.models['Model-1'].rootAssembly.instances['PLY1'].elements.getByBoundingBox(first_point,-100,0,last_point,100,0)
mdb.models['Model-1'].rootAssembly.Set(elements=sidewall_elements,name='SIDEWALL_ELEMENTS')

####################################sidewall elements set list
first_point=Rim_end_point
last_point=Rim_end_point+8
sidewall_elements=mdb.models['Model-1'].rootAssembly.instances['PLY1'].elements.getByBoundingBox(first_point,-100,0,last_point,100,0)
mdb.models['Model-1'].rootAssembly.Set(elements=sidewall_elements,name='SIDEWALL_ELEMENTS_SET')

####################################constraints and boundary conditions
#RIMNODES
ply1_rimnodes=mdb.models['Model-1'].rootAssembly.instances['PLY1'].nodes.getByBoundingBox(180,-100,0,Rim_end_point,0,0)
ply2_rimnodes=mdb.models['Model-1'].rootAssembly.instances['PLY2'].nodes.getByBoundingBox(180,-100,0,Rim_end_point,0,0)
rubber_rimnodes=mdb.models['Model-1'].rootAssembly.instances['RUBBER'].nodes.getByBoundingBox(180,-100,0,Rim_end_point,0,0)
rimnodes=ply1_rimnodes+ply2_rimnodes+rubber_rimnodes
mdb.models['Model-1'].rootAssembly.Set(elements=rimnodes,name='RIMNODES')
mdb.models['Model-1'].rootAssembly.sets['RIMNODES']

#symnodes
ply1_symnodes=mdb.models['Model-1'].rootAssembly.instances['PLY1'].nodes.getByBoundingBox(290,-0.5,0,350,0.5,0)
ply2_symnodes=mdb.models['Model-1'].rootAssembly.instances['PLY2'].nodes.getByBoundingBox(290,-0.5,0,350,0.5,0)
belt_1_symnodes=mdb.models['Model-1'].rootAssembly.instances['BELT_1'].nodes.getByBoundingBox(290,-0.5,0,350,0.5,0)
rubber_symnodes=mdb.models['Model-1'].rootAssembly.instances['RUBBER'].nodes.getByBoundingBox(290,-0.5,0,350,0.5,0)
symnodes=ply1_symnodes+ply2_symnodes+belt_1_symnodes+rubber_symnodes
mdb.models['Model-1'].rootAssembly.Set(elements=symnodes,name='SYMNODES')
mdb.models['Model-1'].rootAssembly.sets['SYMNODES']

#create surface
mdb.models['Model-1'].rootAssembly.Surface(side1Edges=mdb.models['Model-1'].rootAssembly.instances['RUBBER'].edges.findAt(((v_2_coord[0],0,0),)), name='INFSURF')

#create step
mdb.models['Model-1'].StaticStep(name='INFLATION', previous='Initial', initialInc=0.2, maxInc=1, nlgeom=ON)

#OUTPUT REQ
mdb.models['Model-1'].fieldOutputRequests['F-Output-1'].setValues(sectionPoints=DEFAULT, rebar=INCLUDE)
mdb.models['Model-1'].historyOutputRequests['H-Output-1'].setValues( sectionPoints=DEFAULT, rebar=INCLUDE)

#EMBEDED CONSTRAINTS
region1=mdb.models['Model-1'].rootAssembly.instances['PLY1'].sets['PLY1']
region2=mdb.models['Model-1'].rootAssembly.sets['PLY1_EMBED']
mdb.models['Model-1'].EmbeddedRegion(name='PLY1_CONS', embeddedRegion=region1,hostRegion=region2, weightFactorTolerance=1e-06, absoluteTolerance=0.0,fractionalTolerance=0.05, toleranceMethod=BOTH)
region1=mdb.models['Model-1'].rootAssembly.instances['PLY2'].sets['PLY2']
region2= mdb.models['Model-1'].rootAssembly.sets['PLY2_EMBED']
mdb.models['Model-1'].EmbeddedRegion(name='PLY2_CONS', embeddedRegion=region1,hostRegion=region2, weightFactorTolerance=1e-06, absoluteTolerance=0.0,fractionalTolerance=0.05, toleranceMethod=BOTH)
region1=mdb.models['Model-1'].rootAssembly.instances['BELT_1'].sets['BELT_1']
region2= mdb.models['Model-1'].rootAssembly.sets['BELT_1_EMBED']
mdb.models['Model-1'].EmbeddedRegion(name='BELT_1_CONS', embeddedRegion=region1,hostRegion=region2, weightFactorTolerance=1e-06, absoluteTolerance=0.0,fractionalTolerance=0.05, toleranceMethod=BOTH)

#PRESSURE LOAD
mdb.models['Model-1'].Pressure(name='PRESSURE', createStepName='INFLATION',region=mdb.models['Model-1'].rootAssembly.surfaces['INFSURF'], distributionType=UNIFORM, field='', magnitude=0.290,amplitude=UNSET)

#BOUNDARY CONDITION
mdb.models['Model-1'].XasymmBC(name='SYM_NODES', createStepName='Initial',region=mdb.models['Model-1'].rootAssembly.sets['SYMNODES'], localCsys=None)
mdb.models['Model-1'].DisplacementBC(name='RIMNODES_BC',createStepName='INFLATION', region=mdb.models['Model-1'].rootAssembly.sets['RIMNODES'], u1=0.0, u2=0.0, ur2=0.0, ur3=0.0, amplitude=UNSET, fixed=OFF, distributionType=UNIFORM,fieldName='', localCsys=None)

#no parts and assembly in inputfiles
mdb.models['Model-1'].setValues(noPartsInputFile=ON)

#job creation
mdb.Job(name='axi', model='Model-1', description='', type=ANALYSIS, 
    atTime=None, waitMinutes=0, waitHours=0, queue=None, memory=90, 
    memoryUnits=PERCENTAGE, getMemoryFromAnalysis=True, 
    explicitPrecision=SINGLE, nodalOutputPrecision=SINGLE, echoPrint=OFF, 
    modelPrint=OFF, contactPrint=OFF, historyPrint=OFF, userSubroutine='', 
    scratch='', resultsFormat=ODB, multiprocessingMode=DEFAULT, numCpus=1, 
    numGPUs=0)

#submit job
mdb.jobs['axi'].setValues(numGPUs=1)
mdb.jobs['axi'].submit(consistencyChecking=OFF)









