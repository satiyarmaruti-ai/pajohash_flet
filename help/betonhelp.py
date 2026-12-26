import flet as ft

def main_web(e):
    import beton

def main(number: ft.Page):
    btnsign = ft.Button()
    number.title ="برنامه بدست اوردن مصالح ساختمان"
    number.padding = 20
    number.spacing = 15
    
    btnsign= ft.Button(
            content="برای اجرا برنامه  کلیک کنید",
            on_click=main_web,
            width=220
        )
    
    lbl = ft.Text(
            "این برنامه برای بدست اوردن تقریبی مصالح ساختمان میباشد"
        )

    number.add(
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