
import flet as ft
import importlib


# =====================================================
# تابع عمومی برای باز کردن صفحات دیگر برنامه
# =====================================================

def open_page(e, module_name):
    """
    این تابع وظیفه اجرای صفحات دیگر برنامه را دارد.

    e:
        رویدادی است که هنگام کلیک روی دکمه ایجاد می‌شود.

    module_name:
        نام فایل موردنظر در پوشه help است.
    """

    # دریافت صفحه فعلی برنامه
    page = e.page

    try:

        # وارد کردن فایل موردنظر
        module = importlib.import_module(module_name)

        # پاک کردن محتوای صفحه قبلی
        page.clean()

        # بررسی وجود تابع main در فایل موردنظر
        if not callable(getattr(module, "main", None)):

            raise AttributeError(
                f"فایل {module_name} تابع main(page) ندارد!"
            )

        # اجرای تابع main فایل موردنظر
        # همان صفحه فعلی به فایل جدید ارسال می‌شود
        module.main(page)

        # به‌روزرسانی صفحه
        page.update()

    except Exception as error:

        # در صورت بروز خطا، نمایش پیام خطا
        page.clean()

        page.add(
            ft.Text(
                f"خطا در اجرای صفحه:\n{error}",
                color="red",
                selectable=True
            )
        )

        page.update()

        # نمایش جزئیات خطا در ترمینال VS Code
        print("ERROR:", error)


# =====================================================
# توابع مربوط به دکمه‌ها
# =====================================================

# دکمه حجم و ابعاد شکل
def math3d(e):
    open_page(e, "help.math")


# دکمه رسم شکل
def resl_shekl(e):
    open_page(e, "help.resmshkel_help")


# دکمه تولید عدد تصادفی
def number(e):
    open_page(e, "help.numberrandomhelp")


# دکمه ساخت رمز عبور
def passwordsaz(e):
    open_page(e, "help.passwordhelp")


# دکمه به دست آوردن مضرب
def mazreb1(e):
    open_page(e, "help.mazreb")


# دکمه محاسبه مصالح ساختمان
def builde(e):
    open_page(e, "help.betonhelp")


# =====================================================
# تابع اصلی برنامه
# =====================================================

def main(page: ft.Page):

    # عنوان پنجره برنامه
    page.title = "برنامه پژوهش"

    # فاصله عناصر از اطراف صفحه
    page.padding = 20

    # فاصله بین عناصر
    page.spacing = 15

    # =================================================
    # ساخت دکمه حجم و ابعاد شکل
    # =================================================

    btnmath = ft.Button(
        content="حجم و ابعاد شکل",
        on_click=math3d,
        bgcolor="red",
        color="black",
        width=220
    )

    # =================================================
    # ساخت دکمه رسم شکل
    # =================================================

    btnresm = ft.Button(
        content="رسم شکل",
        on_click=resl_shekl,
        bgcolor="green",
        color="black",
        width=220
    )

    # =================================================
    # ساخت دکمه تولید عدد تصادفی
    # =================================================

    btnnum = ft.Button(
        content="تولید عدد تصادفی",
        on_click=number,
        bgcolor="orange",
        color="black",
        width=220
    )

    # =================================================
    # ساخت دکمه به دست آوردن مضرب
    # =================================================

    btnmazreb = ft.Button(
        content="بدست آوردن مضرب",
        on_click=mazreb1,
        bgcolor="blue",
        color="black",
        width=220
    )

    # =================================================
    # ساخت دکمه مصالح ساختمان
    # =================================================

    btnbuilde = ft.Button(
        content="بدست آوردن مصالح ساختمان",
        on_click=builde,
        bgcolor="pink",
        color="black",
        width=220
    )

    # =================================================
    # چیدمان دکمه‌ها در صفحه اصلی
    # =================================================

    page.add(

        ft.Column(
            controls=[

                # ردیف اول
                ft.Row(
                    controls=[
                        btnmath,
                        btnresm
                    ],

                    alignment=ft.MainAxisAlignment.CENTER,
                    spacing=10,
                    wrap=True
                ),

                # ردیف دوم
                ft.Row(
                    controls=[
                        btnnum,
                        btnmazreb
                    ],

                    alignment=ft.MainAxisAlignment.CENTER,
                    spacing=10,
                    wrap=True
                ),

                # ردیف سوم
                ft.Row(
                    controls=[
                        btnbuilde
                    ],

                    alignment=ft.MainAxisAlignment.CENTER
                )

            ],

            # قرار گرفتن عناصر در مرکز صفحه
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,

            # فاصله بین ردیف‌ها
            spacing=15
        )
    )


# =====================================================
# نقطه شروع اجرای برنامه
# =====================================================

# این شرط باعث می‌شود وقتی فایل main.py مستقیماً
# اجرا می‌شود، برنامه Flet راه‌اندازی شود.
#
# اما وقتی login.py فایل main را Import می‌کند،
# این قسمت اجرا نمی‌شود و login مسئول اجرای برنامه است.

if __name__ == "__main__":
    ft.run(main)
