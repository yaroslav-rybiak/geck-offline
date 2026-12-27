OpenStax · Additive Manufacturing Essentials · published 2025-03-05 · PDF page 13
https://assets.openstax.org/oscms-prodcms/media/documents/Additive_Manufacturing_Essentials_-_WEB.pdf
© Rice University · CC BY-NC-SA 4.0 · https://creativecommons.org/licenses/by-nc-sa/4.0/ · Access for free at openstax.org. Adapted PDF text, images omitted.
---
concept is the first opportunity to design to the requirements before we have a constraint of a specific manufacturing
method.
The AM journey requires a 3D file and follows a similar digital workflow regardless of the AM process employed. The
source for the future 3D object can originate from Computer Aided Design (CAD) or from a 3D scanning source such as
structured light, Magnetic Resonance Imaging (MRI), or Computed Tomography (CT). Once available in a 3D file, the
source data will be turned into an STL file.
The STL file format originally hails from stereolithography and can only describe the surface geometry of a threedimensional object. It does not relay any other information, including color, material, or texture. The STL file describes an
unstructured, triangulated surface by unit, and vertices of the triangles use a three-dimensional Cartesian coordinate
system. STL files contain no scale information and have arbitrary units. There are many efforts afoot to replace the STL
file because, while simple, it contains little real information making the task of tracking and documenting changes
difficult. One approach is to stay in the native CAD format which has the advantage that, if changes are made to the file
for printing, they could be traced back to the design file.
The build file is the next step in the workflow. The build file can be just a single part or part number but could also be
multiple parts, part numbers, test coupons, etc. It is very important to remember that the original engineering design
may or may not specify items like orientation during the build, but this a requirement for the build file. The build file is
very important to ensure consistent results, expected results, economic results and compliance. The build file should be
treated like a released engineering or manufacturing drawing. It is akin to a forging die that is employed to manufacture
parts over and over.
From here our build file will be sliced into finite 2D layers. Recall that the computers in 3D printing typically only concern
themselves with a layer at a time, so each slice represents a build layer. Once sliced, a tool path is generated, and the
shape can be printed.
Figure 1.2 From CAD to part. The 3D CAD model is saved as an STL file, which is processed by the slicing software. The
layer slices and tool path are next, followed by the actual printing via a 3D printer to produce the final, physical 3D
object.
Post-processing is the name given to a host of manufacturing processes employed after the 3D printing step. These
processes serve to finish an AM part by improving the appearance or material properties after it has been printed. These
processes could be, but are not limited to, material removal, thermal processing, and surface treatments. The printed
shape can be dimensionally measured to ensure consistency to the original drawing or source file.
What Does STL Stand For?
Similar to JPEG or GIF, the STL file name (or extension) is regularly used without much consideration to what it means.
In the case of STL, this is helpful because there are several accepted terms associated with it. The abbreviation initially
stood for stereolithography, a common additive manufacturing technique. But since STL files are used for other
processes within additive manufacturing, it has been re-associated with two other terms. “Standard triangle
language” refers to the surface of an object being broken into a series of triangles. And “standard tesselation
language” refers to the surface being made up of a series of shapes (or tiles) that do not overlap. None of these
perfectly describe all of the potential use cases of the STL file, so most people in the field simply use the abbreviation
– just like other file extensions.
