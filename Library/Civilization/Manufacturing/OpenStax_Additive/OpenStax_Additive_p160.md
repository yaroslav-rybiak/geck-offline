OpenStax · Additive Manufacturing Essentials · published 2025-03-05 · PDF page 160
https://assets.openstax.org/oscms-prodcms/media/documents/Additive_Manufacturing_Essentials_-_WEB.pdf
© Rice University · CC BY-NC-SA 4.0 · https://creativecommons.org/licenses/by-nc-sa/4.0/ · Access for free at openstax.org. Adapted PDF text, images omitted.
---
costs, more specifically, the part costs of an AM part are specific to the AM process and material. To determine the AM
part cost, a cost model can be applied. The AM cost model is specific to each AM process and generally is made up of
printing costs, material costs, and post-processing costs. A simplified cost model created by Dr. Tim Simpson of Penn
State is shown below. This cost model describes the Metal Laser Powder Bed Fusion process for a single laser, but the
same type of thought process can be applied to any AM process to generate an equivalent cost model.
User-defined inputs:
1. Material (see Table 8.1)
2. Part Volume (mm3), including supports
3. Max part height (mm)
4. Machine operating cost ($10-30/hr)
5. Pre-Processing/Post-Processing Cost (30%-40%)
Am Material Data | Ti64 | IN718 | SS316L | AlSi10Mg
Density (kg/(mm3) | 4.41E-6 | 8.5E-6 | 7.9E-6 | 2.67E-6
Build rate (mm3/s) | 9.0 | 4.2 | 2.0 | 7.4
Layer Height (mm) | 0.06 | 0.04 | 0.02 | 0.03
Recoat Time (sec) | 9 | 9 | 12 | 12
Powder Cost ($/kg) | $250-500 | $120-$180 | $70-$100 | $70-$90
Table 8.1
Outputs:
Starting with material, you must consider that the metallic powder feedstock is 5-10x more expensive per kilogram than
the equivalent bar stock of the same material. If you were to consider the cost of material alone, you would have to
reduce material by 80-90% to have a good business case for AM with a part-for-part substitution. This is achievable only
in rare cases where you have significant processing and associated material waste from the original stock material.
Next the hourly cost of the machine is calculated by estimating the depreciation per hour over some assumed useful life.
Typically, this is 5-7 years at 4000-6000 printing hours since this technology is changing so rapidly.
Printing speed is where this cost model should be calibrated to a specific machine to be more accurate, and certainly
depends on the number of lasers and even the part geometry as parts with extremely complex or thin wall features can
take longer to scan. For a first pass estimate, a single laser build rate is considered around 8-30 cm3/hr. for most singlelaser PBF systems. Unfortunately, this is more like an entitlement number, so it can be assumed that you’d achieve on
average about 80% of this build rate consistently. To account for this, the build rate is divided by 80% in the cost model
formula. Printing time is not only a function of laser speed, but also needs to account for the recoating time where fresh
powder is spread over the build box to get ready for the next layer of printing. This is called the recoat time and is
typically 6-10 seconds on current Laser PBF machines. The total time spent recoating is based on part height and layer
thickness and this per layer recoat time as relayed in the formula above.
The final part of the AM cost model is the post-processing. The next section dives into why the post-processing costs vary
by AM process, and they also vary by application since it is very design driven. For this simplified cost model, the postprocessing costs can be considered between 30-40% of the total part costs. (We typically use a source such as the
Wohler’s Report to attain baseline costs.) The total part costs can then be calculated by scaling the AM printing costs +
material costs by this 40% markup to account for final post-processing.
While this cost model is specific to Laser Powder Bed Fusion with a single laser, it illustrates how you could build a
process specific (even machine specific) cost model for your organization by including factors such as material costs,
