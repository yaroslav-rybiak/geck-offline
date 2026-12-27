OpenStax · Additive Manufacturing Essentials · published 2025-03-05 · PDF page 80
https://assets.openstax.org/oscms-prodcms/media/documents/Additive_Manufacturing_Essentials_-_WEB.pdf
© Rice University · CC BY-NC-SA 4.0 · https://creativecommons.org/licenses/by-nc-sa/4.0/ · Access for free at openstax.org. Adapted PDF text, images omitted.
---
optimize material, which it then utilizes to generate a viable design via an algorithm. It is often used as a design
exploration strategy in which designers input multiple design goals in the form of parameters such as performance or
spatial requirements, materials, manufacturing methods, and cost constraints. Historically, exploring a series of viable
designs would require many hours from engineers to build them manually in CAD, but generative software uses
machine learning to explore all of the possible permutations of a solution and quickly generates a number of design
alternatives. The software tests and learns from each iteration based on what works and what does not.
Most of the software found in Table 4.3 offers either topology optimization or generative design as an approach to
reduce weight, increasing functionality during 3D CAD model development in Step 1. Either approach is effective in
creating structure that solves the objective function of design with the least amount of material necessary. Details of
topology optimization and generative design can be found below.
Analysis
After a part concept has been generated using topology optimization or generative design, it is then critically important
to validate that the design is structurally robust using finite element analysis (FEA) software. This software is a
computerized method for predicting how a product reacts to real-world forces, vibration, heat, fluid flow, and other
physical effects. Finite element analysis shows whether a product will break, wear out, or work the way it was designed.
It is called analysis, but in the product development process, it is used to predict what is going to happen when the
product is used.
Note that generative design software often uses artificial intelligence to perform multiple iterations of a design so that it
is inherently performing FEA while the part is being generated. However, it is worthwhile to check structural robustness
relative to the design intent using a different FEA software that would offer a non-biased perspective.
FEA/Topology Optimization/Generative Software Name | Parent Software Company
ANSYS Mechanical | ANSYS
SimScale | SimScale
COMSOL Multiphysics | COMSOL, Inc.
HyperWorks | Altair Engineering
Autodesk Simulation | Autodesk
Nastran | Hexagon MSC, Siemens PLM
Abaqus | Dassault
Hexagon | MSC
APEX | Hexagon MSC
Generate | PTC Creo
nTop Platform | nTopology
CogniCAD | ParaMatters
Table 4.3
When the design is validated using FEA software, the software identifies areas in the structure that need to be changed
to ensure safe structural integrity to the overall part. This input is then fed back to the 3D CAD systems, and another
topological optimization simulation is started. This iterative approach allows for a part to maintain a minimal amount of
weight while concurrently being structurally validated, although iterating is sometimes easier said than done, and the
workflow is ever-evolving. Certain topology optimization and generative software programs have issues resolving
models and smoothing the 3D bodies for export to analyze, especially when the export output is .STL, since most
