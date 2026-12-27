OpenStax · Introductory Statistics 2e · published 2023-12-13 · PDF page 436
https://assets.openstax.org/oscms-prodcms/media/documents/introductory-statistics-2e_-_WEB.pdf
© Rice University · CC BY-NC-SA 4.0 · https://creativecommons.org/licenses/by-nc-sa/4.0/ · Access for free at openstax.org. Adapted PDF text, images omitted.
---
TRY IT 8.11
A student polls their school to see if students in the school district are for or against the new legislation regarding
school uniforms. They survey 600 students and finds that 480 are against the new legislation.
a. Compute a 90% confidence interval for the true percent of students who are against the new legislation, and
interpret the confidence interval.
b. In a sample of 300 students, 68% said they own an iPod and a smart phone. Compute a 97% confidence interval for
the true percent of students who own an iPod and a smartphone.
“Plus Four” Confidence Interval for p
There is a certain amount of error introduced into the process of calculating a confidence interval for a proportion.
Because we do not know the true proportion for the population, we are forced to use point estimates to calculate the
appropriate standard deviation of the sampling distribution. Studies have shown that the resulting estimation of the
standard deviation can be flawed.
Fortunately, there is a simple adjustment that allows us to produce more accurate confidence intervals. We simply
pretend that we have four additional observations. Two of these observations are successes and two are failures. The
new sample size, then, is n + 4, and the new count of successes is x + 2.
Computer studies have demonstrated the effectiveness of this method. It should be used when the confidence level
desired is at least 90% and the sample size is at least ten.
EXAMPLE 8.12
Problem
A random sample of 25 statistics students was asked: “Have you smoked a cigarette in the past week?” Six students
reported smoking within the past week. Use the “plus-four” method to find a 95% confidence interval for the true
proportion of statistics students who smoke.
Solution
Six students out of 25 reported smoking within the past week, so x = 6 and n = 25. Because we are using the “plus-four”
method, we will use x = 6 + 2 = 8 and n = 25 + 4 = 29.
Since CL = 0.95, we know α = 1 – 0.95 = 0.05 and | = 0.025.
– EBP = 0.276 – 0.163 = 0.113
+ EBP = 0.276 + 0.163 = 0.439
We are 95% confident that the true proportion of all statistics students who smoke cigarettes is between 0.113 and
0.439.
Solution
USING THE TI-83, 83+, 84, 84+ CALCULATOR
Press STAT and arrow over to TESTS.
