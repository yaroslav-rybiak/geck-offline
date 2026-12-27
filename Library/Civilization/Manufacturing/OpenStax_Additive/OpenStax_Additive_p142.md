OpenStax · Additive Manufacturing Essentials · published 2025-03-05 · PDF page 142
https://assets.openstax.org/oscms-prodcms/media/documents/Additive_Manufacturing_Essentials_-_WEB.pdf
© Rice University · CC BY-NC-SA 4.0 · https://creativecommons.org/licenses/by-nc-sa/4.0/ · Access for free at openstax.org. Adapted PDF text, images omitted.
---
the airfield. Large aircraft rely on thousands of parts, and airlines and other organizations have can have significant
logistical challenges to keep them in stock at every possible location they may be needed. Shipping them takes time and
money, so distributed manufacturing is an efficient and effective means of repair. (credit: U.S. Air Force photo by Staff
Sgt. Marquis Russel on DVIDS, Public Domain).
Security and IP Considerations
The digital nature of the AM process has many positives that enable the flexibility in production approaches, rapid
collaboration, and the ability to produce parts without costly tooling. However, one of the implications of this flexibility is
the reliance on digital files that on the surface do not have much in the way of intelligence built into them. A standard
CAD, STEP, or STL file may dictate geometric requirements, but other details such as materials, quantity, and who (or who
is not) authorized to print the file are not controlled as a default. Compared to traditional manufacturing, this has
profound implications for manufacturers as they think about AM as an end-to-end solution for production and how it
relates to the security of their product designs as well as intellectual property.
From a design security standpoint, we have to take a step back to understand the different models that organizations
may use to produce 3D printed products. The first approach may be to have an internal 3D printing production capability
that allows them to control the full process from start to finish. In this scenario, the main security considerations remain
internal to the employees and systems of the organization. An alternative approach to fully internalized AM is the
scenario where the printing is done externally at a contract manufacturer. This tends to organize itself in which the
parent organization develops and owns the engineering designs and shares these digital files with a manufacturer. Users
should make sure that they fully define the extent of these relationships and how much leeway the final manufacturer
has in building the parts. For example, defining the full extent of the production process is very important. Aspects such
as build orientation, printer, and material parameters should be well defined and documented in any relationship. It
should also be made clear that there are strict limitations on production of the parts to the amount ordered.
This brings us to a second and important consideration for the digital thread: intellectual property (IP). The wider
availability of AM technologies, due to lowered costs and increased quality, has increased access to the machines and
materials. The ability to produce an individual design is available to far more people and organizations. This means that
control of the digital designs, especially those with critical IP design data, opens up new risks for manufacturers. One
risk is that someone or a competitor may copy a design and produce it on their own 3D printing system. Additionally,
someone may take a design and produce it in such a way that was not intended. For example, a part could be
counterfeited or produced on a subpar printing process; if subsequently delivered to a customer, the lower-quality,
knock-off part if it could cause injury or equipment damage. In such a case, it is not always clear where the liability or
fault lies: Is it the design owner, the material supplier, or machine operator/manufacturer? While these are all serious
concerns, there are companies such as Identify3D who are looking to enhance the security of the 3D printing file
process.
An alternative risk is the one posed by the technology capabilities itself. For example, 3D scanners were developed in
part to capture the geometry of existing parts. When used within an organization, there is no IP risk. However, the same
devices can be used to copy other designs and completed products in order to counterfeit them or repurpose the
design. To counter some of these efforts, companies can use novel materials or create elements that show authenticity.
For example, the geometric flexibility of 3D printing allows also unique markings to be made on the inside/outside of the
part in such a way that it cannot be easily scanned or replicated. With other types of IP theft, such as copying the
materials mix, companies may protect information and issue non-disclosure agreements among their employees,
contractors, and suppliers. There are even practices of inserting tracer materials to show the authenticity of a build.
7.4 Simulation
Learning Objectives
By the end of this section, students will be able to:
• Describe the use cases of simulation and their impact on the digital thread.
• Differentiate between part simulation, build simulation, and other simulation types.
• Understand the importance and several means of build monitoring.
Part simulation is a part of the additive manufacturing workflow that has been becoming increasingly more prevalent.
Visualizing and analyzing the structural properties of a part is an integral step in producing high-quality, effective
components with the hope to reduce iterations and failed builds. We discussed simulation approaches in earlier chapters
and the aim of this section is to tie in the technical approaches we’ve covered with the digital thread structure. There are
two main facets of simulation that will be considered for this context including part simulation and build/process
simulation. Ultimately, these two approaches are heavily reliant on one another as well as the full context of the printing
