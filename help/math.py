# " این برنامه برای بدست اوردن محیط و مساحت شکل های دایره , مربع و مستطیل میباشد"
import flet as ft

def circl(e):
    import Circl
def square(e):
    import square
def rectangel(e):
    import shapRectangle    
def main(number: ft.Page):
    btnsign = ft.Button()
    number.title ="برنامه بدست اوردن محیط و مساحت شکل ها مختلف"
    number.padding = 20
    number.spacing = 15
    
    btncircl= ft.Button(
            content="دایره",
            on_click=circl,
            width=220
        )
    
    btnsquare= ft.Button(
                content="مربع",
                on_click=square,
                width=220
            )
    btnrectangel= ft.Button(
                    content="مستطیل",
                    on_click=rectangel,
                    width=220
                )
    lbl = ft.Text(
            " این برنامه برای بدست اوردن محیط و مساحت شکل های دایره , مربع و مستطیل میباشد"
        )

    number.add(
            ft.Column(
                controls=[
                    ft.Row(
                        controls=[btncircl,btnrectangel,btnsquare],
                        alignment=ft.MainAxisAlignment.CENTER
                    ),
                    lbl
                ]
            )
        )

if __name__ == "__main__":
    ft.run(main)
