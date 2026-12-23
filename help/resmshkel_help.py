import flet as ft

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

def main_web(e):
    open_page(e, "help.resmshekl")

def main(satiyar: ft.Page):
    btnsign = ft.Button()
    satiyar.title ="برنامه رسم شکل"
    satiyar.padding = 20
    satiyar.spacing = 15
    
    btnsign= ft.Button(
            content="برای اجرا برنامه  کلیک کنید",
            on_click=main_web,
            
            width=220
        )
    
    lbl = ft.Text(
            "این برنامه برای ساخت شکل‌های متنوع با رنگ مختلف می‌باشد"
        )

    satiyar.add(
            ft.Column(
                controls=[
                    ft.Row(
                        controls=[btnsign],
                        alignment=ft.MainAxisAlignment.CENTER
                    ),
                    lbl
                ]
            )
        )

if __name__ == "__main__":
    ft.run(main)