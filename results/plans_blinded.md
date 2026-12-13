# Blinded Enhancement Plans (P01 to P20)

Each plan is for one course that the early warning model (M3 LightGBM) flagged as at risk of becoming low-rated. It is built only from the first 20% of the course's reviews.

How to read a plan:

- **Predicted risk**: the model's out-of-fold probability that the course becomes low-rated.
- **Priority**: an aspect that pushed the prediction towards "low-rated" ($c_a > 0$) and has at least one negative early sentence. Priorities are ranked by $c_a$, at most 3.
- $c_a = \phi(m_a) + \phi(s_a)$: the SHAP contribution of the aspect's mention rate and negative share, in log-odds units.
- **Negative sentences**: how many early sentences were assigned to the aspect and labelled Negative.
- **Evidence**: short paraphrases of the most negative sentences. No learner text is quoted and no names are given.
- **Actions**: taken word for word from a fixed action library.
- **Notes**: aspects the model relied on ($c_a > 0$) that have no negative early sentence to act on.

Rate each plan with the sheet `plan_ratings_A.xlsx` or `plan_ratings_B.xlsx` (see its Guide tab).

---

## P01: Database Management Essentials

Predicted risk: 0.915

**Priority 1: Assessment** ($c_a$ = 0.480; 14 negative sentences)

- Evidence:
  - A learner advised others not to take the grading seriously.
  - Assignment instructions were hard to follow: they were scattered across several unconnected files, and the language was weak.
  - Video playback kept stalling, so a learner could not finish the exercises in the time they had.
- Actions:
  - rewrite instructions and add a rubric with an example answer
  - check every quiz item against lecture content and remove or fix mismatches
  - add a regrade route and calibrate peer review with sample marked work

**Priority 2: Course** ($c_a$ = 0.256; 10 negative sentences)

- Evidence:
  - Table and field names in the material were confusing and inconsistent.
  - Learners felt the teaching team was not involved enough.
  - Practice problems seemed only loosely linked to the material, and the course seemed to push learners to buy the textbook.
- Actions:
  - map each module to the stated learning outcomes and fill gaps
  - update outdated examples and datasets

**Priority 3: Instructor** ($c_a$ = 0.059; 5 negative sentences)

- Evidence:
  - Learners reported no help at all from the teaching staff.
  - The teaching was judged poor, with no support available.
  - The teaching style did not hold attention.
- Actions:
  - add short instructor check-in videos or forum replies each week
  - re-record the lowest-rated explanations with worked examples
  - add a FAQ built from early learner questions

Notes: none.

Reminder: SHAP shows what the model relied on, not causes.

---

## P02: Introduction to Software Product Management

Predicted risk: 0.940

**Priority 1: Assessment** ($c_a$ = 0.238; 7 negative sentences)

- Evidence:
  - The material leaves out hands-on tools and how the job is really carried out.
  - Graded work could only be completed after paying for an upgrade, so a free learner could not finish.
  - The course did not seem to address the real problems a software product manager faces.
- Actions:
  - check every quiz item against lecture content and remove or fix mismatches
  - rewrite instructions and add a rubric with an example answer

**Priority 2: Course** ($c_a$ = 0.190; 11 negative sentences)

- Evidence:
  - A learner could not tell what they had learned.
  - The content was seen as a set of unsupported, rigid slogans.
  - The material lacks practical tools and real working detail.
- Actions:
  - map each module to the stated learning outcomes and fill gaps
  - update outdated examples and datasets
  - add a short course map at the start of each week

**Priority 3: Technology** ($c_a$ = 0.162; 1 negative sentence)

- Evidence:
  - A learner felt that one external web link was the only useful part of the course.
- Actions:
  - fix the reported faults and test every link and notebook
  - add a setup guide with version numbers

Notes: none.

Reminder: SHAP shows what the model relied on, not causes.

---

## P03: Introduction to Data Science in Python

Predicted risk: 0.973

**Priority 1: Workload** ($c_a$ = 0.472; 114 negative sentences)

- Evidence:
  - A learner concluded that the exam could not be passed.
  - The course was judged poorly taught and poor value for money.
  - Lessons were felt to be far too brief, and the teacher seemed distant from learners.
- Actions:
  - add a prerequisite check at the start
  - correct the stated weekly hours using learner reports
  - split the heaviest week or move optional material to an appendix

**Priority 2: Assessment** ($c_a$ = 0.257; 131 negative sentences)

- Evidence:
  - A learner could not run the assignments easily.
  - Learners do not see a model solution after finishing an assignment.
  - The videos and content felt scattered, and the homework did not match the lectures.
- Actions:
  - check every quiz item against lecture content and remove or fix mismatches
  - rewrite instructions and add a rubric with an example answer

**Priority 3: Technology** ($c_a$ = 0.244; 112 negative sentences)

- Evidence:
  - The notebooks shown on screen were hardly explained.
  - The lectures were judged to be of no use.
  - No model solution is shown after an assignment is completed.
- Actions:
  - fix the reported faults and test every link and notebook
  - add a setup guide with version numbers

Notes: none.

Reminder: SHAP shows what the model relied on, not causes.

---

## P04: Electric Industry Operations and Markets

Predicted risk: 0.595

**Priority 1: Course** ($c_a$ = 0.240; 1 negative sentence)

- Evidence:
  - Much of the week 2 content felt like opinion and applied to one country only.
- Actions:
  - map each module to the stated learning outcomes and fill gaps
  - update outdated examples and datasets

Notes: the model also relied on Workload ($c_a$ = 0.349), Assessment ($c_a$ = 0.136), Instructor ($c_a$ = 0.116) and Technology ($c_a$ = 0.008), but no negative early sentence was found for them. Check these before acting.

Reminder: SHAP shows what the model relied on, not causes.

---

## P05: Blockchain Basics

Predicted risk: 0.690

**Priority 1: Assessment** ($c_a$ = 0.283; 6 negative sentences)

- Evidence:
  - The software needed for the final assignment would not run.
  - The project instructions were unclear.
  - A learner hit a technical problem in the final project that they could not solve.
- Actions:
  - rewrite instructions and add a rubric with an example answer
  - check every quiz item against lecture content and remove or fix mismatches

**Priority 2: Technology** ($c_a$ = 0.144; 8 negative sentences)

- Evidence:
  - Help in the discussion forums was weak.
  - Subtitles and transcripts were inaccurate, sometimes saying the opposite of the lecture, and some lectures assumed topics that had not been covered yet.
  - A learner lowered their rating because of the poor transcripts.
- Actions:
  - fix the reported faults and test every link and notebook
  - add a setup guide with version numbers
  - report platform-level faults to the platform provider

Notes: none.

Reminder: SHAP shows what the model relied on, not causes.

---

## P06: System Administration and IT Infrastructure Services

Predicted risk: 0.431

**Priority 1: Assessment** ($c_a$ = 0.791; 6 negative sentences)

- Evidence:
  - Learners wanted more hands-on lessons, quizzes and tests.
  - The value of the course only became clear at the final assignment.
  - It lacked the practice exercises on virtual machines that an earlier course in the series had.
- Actions:
  - check every quiz item against lecture content and remove or fix mismatches
  - rewrite instructions and add a rubric with an example answer

**Priority 2: Course** ($c_a$ = 0.170; 10 negative sentences)

- Evidence:
  - The content was careless and inconsistent, with many technical errors.
  - There were too many side topics.
  - Too much extra reading was suggested in most sessions.
- Actions:
  - map each module to the stated learning outcomes and fill gaps
  - update outdated examples and datasets
  - add a short course map at the start of each week

**Priority 3: Instructor** ($c_a$ = 0.126; 4 negative sentences)

- Evidence:
  - The teacher was found dull.
  - The instructor was hard to understand and follow.
  - Too much extra reading was suggested in most sessions.
- Actions:
  - re-record the lowest-rated explanations with worked examples
  - add short instructor check-in videos or forum replies each week

Notes: none.

Reminder: SHAP shows what the model relied on, not causes.

---

## P07: Introduction to Corporate Finance

Predicted risk: 0.712

**Priority 1: Workload** ($c_a$ = 0.269; 9 negative sentences)

- Evidence:
  - A learner found it hard to see how the new topic connected to what they already knew.
  - The videos felt unpolished, like first takes.
  - There were too few exercises, and they were too easy.
- Actions:
  - add a prerequisite check at the start
  - correct the stated weekly hours using learner reports

**Priority 2: Assessment** ($c_a$ = 0.204; 4 negative sentences)

- Evidence:
  - There was less content than in an earlier version, and no answers were given after assignments, so learners could not see where they went wrong.
  - There were too few exercises, and they were too easy.
  - A learner asked for more ungraded practice.
- Actions:
  - rewrite instructions and add a rubric with an example answer
  - check every quiz item against lecture content and remove or fix mismatches

**Priority 3: Technology** ($c_a$ = 0.079; 3 negative sentences)

- Evidence:
  - The videos felt unpolished, like first takes.
  - The lectures lacked depth; depth was left to optional books.
  - Some videos were too long, over 15 minutes.
- Actions:
  - fix the reported faults and test every link and notebook
  - add a setup guide with version numbers

Notes: none.

Reminder: SHAP shows what the model relied on, not causes.

---

## P08: Python for Data Science and AI

Predicted risk: 0.979

**Priority 1: Assessment** ($c_a$ = 0.490; 95 negative sentences)

- Evidence:
  - The final exam seemed unrelated to the course.
  - The final project did not make sense to a learner.
  - A learner felt unprepared for the final assignment.
- Actions:
  - check every quiz item against lecture content and remove or fix mismatches
  - rewrite instructions and add a rubric with an example answer
  - add a regrade route and calibrate peer review with sample marked work

**Priority 2: Instructor** ($c_a$ = 0.367; 29 negative sentences)

- Evidence:
  - The course did not teach even the basics.
  - The last assignment was poorly explained.
  - The final assignment had little link to what was taught.
- Actions:
  - re-record the lowest-rated explanations with worked examples
  - add a FAQ built from early learner questions

**Priority 3: Course** ($c_a$ = 0.335; 60 negative sentences)

- Evidence:
  - The final assignment had little link to the taught material.
  - The end-of-course task had little to do with the earlier weeks.
  - The final project asked about things the materials did not cover.
- Actions:
  - map each module to the stated learning outcomes and fill gaps
  - add a short course map at the start of each week

Notes: none.

Reminder: SHAP shows what the model relied on, not causes.

---

## P09: Global Diplomacy – Diplomacy in the Modern World

Predicted risk: 0.706

**Priority 1: Instructor** ($c_a$ = 0.553; 2 negative sentences)

- Evidence:
  - The course felt poorly coordinated and organised.
  - There were too many different speakers.
- Actions:
  - add short instructor check-in videos or forum replies each week
  - add a FAQ built from early learner questions

**Priority 2: Course** ($c_a$ = 0.075; 3 negative sentences)

- Evidence:
  - The course was mostly discussion, with little basic structure.
  - The ideas stayed very general, with nothing concrete.
  - There was little content beyond short clips and some readings.
- Actions:
  - map each module to the stated learning outcomes and fill gaps
  - add a short course map at the start of each week

**Priority 3: Assessment** ($c_a$ = 0.040; 2 negative sentences)

- Evidence:
  - Only a narrow set of points and questions was explored.
  - The assignments were too general and needed little preparation.
- Actions:
  - rewrite instructions and add a rubric with an example answer
  - check every quiz item against lecture content and remove or fix mismatches

Notes: none.

Reminder: SHAP shows what the model relied on, not causes.

---

## P10: Beyond the Sustainable Development Goals (SDGs): Addressing Sustainability and Development

Predicted risk: 0.954

**Priority 1: Instructor** ($c_a$ = 0.429; 1 negative sentence)

- Evidence:
  - The audio was poor and noisy, and the delivery was weak.
- Actions:
  - re-record the lowest-rated explanations with worked examples
  - add short instructor check-in videos or forum replies each week

Notes: none.

Reminder: SHAP shows what the model relied on, not causes.

---

## P11: Introduction to HTML5

Predicted risk: 0.992

**Priority 1: Course** ($c_a$ = 0.454; 21 negative sentences)

- Evidence:
  - The course lacked detail on the very topic in its title.
  - It did not prepare learners for real coding work.
  - It could not be completed in less than 10 hours a week.
- Actions:
  - map each module to the stated learning outcomes and fill gaps
  - update outdated examples and datasets

**Priority 2: Workload** ($c_a$ = 0.449; 22 negative sentences)

- Evidence:
  - A learner regretted paying for the course.
  - It needed more than 10 hours a week.
  - The automatic grader wasted learners' time.
- Actions:
  - correct the stated weekly hours using learner reports
  - split the heaviest week or move optional material to an appendix

**Priority 3: Instructor** ($c_a$ = 0.249; 5 negative sentences)

- Evidence:
  - The instructor starts from no assumed knowledge of web development or of putting files on a web host.
  - A learner doubted that the teaching approach suited the course.
  - Questions are answered by teaching assistants rather than the instructor in the videos.
- Actions:
  - add short instructor check-in videos or forum replies each week
  - add a FAQ built from early learner questions

Notes: none.

Reminder: SHAP shows what the model relied on, not causes.

---

## P12: Philosophy and the Sciences: Introduction to the Philosophy of Cognitive Sciences

Predicted risk: 0.933

**Priority 1: Workload** ($c_a$ = 0.221; 3 negative sentences)

- Evidence:
  - The course is brief and its quizzes pose little challenge.
  - It only gives a short first look at the field.
  - It is a series of short talks, each introducing one part of the field.
- Actions:
  - correct the stated weekly hours using learner reports
  - add a prerequisite check at the start

**Priority 2: Assessment** ($c_a$ = 0.209; 3 negative sentences)

- Evidence:
  - The quizzes are too easy.
  - The quizzes are weakly linked to the course content.
  - As a result, the quizzes are not useful for checking one's own understanding.
- Actions:
  - check every quiz item against lecture content and remove or fix mismatches
  - rewrite instructions and add a rubric with an example answer

Notes: the model also relied on Instructor ($c_a$ = 0.120), but no negative early sentence was found for it. Check this before acting.

Reminder: SHAP shows what the model relied on, not causes.

---

## P13: Natural Language Processing with Classification and Vector Spaces

Predicted risk: 0.985

**Priority 1: Workload** ($c_a$ = 0.627; 9 negative sentences)

- Evidence:
  - A learner found the course dull and the material shallow.
  - The course felt rushed and moved between depth and breadth without a clear plan.
  - Parts were repetitive, with assignment parts reused from an earlier specialisation, and the videos seemed oddly put together from two instructors' recordings.
- Actions:
  - split the heaviest week or move optional material to an appendix
  - correct the stated weekly hours using learner reports
  - add a prerequisite check at the start

**Priority 2: Technology** ($c_a$ = 0.265; 8 negative sentences)

- Evidence:
  - Error messages were often unhelpful.
  - A learner lacked the background to follow the lectures.
  - The lectures sounded read from a script and felt dry.
- Actions:
  - fix the reported faults and test every link and notebook
  - add a setup guide with version numbers

**Priority 3: Assessment** ($c_a$ = 0.227; 7 negative sentences)

- Evidence:
  - Part of the code could not be checked, and the outside chat tool used for support was disorganised and required extra tools and payments.
  - A learner had mixed feelings about the course.
  - Assignment parts were reused from an earlier specialisation.
- Actions:
  - check every quiz item against lecture content and remove or fix mismatches
  - rewrite instructions and add a rubric with an example answer

Notes: none.

Reminder: SHAP shows what the model relied on, not causes.

---

## P14: Getting Started with Azure

Predicted risk: 0.579

No priority: no aspect that pushed the prediction up has a negative early sentence.

Notes: the model relied on Workload ($c_a$ = 0.328), Course ($c_a$ = 0.319) and Instructor ($c_a$ = 0.092), but no negative early sentence was found for them. Check these before acting.

Reminder: SHAP shows what the model relied on, not causes.

---

## P15: Introduction to Philosophy

Predicted risk: 0.699

**Priority 1: Workload** ($c_a$ = 0.448; 24 negative sentences)

- Evidence:
  - The lecturers' pronunciation was very hard to follow.
  - The content was shallow.
  - The lecturers' spoken English was not suited to video lectures.
- Actions:
  - correct the stated weekly hours using learner reports
  - split the heaviest week or move optional material to an appendix

**Priority 2: Technology** ($c_a$ = 0.219; 14 negative sentences)

- Evidence:
  - A learner could not find a way through to the following section.
  - After a wrong answer, learners were simply pointed to the syllabus, which did not explain the mistake.
  - Most lecturers kept to introductory language and did not cover advanced theories.
- Actions:
  - fix the reported faults and test every link and notebook
  - report platform-level faults to the platform provider

**Priority 3: Course** ($c_a$ = 0.146; 19 negative sentences)

- Evidence:
  - The course does not suit in-depth study of particular thinkers.
  - The content was shallow.
  - After a wrong answer, learners were simply pointed to the syllabus.
- Actions:
  - map each module to the stated learning outcomes and fill gaps
  - add a short course map at the start of each week

Notes: none.

Reminder: SHAP shows what the model relied on, not causes.

---

## P16: Human Rights for Open Societies

Predicted risk: 0.965

**Priority 1: Workload** ($c_a$ = 0.544; 1 negative sentence)

- Evidence:
  - A presenter spoke so slowly that it was hard to concentrate, and fill-in questions accepted any random input as a pass.
- Actions:
  - split the heaviest week or move optional material to an appendix
  - correct the stated weekly hours using learner reports

**Priority 2: Assessment** ($c_a$ = 0.414; 1 negative sentence)

- Evidence:
  - Fill-in questions accepted any random characters as a correct answer; a presenter also spoke very slowly.
- Actions:
  - check every quiz item against lecture content and remove or fix mismatches
  - rewrite instructions and add a rubric with an example answer

Notes: the model also relied on Course ($c_a$ = 0.032), but no negative early sentence was found for it. Check this before acting.

Reminder: SHAP shows what the model relied on, not causes.

---

## P17: Six Sigma Principles

Predicted risk: 0.735

**Priority 1: Assessment** ($c_a$ = 0.100; 10 negative sentences)

- Evidence:
  - The required book was expensive and was no use for quiz 1, and that quiz contained incorrect answers.
  - The videos and readings did not give enough to pass the quiz.
  - The delivery was dull and the quiz questions did not help learning.
- Actions:
  - check every quiz item against lecture content and remove or fix mismatches
  - add a regrade route and calibrate peer review with sample marked work
  - rewrite instructions and add a rubric with an example answer

**Priority 2: Technology** ($c_a$ = 0.078; 11 negative sentences)

- Evidence:
  - The lessons lacked real explanation and relied on stories with little content.
  - The videos did not give enough to pass the quiz.
  - Many questions were of little value.
- Actions:
  - fix the reported faults and test every link and notebook
  - add a setup guide with version numbers

Notes: none.

Reminder: SHAP shows what the model relied on, not causes.

---

## P18: Operating Systems and You: Becoming a Power User

Predicted risk: 0.988

**Priority 1: Course** ($c_a$ = 0.712; 23 negative sentences)

- Evidence:
  - Much of the information did not make sense to a learner at that stage.
  - A learner was lost when the week 6 tests arrived.
  - Labs were broken, links were wrong, and completed work was not credited.
- Actions:
  - map each module to the stated learning outcomes and fill gaps
  - add a short course map at the start of each week

**Priority 2: Technology** ($c_a$ = 0.503; 21 negative sentences)

- Evidence:
  - A paying learner found a recurring error unacceptable.
  - The hosted lab environment could not be reached after the virtual machines were set up.
  - Another error was seen as unacceptable for a paid service.
- Actions:
  - fix the reported faults and test every link and notebook
  - add a setup guide with version numbers
  - report platform-level faults to the platform provider

**Priority 3: Assessment** ($c_a$ = 0.407; 26 negative sentences)

- Evidence:
  - Grades would not update.
  - A learner could not recommend the course because it depends on an outside lab tool every week.
  - A learner was lost when the week 6 tests arrived.
- Actions:
  - add a regrade route and calibrate peer review with sample marked work
  - check every quiz item against lecture content and remove or fix mismatches

Notes: none.

Reminder: SHAP shows what the model relied on, not causes.

---

## P19: Drug Commercialization

Predicted risk: 0.449

**Priority 1: Course** ($c_a$ = 0.061; 1 negative sentence)

- Evidence:
  - The final section on start-up success was not useful.
- Actions:
  - map each module to the stated learning outcomes and fill gaps
  - update outdated examples and datasets

Notes: the model also relied on Instructor ($c_a$ = 0.553), but no negative early sentence was found for it. Check this before acting.

Reminder: SHAP shows what the model relied on, not causes.

---

## P20: Object-Oriented Data Structures in C++

Predicted risk: 0.474

**Priority 1: Workload** ($c_a$ = 0.691; 4 negative sentences)

- Evidence:
  - The course was not very challenging.
  - A learner struggled from the start with the online coding environment, which asked for payment details and then locked the account; they would have preferred a common desktop editor.
  - A learner had not written C++ since university.
- Actions:
  - add a prerequisite check at the start
  - correct the stated weekly hours using learner reports

**Priority 2: Assessment** ($c_a$ = 0.442; 1 negative sentence)

- Evidence:
  - A learner never felt sure how to approach any assignment.
- Actions:
  - rewrite instructions and add a rubric with an example answer
  - check every quiz item against lecture content and remove or fix mismatches

Notes: none.

Reminder: SHAP shows what the model relied on, not causes.
