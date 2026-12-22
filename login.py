# hi

import flet as ft
import os
import importlib
import traceback

# اطلاعات ورود
USERNAME = os.getenv("APP_USERNAME", "s")
PASSWORD = os.getenv("APP_PASSWORD", "1")


def main(page: ft.Page):

    # تنظیمات اصلی برنامه
    page.title = "سیستم ورود"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.bgcolor = "#F3F6FC"
    page.padding = 0
    page.spacing = 0

    page.window.width = 1100
    page.window.height = 760
    page.window.min_width = 360
    page.window.min_height = 600

    # رنگ‌ها
    BLUE = "#2563EB"
    NAVY = "#172554"
    WHITE = "#FFFFFF"
    RED = "#DC2626"
    GREEN = "#15803D"
    GRAY = "#64748B"

    # نام کاربری
    username = ft.TextField(
        label="نام کاربری",
        hint_text="نام کاربری خود را وارد کنید",
        prefix_icon=ft.Icons.PERSON_OUTLINE,
        text_align=ft.TextAlign.RIGHT,
        border_radius=12,
        border_color="#E2E8F0",
        focused_border_color=BLUE,
        height=58,
        autofocus=True,
        on_submit=lambda e: login()
    )

    # رمز عبور
    password = ft.TextField(
        label="گذرواژه",
        hint_text="گذرواژه خود را وارد کنید",
        prefix_icon=ft.Icons.LOCK_OUTLINE,
        password=True,
        can_reveal_password=True,
        text_align=ft.TextAlign.RIGHT,
        border_radius=12,
        border_color="#E2E8F0",
        focused_border_color=BLUE,
        height=58,
        on_submit=lambda e: login()
    )

    # پیام وضعیت
    message = ft.Text(
        "",
        size=13,
        text_align=ft.TextAlign.CENTER
    )

    message_box = ft.Container(
        visible=False,
        padding=12,
        border_radius=10,
        content=message
    )

    # دکمه ورود
    login_button = ft.Button(
        content="ورود به سامانه",
        icon=ft.Icons.LOGIN,
        width=400,
        height=54,
        style=ft.ButtonStyle(
            bgcolor=BLUE,
            color=WHITE,
            shape=ft.RoundedRectangleBorder(radius=12)
        ),
        on_click=lambda e: login()
    )

    # نمایش پیام
    def show_message(text, error=True):

        message.value = text
        message.color = RED if error else GREEN

        message_box.bgcolor = (
            "#FEF2F2" if error else "#F0FDF4"
        )

        message_box.visible = True

        page.update()

    # اجرای فایل اصلی
    def open_main():

        try:
            importlib.import_module("main")

            show_message(
                "ورود موفقیت‌آمیز بود!",
                False
            )

        except ModuleNotFoundError as error:

            if error.name == "main":
                show_message(
                    "فایل main.py پیدا نشد."
                )
            else:
                show_message(
                    f"وابستگی برنامه پیدا نشد: {error.name}"
                )

        except Exception as error:

            show_message(
                f"خطا در اجرای برنامه: {error}"
            )

            traceback.print_exc()

    # عملیات ورود
    def login():

        user = (username.value or "").strip()
        pwd = password.value or ""

        if not user:

            username.error_text = "نام کاربری را وارد کنید"
            username.update()

            show_message(
                "لطفاً نام کاربری را وارد کنید."
            )
            return

        username.error_text = None

        if not pwd:

            password.error_text = "گذرواژه را وارد کنید"
            password.update()

            show_message(
                "لطفاً گذرواژه را وارد کنید."
            )
            return

        password.error_text = None

        username.update()
        password.update()

        login_button.disabled = True
        login_button.content = "در حال بررسی..."

        page.update()

        try:

            if user == USERNAME and pwd == PASSWORD:

                show_message(
                    "ورود موفقیت‌آمیز بود. خوش آمدید!",
                    False
                )

                open_main()

            else:

                show_message(
                    "نام کاربری یا گذرواژه اشتباه است."
                )

                password.value = ""
                password.focus()
                password.update()

        finally:

            login_button.disabled = False
            login_button.text = "ورود به سامانه"

            page.update()

    # پاک کردن فرم
    def clear_form(e):

        username.value = ""
        password.value = ""

        username.error_text = None
        password.error_text = None

        message_box.visible = False

        username.focus()

        page.update()

    # پنل سمت چپ
    hero_panel = ft.Container(
        expand=5,
        padding=42,
        bgcolor=NAVY,

        content=ft.Column(
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=22,

            controls=[

                ft.Container(
                    width=104,
                    height=104,
                    border_radius=28,
                    bgcolor="#263B75",
                    alignment=ft.Alignment.CENTER,

                    content=ft.Icon(
                        ft.Icons.ADMIN_PANEL_SETTINGS_OUTLINED,
                        size=58,
                        color="#BFDBFE"
                    )
                ),

                ft.Text(
                    "به فضای کاری خود خوش آمدید",
                    size=27,
                    weight=ft.FontWeight.BOLD,
                    color=WHITE,
                    text_align=ft.TextAlign.CENTER
                ),

                ft.Text(
                    "برای دسترسی به امکانات سامانه،\n"
                    "اطلاعات حساب کاربری خود را وارد کنید.",
                    size=15,
                    color="#CBD5E1",
                    text_align=ft.TextAlign.CENTER
                ),

                ft.Row(
                    alignment=ft.MainAxisAlignment.CENTER,

                    controls=[
                        ft.Icon(
                            ft.Icons.SHIELD_OUTLINED,
                            color="#93C5FD"
                        ),

                        ft.Text(
                            "ورود امن و سریع",
                            color="#DBEAFE"
                        )
                    ]
                )
            ]
        )
    )

    # کارت ورود
    login_card = ft.Container(
        expand=6,
        alignment=ft.Alignment.CENTER,
        padding=ft.Padding.symmetric(
            horizontal=38,
            vertical=30
        ),

        content=ft.Container(
            width=430,
            padding=30,
            bgcolor=WHITE,
            border_radius=22,

            border=ft.Border.all(
                1,
                "#E8EDF5"
            ),

            shadow=ft.BoxShadow(
                blur_radius=28,
                spread_radius=1,
                color="#14213D12",
                offset=ft.Offset(0, 10)
            ),

            content=ft.Column(
                tight=True,
                spacing=17,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,

                controls=[

                    ft.Container(
                        width=62,
                        height=62,
                        border_radius=18,
                        bgcolor="#EFF6FF",
                        alignment=ft.Alignment.CENTER,

                        content=ft.Icon(
                            ft.Icons.LOCK_PERSON_OUTLINED,
                            size=31,
                            color=BLUE
                        )
                    ),

                    ft.Text(
                        "ورود به حساب کاربری",
                        size=24,
                        weight=ft.FontWeight.BOLD,
                        color=NAVY
                    ),

                    ft.Text(
                        "لطفاً نام کاربری و گذرواژه را وارد کنید",
                        size=13,
                        color=GRAY
                    ),

                    ft.Container(height=3),

                    username,

                    password,

                    ft.Container(
                        alignment=ft.Alignment.CENTER_RIGHT,

                        content=ft.TextButton(
                            "پاک کردن فرم",
                            icon=ft.Icons.BACKSPACE_OUTLINED,
                            on_click=clear_form
                        )
                    ),

                    message_box,

                    login_button,

                    ft.Text(
                        "با ورود، استفاده از سامانه را می‌پذیرید.",
                        size=11,
                        color="#94A3B8"
                    )
                ]
            )
        )
    )

    # نمایش نهایی
    page.add(

        ft.SafeArea(
            expand=True,

            content=ft.Row(
                expand=True,
                spacing=0,

                controls=[
                    hero_panel,
                    login_card
                ]
            )
        )
    )


# اجرای برنامه
if __name__ == "__main__":
    ft.run(main)
