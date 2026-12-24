# Build Zeeshan Hassan’s developer portfolio

Use this as a self-contained brief for a designer or coding assistant. A current copy of the site and the résumé may be supplied with it.

## The job to do

Design and implement a complete, runnable Python and Django portfolio for Zeeshan Hassan, a developer in Mardan, Pakistan. Write for engineering managers, startup founders and technical recruiters hiring for computer vision, deep learning, Python backend and Django web development roles. Give a recruiter a clear answer to three questions within one screen. What does Zeeshan build? Where can I inspect his work? How can I reach him?

Make the main story the connection between training an image model and shipping a usable web application. Show the standalone web engineering work with equal care. Use first-person English that sounds like a developer explaining a project to a colleague. Replace claims about being passionate or highly skilled with concrete decisions, implementation details and measured results. Keep the copy concise. Exclude study plans, graduate applications, proposed research, scholarships as a goal, and supervisor outreach.

## Identity and links

- Full name — Zeeshan Hassan
- Public headline — Computer Vision & Django Developer
- Location — Mardan, Pakistan
- Contact — hassanzeeshan280@gmail.com
- GitHub — https://github.com/zeeshan0340/
- LinkedIn — https://www.linkedin.com/in/zeeshan1269/
- Current availability — Open to work

Use Zeeshan’s own portrait from his supplied CV or the portrait asset from this project. If no portrait is provided, use his initials and an original image-processing illustration. Never substitute another person. Keep the postal address, phone, registration numbers, certificate numbers, gender and birthplace off public pages. Link to the job résumé. Avoid distributing the academic statement or raw CV.

## Opening screen and navigation

Use this opening text or an equally specific edit.

> I train deep learning models to classify images and detect objects in video. I also build and deploy web applications with Python, Django and MySQL.

Include an original ZH monogram and navigation for Projects, Skills, Experience, About and Contact. Put “View projects” and “Download résumé” near the introduction. Give GitHub, LinkedIn and email clear text labels. Use real links. A visitor should be able to email Zeeshan directly or copy the address without an account. Do not collect visitor data or send messages automatically.

Make the portrait an optional, functional computer vision demonstration. Use local Canvas processing to convert the photo to luminance, apply the horizontal and vertical Sobel kernels and display the combined gradient magnitude as a coloured edge overlay. Add a labelled range slider supporting touch, mouse and keyboard. Place its handle low enough to keep the face visible. Show the source portrait if scripting fails. Explain that this is an edge operator, separate from the trained project models. The photo must stay on the device.

## Project section

Provide filters for all projects, computer vision and web development. Include the melanoma classifier under both specialities. Give each project an original visual, a short first-person summary, relevant tools and a separate, linkable case study. In the case study, explain the problem, Zeeshan’s contribution, the implementation, what the evidence supports and any important limitation. Treat illustrations as illustrative. Do not invent screenshots, measurements, customers, live inference services or public deployment status.

### Melanoma image classifier | June–December 2024

- Distinguish melanoma from non-melanoma skin lesions in dermoscopic images. The dataset comprised 18,807 images for model development and evaluation.
- Explain preprocessing, transfer learning and the comparison of a baseline CNN, VGG16, VGG19, DenseNet121, MobileNetV2, ResNet50, ResNet101 and InceptionV3.
- DenseNet121 was selected. Its reported validation accuracy was 91.3%. Preserve the validation label. Never imply an independent clinical accuracy figure or diagnostic approval.
- Emphasise how the Django and MySQL application connected image submission to prediction. This project demonstrates both AI and web development.
- Repository — https://github.com/zeeshan0340/Melanoma-Skin-Cancer-detection-system-using-deep-learning

### KPK SafeVision | January–February 2026

- Cover training and evaluating YOLO11 to detect fire and smoke. D-Fire contains 21,527 images. The reported experiment ran for 30 epochs.
- Present precision of 0.749, recall of 0.673 and mAP@50 of 0.749 as separate metrics. Describe checking missed objects and false alarms as possible next steps. Avoid implying performance in a deployed emergency service.
- Highlight image, video and webcam input. If illustrating the task, draw separate bounding boxes for smoke and flames without fabricated confidence scores.
- Repository — https://github.com/zeeshan0340/Fire-and-Smoke-Detection-System-

### School management system | July–September 2025

- Show the whole product lifecycle from admissions and enrolment through fees, attendance, assignments, marks and results. Explain role-based access for administrators, teachers, parents and students.
- Describe a concrete workflow that processes marks, publishes results and generates a detailed marks certificate as a PDF.
- Cover the Python, Django and MySQL backend and HTML, CSS and JavaScript interface. Include deployment on a Hostinger Ubuntu VPS with Apache and mod_wsgi, static files, database connectivity, updates and troubleshooting.
- Use fictitious interface data and no private school records. Do not invent user counts or time saved.
- School URL supplied in the CV — https://suffahikrampur.online/

Preserve those addresses exactly unless an updated address is supplied or a correct replacement is verified. A source link can change. Mark unconfirmed availability in handoff notes to the owner. Keep all case studies readable independently of third-party sites.

## Skills and experience

Group skills around work a hiring team could assign to Zeeshan. Avoid progress bars and proficiency percentages.

- Vision — classification, object detection, image processing and augmentation, OpenCV, Ultralytics YOLO, CVAT and LabelMe.
- Deep learning and data — CNNs, transfer learning, training and evaluation, PyTorch, TensorFlow, Keras, NumPy, pandas, scikit-learn and Matplotlib.
- Web development — Python, Django, MySQL, SQL, HTML, CSS, JavaScript, authentication, role-based access, PDF reports and WordPress coursework.
- Deployment and tools — Ubuntu, Hostinger VPS, Apache, mod_wsgi, GitHub, Visual Studio Code, Jupyter Notebook and Google Colab. Also include C and C++.

Use reverse chronological order. Distinguish practical training, employment and project experience.

1. Arch Technologies, September–October 2026. Eight-week machine learning internship and training programme covering data preprocessing and model training.
2. Government Degree College Lundkhwar, Mardan, September 2025–May 2026. Visiting Lecturer in Computer Science. Taught undergraduate lectures and labs, prepared coursework and assessments and supported programming projects.
3. National College of Science and Technology, Lundkhwar, August 2023–March 2025. Instructor in ICT, Python and web development. Taught practical classes and guided student projects.
4. At the same college, September 2023–March 2025. Concurrent administrative assistant role covering records and documentation. Keep it brief.

Mention the BS in Computer Science from Abdul Wali Khan University Mardan, completed in March 2025, CGPA 3.56/4.00, first in class and gold medalist, HEEF merit scholarship, WordPress training through DigiSkills in 2021, and Pashto, Urdu and English. Keep education below professional work.

## Design and technical requirements

Build a clean, responsive portfolio with white space, dark navy text, cobalt accents, legible headings and clear hierarchy. Use local fonts, vector diagrams and responsive images. On desktop, pair the introduction with the interactive portrait and arrange projects in three columns. On phones, show the name and main actions first, then the portrait, compact filters and a single project column. Use readable body text, semantic landmarks, visible focus states, accessible image descriptions, reduced-motion support and labelled controls. Avoid decorative loaders, auto-typing, generic slogans, invented testimonials and distracting animations.

Use Python 3.10+ and Django 5.2 with real URL routes, server-rendered templates, reusable page components, local CSS and small vanilla JavaScript enhancements. Store profile data in one editable Python module. Provide a home view, three project detail routes, a downloadable one-page PDF résumé and a useful 404 page. Serve allowlisted assets. Keep local startup independent of databases, external APIs, cloud keys, paid products, Node, network access or a preinstalled Django package. Use a loopback-only launcher with an available port. Show the local URL and open it in a browser.

## Delivery and acceptance

Return an editable Django source package, pinned dependencies, a portable Python launcher, Windows and macOS/Linux startup instructions, a standalone offline HTML version and a one-page text-selectable PDF résumé with working links. Include an easy way to regenerate the HTML after editing the Django content. Explain which files can be sent to recruiters. Keep the work local unless the owner explicitly approves deployment.

Check the following before release.

- Every local route renders and unknown project slugs return a proper 404.
- Each filter displays the intended projects. Both AI and web filters should show two projects.
- Slider, email action, copy fallback, navigation, keyboard focus, mobile menu, case study links, PDF download and back navigation work.
- The three reported experiment metrics retain their labels. The melanoma experiment retains its validation qualifier. The school project identifies the actual server and access-control work.
- Test the bundled application in an isolated Python environment, inspect mobile and desktop layouts and confirm the HTML version contains its own resources.
- Never invent an employment title, work history, repository, result, credential or screenshot. Give a short handoff with the simplest way to open the portfolio and any limits on testing.
