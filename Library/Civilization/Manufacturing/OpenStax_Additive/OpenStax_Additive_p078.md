OpenStax · Additive Manufacturing Essentials · published 2025-03-05 · PDF page 78
https://assets.openstax.org/oscms-prodcms/media/documents/Additive_Manufacturing_Essentials_-_WEB.pdf
© Rice University · CC BY-NC-SA 4.0 · https://creativecommons.org/licenses/by-nc-sa/4.0/ · Access for free at openstax.org. Adapted PDF text, images omitted.
---
3D CAD Software Name | Parent Software Company
Fusion 360 | Autodesk
Inventor | Autodesk
Creo | PTC
CATIA | Dassault
SolidWorks | Dassault
NX | Siemens
Solid Edge | Siemens
Table 4.2
The Sculpteo Blog (https://openstax.org/l/AMSculpteo) maintains a relatively up to date list of open source CAD software
that you can use, as well.
Since each software outputs its own coding structure, AM’s primary working solution has been to use a common file
language that AM machines can understand. To achieve this, 3D solid models are typically converted into a neutral .STL
file that any AM build software can read and interpret. A .STL file is a faceted representation of the part that is created by
tessellation, a process that approximates the boundary of an object with many triangles. Tessellation is an arrangement
of polygons closely fitted together in a repeated pattern without gaps or overlapping, in this case triangles.
The STL File
The number of triangles of a .STL file depends on the user-defined output resolution from the CAD system. The more
triangles created, the more accurate the tessellation, but the larger the .STL file size. Conversely, fewer triangles
results in a smaller file size but a coarser approximation.
It is helpful for a designer to recognize what types of individual features the AM part will have and how .STL file
resolution may impact the design. Without modification, the AM machine will print whatever the .STL surface is
defined as. As such, coarse surfaces will look highly faceted after being printed. If the design involves many rounded
features, then it may be worthwhile to define a higher resolution .STL output within your 3D CAD system prior to
exporting to a .STL file. The higher resolution output settings can be accomplished differently depending on the CAD
system. Some CAD systems require a triangulation factor value input prior to .STL file export. Other CAD systems
simply output a .STL file based on the visualization settings. Explore each CAD system .STL file export settings
carefully prior to .STL file creation.
While .STL is often still the primary solution for converting CAD into machine language for a specific AM system, other
solutions are in development. Their main objective is to eliminate the .STL step and allow users to go straight from
CAD to the AM machine.
Historically, the .STL file was the first type of digital format developed for the rapid prototyping technology,
Stereolithography. This was first developed in the 1980’s and the file protocol hasn’t changed since.
Figure 4.4 shows different levels of detail in triangulations in an .STL file.
