OpenStax · Additive Manufacturing Essentials · published 2025-03-05 · PDF page 79
https://assets.openstax.org/oscms-prodcms/media/documents/Additive_Manufacturing_Essentials_-_WEB.pdf
© Rice University · CC BY-NC-SA 4.0 · https://creativecommons.org/licenses/by-nc-sa/4.0/ · Access for free at openstax.org. Adapted PDF text, images omitted.
---
Figure 4.4 Triangulation of a .STL file. (credit: Modification of “STL triangulations of the pipe wall,” in Morente, A. et al, “ A
Highly Scalable Direction-Splitting Solver on Regular Cartesian Grid to Compute Flows in Complex Geometries Described
by STL Files.” Fluids, Volume 8. 2023. CC BY 4.0)
Balancing .STL file size and accuracy is a challenge for complex 3D CAD models, especially, if the models have cellular
features incorporated in them.
When exporting .STL files there can be a number of errors.
• Export Issues
◦ Resolution tolerance too low, leads to low quality surface curvature
◦ Multiple bodies/faces present during export – multiple shells, overlapping faces
• Conversion issues
◦ Inverted normals
◦ Bad contours, mesh holes
◦ Overlapping/intersecting triangles
Though not all AM machines use them, the good news is that there are alternative formats to the .STL file that have been
developed recently. One alternative format is the Additive Manufacturing File (AMF). This file format is an XML-based
format that includes information beyond the .STL file. Specifically, the AMF includes 1) units and object metadata 2) color
and texture 3) multiple materials/gradients 4) optional curved triangles.
Another alternative is the 3D Manufacturing Format (3MF) file format. It is also an XML-based format that includes 1)
units and object metadata 2) color and texture 3) multiple materials/gradients 4) beam lattice elements 5) support
structure information. Persuading AM machine equipment manufacturers to adopt these alternative types of formats
can be difficult. Some machine manufacturers do and others do not.
Many of the large 3D CAD software companies are directly working with the AM machine manufacturers to export the
native 3D CAD solid model directly to the machine code, thereby skipping the intermediate step of the .STL, AMF or 3MF
formatting altogether. Though an incredibly promising advancement, only specific software companies have partnership
agreements with specific machine manufacturers. This results in an unclear definition of which file format from which
specific 3D CAD software is compatible with which AM machine type. Though incredibly inefficient and antiquated, the
.STL file is the common language ubiquitous to software and machine manufacturers until further development.
Topology Optimization/Generative Design
Powder bed fusion allows for incredibly complex metallic structures to be created. This creativity unlocks design
potential that is virtually impossible to fabricate using traditional manufacturing methods. There are two basic
approaches to create organic structures for AM:
Topology optimization is a mathematical output from FEA (Finite Element Analysis). The FEA drives where material is
placed such that the material layout is optimized within a design space, for a given set of loads, boundary conditions and
constraints with the goal of maximizing the performance of the system for the given application. While accurate,
topology optimization output can pose issues in terms of file format and detail resolution which limits viability, especially
for very complex designs.
Generative design also encompasses the FEA behind topology optimization acknowledging the same criteria to
