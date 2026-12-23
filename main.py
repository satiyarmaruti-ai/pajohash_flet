import flet as ft


def math3d(e):
    import help.math


def resl_shekl(e):
    import help.resmshkel_help


def number(e):
    import help.numberrandomhelp


def passwordsaz(e):
    import help.passwordhelp


def mazreb1(e):
    import help.mazreb


def builde(e):
   import help.betonhelp


def main(page: ft.Page):

    page.title = "برنامه پژوهش"
    page.padding = 20
    page.spacing = 15

    # دکمه حجم و ابعاد شکل
    btnmath = ft.Button(
        content="حجم و ابعاد شکل",
        on_click=math3d,
        bgcolor="RoyalBlue4",
        color="blue",
        width=220
    )

    # دکمه رسم شکل
    btnresm = ft.Button(
        content="رسم شکل",
        on_click=resl_shekl,
        bgcolor="IndianRed3",
        color="red",
        width=220
    )

    # دکمه تولید عدد تصادفی
    btnnum = ft.Button(
        content="تولید عدد تصادفی",
        on_click=number,
        bgcolor="DarkOrange3",
        color="gray",
        width=220
    )

    # دکمه مضرب
    btnmazreb = ft.Button(
        content="بدست آوردن مضرب",
        on_click=mazreb1,
        bgcolor="cornsilk3",
        color="black",
        width=220
    )

    # دکمه مصالح ساختمان
    btnbuilde = ft.Button(
        content="بدست آوردن مصالح ساختمان",
        on_click=builde,
        bgcolor="antique white",
        color="black",
        width=220
    )

    # چیدمان دکمه ها
    page.add(
        ft.Column(
            controls=[
                ft.Row(
                    controls=[btnmath, btnresm],
                    alignment=ft.MainAxisAlignment.CENTER,
                    spacing=10,
                    wrap=True),

                ft.Row(
                    controls=[btnnum, btnmazreb],
                    alignment=ft.MainAxisAlignment.CENTER,
                    spacing=10,
                    wrap=True),

                ft.Row(
                    controls=[btnbuilde],
                    alignment=ft.MainAxisAlignment.CENTER)],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,spacing=15))

if __name__ == "__main__":
    ft.run(main)