import flet as ft

# پالت رنگی قالب iPortfolio سایت kanganit.ir
COLOR_BG = "#040b14"
COLOR_SIDEBAR = "#0f172a"
COLOR_PRIMARY = "#149ddd"
COLOR_TEXT = "#f8fafc"
COLOR_MUTED = "#94a3b8"
COLOR_CHIP_BG = "#1e293b"
COLOR_BORDER = "#1e293b"


def main(page: ft.Page):
    page.title = "عباس جمالی‌نژاد | Kangan IT"
    page.theme_mode = ft.ThemeMode.DARK
    page.bgcolor = COLOR_BG
    page.padding = 16
    page.scroll = ft.ScrollMode.AUTO
    page.rtl = True

    # لود فونت فارسی شبنم
    page.fonts = {
        "Shabnam": "fonts/Shabnam-FD.ttf",
    }
    page.theme = ft.Theme(font_family="Shabnam")

    # تابع کمکی برای ساخت عنوان بخش‌ها
    def make_section_title(title: str, subtitle: str = ""):
        items = [
            ft.Text(title, size=22, weight=ft.FontWeight.BOLD, color=COLOR_PRIMARY),
            ft.Container(width=40, height=3, bgcolor=COLOR_PRIMARY, border_radius=2),
        ]
        if subtitle:
            items.append(ft.Text(subtitle, size=13, color=COLOR_MUTED))
        return ft.Column(items, spacing=6)

    # ۱. بخش پروفایل و اطلاعات هدر
    profile_section = ft.Container(
        content=ft.Column(
            controls=[
                ft.CircleAvatar(
                    foreground_image_src="images/profile-img.jpg",
                    radius=55,
                    content=ft.Icon(ft.Icons.PERSON, size=55, color=COLOR_MUTED),
                ),
                ft.Text("عباس جمالی‌نژاد", size=22, weight=ft.FontWeight.BOLD, color=COLOR_TEXT),
                ft.Text("توسعه‌دهنده پایتون و جنگو", size=14, color=COLOR_PRIMARY),
                ft.Text(
                    "طراح و توسعه‌دهنده سامانه‌های تحت وب و سازمانی",
                    size=12,
                    color=COLOR_MUTED,
                    text_align=ft.TextAlign.CENTER,
                ),
                ft.Row(
                    controls=[
                        ft.IconButton(
                            icon=ft.Icons.SEND,
                            icon_color=COLOR_PRIMARY,
                            tooltip="تلگرام",
                            url="https://t.me/",
                        ),
                        ft.IconButton(
                            icon=ft.Icons.CODE,
                            icon_color=COLOR_PRIMARY,
                            tooltip="گیت‌هاب",
                            url="https://github.com/",
                        ),
                        ft.IconButton(
                            icon=ft.Icons.EMAIL_OUTLINED,
                            icon_color=COLOR_PRIMARY,
                            tooltip="ایمیل",
                            url="mailto:abbasjamali1369@gmail.com",
                        ),
                        ft.IconButton(
                            icon=ft.Icons.LANGUAGE,
                            icon_color=COLOR_PRIMARY,
                            tooltip="وب‌سایت",
                            url="https://kanganit.ir",
                        ),
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                    spacing=5,
                ),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=10,
        ),
        bgcolor=COLOR_SIDEBAR,
        padding=20,
        border_radius=16,
        border=ft.Border.all(1, COLOR_BORDER),
    )

    # ۲. بخش درباره من
    about_section = ft.Container(
        content=ft.Column(
            controls=[
                make_section_title("درباره من"),
                ft.Text(
                    "سلام! من عباس جمالی‌نژاد هستم؛ برنامه‌نویس و توسعه‌دهنده وب با تمرکز ویژه بر روی پایتون و جنگو (Django). "
                    "دارای سابقه در طراحی سامانه‌های مدیریت منابع انسانی (myHRM)، پلتفرم‌های آموزش آنلاین (دریاآموز) و آزمون‌گیر، "
                    "و پیاده‌سازی رابط‌های کاربری تعاملی و مدرن Glassmorphism با معماری تمیز و مقیاس‌پذیر.",
                    size=13,
                    color=COLOR_TEXT,
                    text_align=ft.TextAlign.RIGHT,
                ),
            ],
            spacing=12,
        ),
        bgcolor=COLOR_SIDEBAR,
        padding=20,
        border_radius=16,
        border=ft.Border.all(1, COLOR_BORDER),
    )

    # ۳. بخش رزومه و سوابق با چیدمان دقیق و تراز متن
    def make_resume_item(title: str, subtitle: str, date_badge: str, description_items: list[str]):
        bullets = [
            ft.Row(
                controls=[
                    ft.Icon(ft.Icons.ARROW_LEFT, size=16, color=COLOR_PRIMARY),
                    ft.Text(
                        item,
                        size=13,
                        color=COLOR_TEXT,
                        text_align=ft.TextAlign.RIGHT,
                        expand=True,
                    ),
                ],
                alignment=ft.MainAxisAlignment.START,
                vertical_alignment=ft.CrossAxisAlignment.START,
                spacing=8,
            )
            for item in description_items
        ]

        return ft.Container(
            content=ft.Column(
                controls=[
                    ft.Row(
                        controls=[
                            ft.Text(title, size=15, weight=ft.FontWeight.BOLD, color=COLOR_TEXT),
                            ft.Container(
                                content=ft.Text(date_badge, size=11, color=COLOR_PRIMARY, weight=ft.FontWeight.BOLD),
                                bgcolor="#0b1329",
                                padding=ft.Padding(left=10, right=10, top=3, bottom=3),
                                border_radius=6,
                                border=ft.Border.all(1, "#1e293b"),
                            ),
                        ],
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    ),
                    ft.Text(subtitle, size=13, color=COLOR_PRIMARY, italic=True),
                    ft.Column(controls=bullets, spacing=8),
                ],
                spacing=10,
            ),
            bgcolor=COLOR_CHIP_BG,
            padding=16,
            border_radius=12,
            border=ft.Border.all(1, "#334155"),
        )

    resume_section = ft.Container(
        content=ft.Column(
            controls=[
                make_section_title(
                    "رزومه و تجربیات کاری",
                    "مروری بر مسیر حرفه‌ای، سوابق تحصیلی و تجربیات عملی"
                ),
                # الف) تحصیلات
                ft.Text("تحصیلات و سوابق علمی", size=15, weight=ft.FontWeight.BOLD, color=COLOR_PRIMARY),
                make_resume_item(
                    title="کارشناسی مهندسی فناوری اطلاعات (IT)",
                    subtitle="دانشگاه جامع علمی کاربردی",
                    date_badge="سوابق تحصیلی",
                    description_items=[
                        "تسلط بر مهندسی نرم‌افزار، معماری وب و سامانه‌های تحت شبکه.",
                        "تجربه فعالیت موثر در محیط‌های دانشگاهی و واحدهای آموزشی.",
                    ],
                ),
                # ب) تجربیات کاری و پروژه‌ها
                ft.Text("سوابق شغلی و پروژه‌های کلیدی", size=15, weight=ft.FontWeight.BOLD, color=COLOR_PRIMARY),
                make_resume_item(
                    title="توسعه‌دهنده نرم‌افزار و وب (Django)",
                    subtitle="پروژه‌های اختصاصی و فریلنسری",
                    date_badge="پروژه‌ها",
                    description_items=[
                        "طراحی و پیاده‌سازی سامانه مدیریت منابع انسانی (myHRM) مبتنی بر Django 6+، سیستم جامع احراز هویت و کنترل دسترسی (RBAC).",
                        "توسعه پلتفرم آموزش آنلاین و سامانه آزمون‌گیر چندمرحله‌ای (Daryamooz).",
                        "طراحی رابط‌های کاربری مدرن با Tailwind CSS و سبک Glassmorphism.",
                    ],
                ),
                make_resume_item(
                    title="کارشناس شبکه و پشتیبانی زیرساخت IT",
                    subtitle="منطقه و بندر کنگان",
                    date_badge="شبکه و پشتیبانی",
                    description_items=[
                        "مدیریت، پشتیبانی و نگهداری زیرساخت IT برای بیش از ۱۰۰ کاربر فعال.",
                        "عیب‌یابی، سرویس تخصصی پرینتر و شارژ کارتریج و تونر ماشین‌های اداری.",
                        "راه‌اندازی، کانفیگ شبکه و نصب سیستم‌های نظارتی و دوربین‌های مداربسته (CCTV).",
                    ],
                ),
                make_resume_item(
                    title="کارشناس سخت‌افزار و سیستم‌ها",
                    subtitle="منطقه و بندر کنگان",
                    date_badge="سخت‌افزار",
                    description_items=[
                        "عیب‌یابی و تعمیرات تخصصی قطعات کامپیوتر و سرورها.",
                        "ارتقای سخت‌افزاری سیستم‌ها و پشتیبانی تجهیزات جانبی جهت افزایش پایداری و راندمان.",
                    ],
                ),
            ],
            spacing=16,
        ),
        bgcolor=COLOR_SIDEBAR,
        padding=20,
        border_radius=16,
        border=ft.Border.all(1, COLOR_BORDER),
    )

    # ۴. بخش مهارت‌ها
    skills = [
        "Python", "Django", "MySQL", "Tailwind CSS",
        "HTML5 / CSS3", "JavaScript", "Flet", "Git / GitHub",
        "REST API", "Linux Server", "Glassmorphism"
    ]

    skill_chips = [
        ft.Container(
            content=ft.Text(skill, size=12, color=COLOR_TEXT, weight=ft.FontWeight.W_500),
            bgcolor=COLOR_CHIP_BG,
            padding=ft.Padding(left=12, right=12, top=6, bottom=6),
            border_radius=18,
            border=ft.Border.all(1, "#334155"),
        )
        for skill in skills
    ]

    skills_section = ft.Container(
        content=ft.Column(
            controls=[
                make_section_title("مهارت‌های تخصصی"),
                ft.Row(controls=skill_chips, wrap=True, spacing=8, run_spacing=8),
            ],
            spacing=12,
        ),
        bgcolor=COLOR_SIDEBAR,
        padding=20,
        border_radius=16,
        border=ft.Border.all(1, COLOR_BORDER),
    )

    # ۵. دیالوگ برای بزرگنمایی مدرک
    def open_image_preview(img_src: str, title: str):
        def close_dialog(e):
            dialog.open = False
            page.update()

        dialog = ft.AlertDialog(
            modal=True,
            bgcolor=COLOR_SIDEBAR,
            title=ft.Text(title, size=16, weight=ft.FontWeight.BOLD, color=COLOR_PRIMARY),
            content=ft.Container(
                content=ft.Image(src=img_src, fit=ft.BoxFit.CONTAIN),
                width=340,
                height=450,
                alignment=ft.Alignment(0, 0),
            ),
            actions=[
                ft.TextButton("بستن", on_click=close_dialog),
            ],
            actions_alignment=ft.MainAxisAlignment.END,
        )
        page.overlay.append(dialog)
        dialog.open = True
        page.update()

    # اطلاعات ۹ مدرک موجود
    certificates_data = [
        {"id": 1, "title": "گواهینامه بین‌المللی ICDL", "tag": "ICDL Certificate", "file": "portfolio-1.jpg"},
        {"id": 2, "title": "مدرک فناوری اطلاعات و شبکه", "tag": "IT & Network", "file": "portfolio-2.jpg"},
        {"id": 3, "title": "گواهینامه برنامه‌نویسی Python", "tag": "Python Specialist", "file": "portfolio-3.jpg"},
        {"id": 4, "title": "گواهینامه تخصصی Django", "tag": "Django Framework", "file": "portfolio-4.jpg"},
        {"id": 5, "title": "گواهینامه توسعه وب و فرانت‌اند", "tag": "Web Development", "file": "portfolio-5.jpg"},
        {"id": 6, "title": "مدرک پایگاه‌داده و MySQL", "tag": "Database Management", "file": "portfolio-6.jpg"},
        {"id": 7, "title": "گواهینامه مهارت‌های کامپیوتری", "tag": "Computer Skills", "file": "portfolio-7.jpg"},
        {"id": 8, "title": "گواهینامه دوره‌های تکمیلی IT", "tag": "Advanced IT", "file": "portfolio-8.jpg"},
        {"id": 9, "title": "تقدیرنامه و گواهی فعالیت", "tag": "Achievement", "file": "portfolio-9.jpg"},
    ]

    def make_certificate_card(data: dict):
        img_path = f"images/portfolio/{data['file']}"
        title_text = data["title"]

        return ft.Container(
            width=250,
            on_click=lambda e: open_image_preview(img_path, title_text),
            ink=True,
            content=ft.Column(
                controls=[
                    ft.Container(
                        content=ft.Image(
                            src=img_path,
                            height=190,
                            fit=ft.BoxFit.CONTAIN,
                            error_content=ft.Container(
                                height=190,
                                bgcolor="#0b1329",
                                content=ft.Icon(ft.Icons.IMAGE_NOT_SUPPORTED, color=COLOR_MUTED, size=40),
                                alignment=ft.Alignment(0, 0),
                            ),
                        ),
                        bgcolor="#0b1329",
                        padding=8,
                        border_radius=ft.BorderRadius(top_left=12, top_right=12, bottom_left=0, bottom_right=0),
                        alignment=ft.Alignment(0, 0),
                    ),
                    ft.Container(
                        padding=12,
                        content=ft.Column(
                            controls=[
                                ft.Row(
                                    controls=[
                                        ft.Text(data["tag"], size=11, color=COLOR_PRIMARY, weight=ft.FontWeight.BOLD),
                                        ft.Icon(ft.Icons.ZOOM_IN, size=16, color=COLOR_MUTED),
                                    ],
                                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                ),
                                ft.Text(
                                    title_text,
                                    size=13,
                                    weight=ft.FontWeight.BOLD,
                                    color=COLOR_TEXT,
                                    max_lines=1,
                                    overflow=ft.TextOverflow.ELLIPSIS,
                                ),
                            ],
                            spacing=4,
                        ),
                    ),
                ],
                spacing=0,
            ),
            bgcolor=COLOR_CHIP_BG,
            border_radius=12,
            border=ft.Border.all(1, "#334155"),
            clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
            tooltip="برای بزرگنمایی کلیک کنید",
        )

    cert_cards = [make_certificate_card(item) for item in certificates_data]

    certificates_slider = ft.Row(
        controls=cert_cards,
        scroll=ft.ScrollMode.AUTO,
        spacing=14,
    )

    certificates_section = ft.Container(
        content=ft.Column(
            controls=[
                ft.Row(
                    controls=[
                        make_section_title("مدارک و گواهینامه‌ها (۹ مدرک)", "ورق بزنید و برای مشاهده بزرگ‌تر لمس کنید"),
                        ft.Icon(ft.Icons.SWIPE_LEFT, color=COLOR_MUTED, size=20),
                    ],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    vertical_alignment=ft.CrossAxisAlignment.START,
                ),
                certificates_slider,
            ],
            spacing=14,
        ),
        bgcolor=COLOR_SIDEBAR,
        padding=20,
        border_radius=16,
        border=ft.Border.all(1, COLOR_BORDER),
    )

    # ۶. چیدمان نهایی صفحه
    layout = ft.Column(
        controls=[
            profile_section,
            about_section,
            resume_section,
            skills_section,
            certificates_section,
        ],
        spacing=16,
        expand=True,
    )

    page.add(layout)


if __name__ == "__main__":
    ft.run(
        main,
        assets_dir="assets",
        host="0.0.0.0",
        port=8550,
        view=ft.AppView.WEB_BROWSER
    )
