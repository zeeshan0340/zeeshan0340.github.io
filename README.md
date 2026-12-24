# Zeeshan Hassan

**Computer Vision & Django Developer** · Mardan, Pakistan

I build computer vision models and the web applications that make them usable. This portfolio includes a browser-based Sobel edge detector, a filterable project gallery, my work experience and a downloadable résumé.

[Résumé](source/assets/documents/Zeeshan_Hassan_Resume.pdf) · [LinkedIn](https://www.linkedin.com/in/zeeshan1269/) · [Email](mailto:hassanzeeshan280@gmail.com)

## Selected projects

| Project | My contribution |
| --- | --- |
| Melanoma image classifier | Compared eight CNN architectures using 18,807 dermoscopic images and integrated DenseNet121 into a Django and MySQL app. The selected model achieved 91.3% validation accuracy in the reported experiment. |
| KPK SafeVision | Trained YOLO11 on D-Fire to locate fire and smoke in images, video and webcam input. The 30-epoch run achieved 0.749 precision, 0.673 recall and 0.749 mAP@50. |
| School management system | Built role-based workflows for admissions, attendance, fees, exams and PDF reports. Deployed Django on an Ubuntu VPS with Apache and mod_wsgi. |

This repository contains the portfolio. The case studies link to the individual projects. The interactive portrait runs entirely in the browser and does not use the trained models.

## Explore the portfolio

Download this repository and open `docs/index.html` in your browser for the standalone version. It includes the project illustrations, local fonts and résumé. No server or account is required for this version.

## Run the Django application

Use Python 3.10 or newer. From the repository root, create and activate a virtual environment, then install the dependencies.

**Windows PowerShell**

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r source/requirements.txt
.\.venv\Scripts\python.exe source/run.py
```

**macOS or Linux**

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r source/requirements.txt
.venv/bin/python source/run.py
```

The local app opens in your browser. Press Ctrl+C in the terminal to stop it. This read-only portfolio requires no database, external APIs or credentials.

## Maintain the site

Edit `source/showcase/content.py` for project descriptions, experience and skills. Update the templates in `source/showcase/templates/` and the styles and interactions in `source/assets/`. The résumé is stored in `source/assets/documents/`.

Use the virtual environment’s Python executable in place of `python` below if it is not already activated.

```sh
python source/run.py --check
python source/manage.py test showcase
python source/export_html.py docs/index.html
```

Commit the refreshed `docs/index.html` with any source changes. GitHub Pages can serve the exported site from the `docs` folder. The Python application runs separately.

The project artwork illustrates the workflows. The portrait and résumé belong to Zeeshan Hassan. Font licences are included in `source/assets/fonts/`.
