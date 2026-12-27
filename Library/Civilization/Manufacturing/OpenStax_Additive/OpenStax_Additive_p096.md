OpenStax · Additive Manufacturing Essentials · published 2025-03-05 · PDF page 96
https://assets.openstax.org/oscms-prodcms/media/documents/Additive_Manufacturing_Essentials_-_WEB.pdf
© Rice University · CC BY-NC-SA 4.0 · https://creativecommons.org/licenses/by-nc-sa/4.0/ · Access for free at openstax.org. Adapted PDF text, images omitted.
---
Furthermore, because the AM industry developed so rapidly, individual software startup companies focused on single
basic functions. For example, startup software ‘X’ focused on build planning while software company ‘Y’ focused on build
process simulation, while software company ‘Z’ focused on cloud-based systems that focuses on digital encryption of AM
data.
Given such a market, the AM software landscape is an assortment of large and startup software companies attempting
to meet consumer needs, while larger well-established companies continue to acquire startups. However, after
acquisition, true integration is a major time investment, so, often, modules of software or simply the MVP of the startup
is repackaged with a large company’s branding. This results in the AM designer being flooded with software solutions
from companies both large and small for various steps of the process, with varying degrees of overlap from product to
product. The designer is left with questions such as: Which software has more functionality? Which software is more
reliable? Which software is the least expensive? Can’t I simply have one software to represent the digital value chain from
concept generation to part fabrication?
Recall from earlier in this chapter the tables that showcase the different software companies that offer AM toolsets. You
can see that a single designer could utilize up to 6 different types of software to get from DfAM concept through
hardware inspection! This is a significant challenge for interoperability of digital files transfer and huge annual software
maintenance costs to maintain.
From an interoperability standpoint, imagine that you are a designer and you create a metallic AM Laser Powder Bed
concept where you want topological optimization, cellular features, and smooth surfaces in your 3D CAD program of
choice. After realizing that your 3D CAD software doesn’t create these feature types easily, you need to export to a
standalone software to create these features so you import the 3D CAD definition into the standalone software to create
these features separate from their native format. It is important to acknowledge that at each step there are risks of
unintentionally altering the part model when entering a new software different than the native 3D CAD program.
Fortunately, leading developers are working on answers to these problems, mainly by providing platforms that allow
users to remain in native 3D CAD throughout the digital chain. The table below outlines the existing risks to users, and
acknowledges the solutions being developed today.
Software
Process
Function
Risk | Development
Step
1
CAD → Top
Opt
Top opt software doesn't import
geometry correctly
Rolled into one CAD environment, no import needed
Step
2
Top Opt →
CAD
CAD software must change
'dumb' solid model correctly
Rolled into one CAD environment, no import needed
Step
3
CAD → FEA | If part features too complex,
FEA sofware may not mesh
correctly
Rolled into one CAD environment, no import needed.
Special meshing and smoothing algorithms are being
developed
Step
4
CAD → FEA | FEA sofware may not mesh
correctly on 2nd attempt
Rolled into one CAD environment, no import needed.
Special meshing and smoothing algorithms are being
developed
Step
5
FEA → CAD | .STL file may be too large
depending on triangle
resolution
Rolled into one fluid CAD environment that better
handles high resolution models. Special meshing and
smoothing algorithms are being developed
Step
6
.STL → Build
Plan
Software
Build planning software may
struggle with large .STL file size
Rolled into one fluid CAD environment that better
handles high resolution models.
Table 4.9
