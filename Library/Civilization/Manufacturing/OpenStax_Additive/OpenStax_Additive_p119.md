OpenStax · Additive Manufacturing Essentials · published 2025-03-05 · PDF page 119
https://assets.openstax.org/oscms-prodcms/media/documents/Additive_Manufacturing_Essentials_-_WEB.pdf
© Rice University · CC BY-NC-SA 4.0 · https://creativecommons.org/licenses/by-nc-sa/4.0/ · Access for free at openstax.org. Adapted PDF text, images omitted.
---
have the necessary approvals from the part customer or 3rd party.
Because the objective of OQ is to demonstrate that the machine and feedstock combination are capable of repeatedly
making hardware that conforms to specification, the following are often part of an OQ:
Test material comes from the full volume of the machine that will be used for production: While this is potentially the full
build volume of the machine, in many cases, certain parts of the build volume, will not be used to make production
hardware. In this case, test material would not come from these regions, and the qualification documents would state
which areas of the build volume are excluded. An example of this is shown in Figure 6.3.Qualification Volume is the
portion of the build volume qualified to make the specified hardware.
Figure 6.3 Relationship Between Build Volume and Qualification Volume
Multiple lots of material: While some specifications allow all of the test material to come from a single build, others will
require 2 or more builds. These builds may allow the same feedstock lots, or they may require different feedstock lots.
Producers consider the same options for post-processing operations. The objective is to show that the machine can
produce conforming material multiple times. The specification may even require that the builds be non-consecutive or
that the feedstock contain a range of chemistry within the range allowed by the feedstock specification. In the case of
this example, chemistry and microstructure tests will be done on material in the grip areas of the specimens, but
additional coupons or excess material could also be used. (A coupon is a small piece of material that is used as a
representative of the entire build for the purposes of testing. It is common in AM and other areas of fabrication.) It
should be noted that designing the test builds for qualification to meet all of the coupon size, orientation, and location
requirements can be quite challenging. Making spare coupons is recommended because it is possible to have a “bad”
test that would then invalidate the qualification by having insufficient tests.
Machine performance during builds meets specification requirements: This means that the machine being qualified
performs as expected during the qualification builds, without any anomalies that would require the build to be stopped
or the parts to be rejected, such as a loss of shielding gas or input energy.
Hardware meets specification requirements: This means that the parts and coupons built during the qualification builds
meet all of the specification requirements for chemistry, microstructure, dimensions, NDT, minimum mechanical
properties, and so on.
Consistent mechanical properties: While the specifications for many engineering materials require that their mechanical
properties meet the minimums in the specification, newer ones are beginning to require that the population of the
material used for qualification match or be more consistent that that used in generating the design values. The reason is
to show that not only does the material meet minimum properties, but that the process/machine is sufficiently in control
to prevent drift over the production run that could result in the part having low properties that are not detected in lot
acceptance testing. While only a few AM specifications currently require this, it may become more common as AM moves
to more critical applications.
An example of this is shown in Table 6.1. Note the bottom three rows of the table, which contain the mean, standard
deviation, and mean – 3 standard deviations. The high scatter in the X-Direction testing (41 MPa standard deviation,
versus 20 MPa for the design value population) means that the potential minimum values for the process (899 UTS and
849 YS) falls below that of the design value population, even though the actual values are all above the specification
