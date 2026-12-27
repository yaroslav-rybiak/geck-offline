OpenStax · Additive Manufacturing Essentials · published 2025-03-05 · PDF page 111
https://assets.openstax.org/oscms-prodcms/media/documents/Additive_Manufacturing_Essentials_-_WEB.pdf
© Rice University · CC BY-NC-SA 4.0 · https://creativecommons.org/licenses/by-nc-sa/4.0/ · Access for free at openstax.org. Adapted PDF text, images omitted.
---
inspection can be either passive (using background thermal energy to look for hot or cold spots) or active (applying heat
via flash lamps or the like and looking for hot or cold spots). Outside of AM, thermographic inspection is often used to
inspect areas where a coating may be bonded onto a surface to check for unbonded areas. This also takes advantage of
one of its advantages, which is being noncontact and able to inspect large areas quickly. Within AM, it is being developed
and implemented for process monitoring and in-situ NDT.
Process Monitoring, Process Control, and In-Situ NDT
Because of the difficulty of inspecting AM parts post-build, and the opportunity to inspect parts while they are being
built, process monitoring, process control, and In-Situ NDT are being implemented and developed. We will start with
defining the three terms:
• Process Monitoring – Monitoring the inputs and responses of a process while it is being performed to see that it is
operating within limits.
• Process Control – Using data from process monitoring to change the inputs to a process to keep it within desired
limits.
• In-Situ NDT - Inspections performed while a part is being made using AM.
Because AM is an inherently digital process, and because the machines produce large amounts of data, Process
Monitoring is the most widely applied of the three. Ideally, Process Monitoring is performed while the process is active,
although it can be applied post-built as part of an accept/evaluate/reject decision tree. A wide range of process
parameters can be monitored. These include input parameters (laser input power, recoater voltage, arc current, gas flow
rate, etc.) or output parameters (melt puddle size, bed surface temperature, laser energy, etc.). The key is reliably
determining how the parameters correlate with either an acceptable part, a rejectable part, or a suspect part that
requires further evaluation, which is made more challenging in that the definition may be geometry dependent. Making
this determination is being helped by the use of a range of data analytics and machine learning tools that are now
available.
Process Control will often use the same sensors and data as Process Monitoring. The difference is that the AM machine
uses the results of the sensing and analysis to determine if a process is going out of the desired limits and makes
changes to the input parameters to keep it within its desired limits. Needless to say, this must be done while the process
is active so the changes can be made as part of a closed loop. While not as widely used as Process Monitoring, Process
Control is beginning to appear on newer-generation AM machines with increasingly sophisticated sensors and analysis
methods.
Making parts without discontinuities is always the goal. Depending on the industry and the part requirements such as,
the criticality of the part and the level of confidence in the process, NDT may still be required. In AM, the best time to
perform this may be while the part is being built, either to achieve desired level of sensitivity and reliability, minimize
NDT cost, or to avoid continuing to add value to a part that is not acceptable. In-Situ NDT may look very much like
Process Monitoring and use the same sensors and analysis methods. The difference, however, is that the output of the
analysis is a determination that a region of a part contains or does not contain an unacceptable discontinuity and its
approximate size.
The decision to use Process Monitoring, Process Control, In-Situ NDT, or Post-Build NDT or some combination of the four,
and the methods to be used requires the input of a combination of disciplines and needs to be integrated into the
overall design and build of the system as part of the overall certification of that system.
Integration of NDT with Design and Analysis
Key to the effective use of NDT is knowing the size of discontinuities that can be detected. Ideally, the NDT methods used
to inspect a part can detect discontinuities that are smaller than those that will cause a part to not meet design intent;
that is, smaller than the applicable defect size. One measure of this is knowing the smallest possible discontinuity a
method can detect on a part, often referred to as the minimum detectable defect size, Because of the complexities of
part geometry, discontinuity geometry, operator skill, etc., however, having an absolute size for what can be detected in
a part is rarely possible. Thus, the term Probability of Detection (PoD) is used to refer to the size of discontinuity that can
be detected with a good chance of success. A typical definition of success is being able to find 90% of the discontinuities
above a certain size with 95% confidence. Depending on the material, part geometry, type of discontinuity and NDT
method, parts with either actual or simulated discontinuities in the locations of interest and of a range of sizes will
undergo NDT multiple times to statistically determine that value.
The final stage in integrating NDT with design and analysis is determining the effects of defects (EoD). That is, how do
different discontinuities of different sizes impact the performance of a material. This type of testing is often done when a
new material or process is introduced, or it is used for the first time in a new application, especially one that is loaded in
