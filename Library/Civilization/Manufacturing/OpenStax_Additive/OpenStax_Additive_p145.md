OpenStax · Additive Manufacturing Essentials · published 2025-03-05 · PDF page 145
https://assets.openstax.org/oscms-prodcms/media/documents/Additive_Manufacturing_Essentials_-_WEB.pdf
© Rice University · CC BY-NC-SA 4.0 · https://creativecommons.org/licenses/by-nc-sa/4.0/ · Access for free at openstax.org. Adapted PDF text, images omitted.
---
Company
Relation to Digital
Thread
Application or Use Case
Dassault
Systemes
Dassault Systeme’s
SIMULIA Portfolio offers
software that can
simulate structural
mechanics,
computational fluid
dynamics, and
electromagnetic fields.
Eviation Aircraft set out to create a nine-passenger, 100% electric-powered
aircraft that could reach a cruising speed of 280 miles per hour. Utilizing
Dassault Systemes’s software, Eviation was able to simulate the
aerodynamic behavior of their design, and identify the dynamic and static
loads that would occur during flight. The cloud capabilities of the software
allowed the easy sharing of ideas and collaboration across different
disciplines.
nTopology | nToplogy’s platform
provides the tools to
effectively lightweight
part design, as well as
automatically optimize
the topology of the
part’s geometry.
Cobra Aero, a US-based UAV designer, wanted to find a way to design and
manufacture lighter engines in order to decrease drag on their UAVs and
increase flying efficiency. Utilizing the nTop platform, Cobra Aero was able
to introduce an internal lattice structure to their air-cooled engine cylinder,
replacing the external fin structure which they used previously. In testing,
the new design was more efficient at cooling in every possible case.
Table 7.3
Build Monitoring
As we continue to build out a model of the digital thread that for the AM workflow the area that arguably has the most
data (in terms of pure memory required) is monitoring of each layer in the build. Any 3D printing process is built on the
concept of consolidating layers upon other layers to build a fully dense part. Most printing processes have a layer
thickness somewhere in the range of 40-150 microns which translates to potentially thousands of build layers per part.
This ultimately becomes the single biggest area for variability for a 3D Printed part. From a 3D printing digital thread
perspective there are a few concepts that we will cover.
The first area is simply being able to document process details about each build during the process of construction as
well as compiling data from each individual layer. Depending on the printer modality there are different levels of detail
that can and should be monitored during the process. In nearly all printers some elements of the machine operation
should be documented (temperature, layer thickness, inert gas flow, energy inputs). For most machines, the operator
has some levers to pull on this when they start the build. Lower cost printers generally do not have much in the way of
sensors that can output to an accessible software data stream. This leaves the user in a trusting position to make sure
that the part is constructed in a way that meets the requirements. As the industry targets more applications in the
production environment, the demand from customers is that machine manufacturers allow access to a variety of sensors
within the machines to enable full build visibility.
Some examples of build monitoring platforms are shown in the following table. EOS and Renishaw enable build
monitoring data through their DMLS Platforms. 3D Systems Examines the Build Process of Polymer Laser Sintering
