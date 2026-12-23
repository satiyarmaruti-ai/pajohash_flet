import flet as ft

def main_web(e):
    import resmshekl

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