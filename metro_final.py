import flet as ft
import random

# --- داده‌های مترو ---
metro_lines = {
    "خط 1 (قرمز)": {"color": "red", "stations": ["تجریش", "قیطریه", "شهید صدر", "قلهک", "دکتر شریعتی", "میرداماد", "شهید حقانی", "شهید همت", "مصلی امام خمینی", "شهید بهشتی", "شهید مفتح", "شهدای هفتم تیر", "طالقانی", "دروازه دولت", "سعدی", "امام خمینی", "پانزده خرداد", "خیام", "مولوی", "شوش", "پایانه جنوب", "شهید بخارایی", "علی‌آباد", "جوانمرد قصاب", "شهر ری", "پالایشگاه", "شاهد - باقرشهر", "حرم مطهر امام خمینی", "کهریزک"]},
    "خط 2 (آبی تیره)": {"color": "blue900", "stations": ["صادقیه", "طرشت", "دانشگاه شریف", "شادمان", "نواب صفوی", "میدان حر", "حسن‌آباد", "امام خمینی", "ملت", "بهارستان", "دروازه شمیران", "مدنی", "سبلان", "فدک", "جانبازان", "سرسبز", "دانشگاه علم و صنعت", "شهید باقری", "تهرانپارس", "فرهنگسرا"]},
    "خط 3 (آبی روشن)": {"color": "lightBlue", "stations": ["قائم", "شهید محلاتی", "اقدسیه", "نوبنیاد", "حسین‌آباد", "میدان هروی", "شهید زین‌الدین", "خواجه عبدالله انصاری", "شهید صیاد شیرازی", "شهید قدوسی", "سهروردی", "شهید بهشتی", "میرزای شیرازی", "میدان جهاد", "میدان حضرت ولی عصر", "تئاتر شهر", "منیریه", "مهدیه", "راه آهن", "جوادیه", "زمزم", "شهرک شریعتی", "عبدل‌آباد", "نعمت‌آباد", "آزادگان"]},
    "خط 4 (زرد)": {"color": "yellow700", "stations": ["شهید کلاهدوز", "نیروی هوایی", "نبرد", "پیروزی", "ابن سینا", "میدان شهدا", "دروازه شمیران", "دروازه دولت", "فردوسی", "تئاتر شهر", "میدان انقلاب اسلامی", "توحید", "شادمان", "حبیب‌الله", "استاد معین", "میدان آزادی", "بیمه", "شهرک اکباتان", "ارم سبز", "علامه جعفری", "چهارباغ"]},
    "خط 5 (سبز)": {"color": "green", "stations": ["صادقیه", "ارم سبز", "ورزشگاه آزادی", "چیتگر", "ایران خودرو", "وردآورد", "گرم دره", "اتمسفر", "کرج", "محمدشهر", "گلشهر", "شهید سپهبد قاسم سلیمانی"]},
    "خط 6 (صورتی)": {"color": "pink", "stations": ["کوهسار", "شهدای کن", "شهر و", "شهرزیبا", "آیت‌الله کاشانی", "شهید ستاری", "شهید اشرفی اصفهانی", "یادگار امام", "مرزداران", "شهرک آزمایش", "دانشگاه تربیت مدرس", "کارگر", "بوستان لاله", "میدان حضرت ولی عصر", "شهدای هفتم تیر", "ایستگاه بهار شیراز", "سرباز", "امام حسین", "میدان شهدا", "امیرکبیر", "شهدای هفده شهریور", "میدان خراسان", "شهید رضایی", "بعثت", "کیان شهر", "دولت آباد", "چشمه علی", "ابن بابویه", "میدان حضرت عبدالعظیم", "حرم حضرت عبدالعظیم"]},
    "خط 7 (بنفش)": {"color": "purple", "stations": ["میدان کتاب", "شهید دادمان", "میدان صنعت", "برج میلاد تهران", "بوستان گفتگو", "دانشگاه تربیت مدرس", "مدافعان سلامت", "توحید", "شهید نواب صفوی", "رودکی", "کمیل", "بریانک", "هلال احمر", "مهدیه", "میدان محمدیه", "مولوی", "میدان قیام", "شهدای هفده شهریور", "چهل تن دولاب", "آهنگ", "بسیج", "ورزشگاه تختی"]}
}

# --- منطق برنامه ---
metro_graph = {}
station_to_lines = {}

for line_name, data in metro_lines.items():
    for i, st in enumerate(data["stations"]):
        if st not in station_to_lines: station_to_lines[st] = []
        station_to_lines[st].append(line_name)
        if st not in metro_graph: metro_graph[st] = set()
        if i > 0: metro_graph[st].add(data["stations"][i-1])
        if i < len(data["stations"]) - 1: metro_graph[st].add(data["stations"][i+1])

def find_path(start, end):
    queue = [[start]]; visited = {start}
    while queue:
        path = queue.pop(0)
        if path[-1] == end: return path
        for n in metro_graph.get(path[-1], []):
            if n not in visited: visited.add(n); queue.append(path + [n])
    return None

def get_common_line(s1, s2):
    l1 = set(station_to_lines[s1])
    l2 = set(station_to_lines[s2])
    common = list(l1 & l2)
    return common[0] if common else None

def get_direction(line_name, current_station, next_station):
    stations_list = metro_lines[line_name]["stations"]
    try:
        idx_curr = stations_list.index(current_station)
        idx_next = stations_list.index(next_station)
        if idx_next > idx_curr: return stations_list[-1]
        else: return stations_list[0]
    except: return "نامشخص"

# --- ظاهر گرافیکی ---
def main(page: ft.Page):
    page.title = "مسیریاب هوشمند مترو"
    page.rtl = True
    page.theme_mode = "light"
    
    card_color = "surfaceVariant"
    text_on_card = "onSurfaceVariant"
    
    try:
        map_img = ft.Image(src="map.jpg", fit=ft.ImageFit.CONTAIN, border_radius=10)
    except:
        map_img = ft.Text("عکس map.jpg پیدا نشد")

    line_origin = ft.Dropdown(label="خط مبدا", options=[ft.dropdown.Option(l) for l in metro_lines], expand=True)
    st_origin = ft.Dropdown(label="ایستگاه مبدا", expand=True)
    line_dest = ft.Dropdown(label="خط مقصد", options=[ft.dropdown.Option(l) for l in metro_lines], expand=True)
    st_dest = ft.Dropdown(label="ایستگاه مقصد", expand=True)
    
    route_view = ft.Column(scroll="auto", expand=True)
    
    def toggle_theme(e):
        page.theme_mode = "dark" if page.theme_mode == "light" else "light"
        theme_btn.icon = "light_mode" if page.theme_mode == "dark" else "dark_mode"
        page.update()
    
    theme_btn = ft.IconButton("dark_mode", on_click=toggle_theme)

    def update_stations(e):
        ctrl = st_origin if e.control == line_origin else st_dest
        line_val = line_origin.value if e.control == line_origin else line_dest.value
        if line_val:
            ctrl.options = [ft.dropdown.Option(s) for s in metro_lines[line_val]["stations"]]
            ctrl.value = None
            page.update()

    line_origin.on_change = update_stations
    line_dest.on_change = update_stations

    def run_simulation(e):
        if not st_origin.value or not st_dest.value: return
        
        path = find_path(st_origin.value, st_dest.value)
        if not path: return

        route_view.controls.clear()
        
        # --- استفاده از random اینجاست ---
        wait_time = random.randint(2, 15) # تولید عدد شانسی
        
        header = ft.Container(
            content=ft.Column([
                ft.Text("گزارش سفر", size=20, weight="bold"),
                # اضافه کردن زمان قطار بعدی به هدر
                ft.Text(f"ایستگاه‌ها: {len(path)-1} | زمان: {(len(path)-1)*4} دقیقه | قطار بعدی: {wait_time} دقیقه", color="blue", weight="bold")
            ]),
            padding=10
        )
        route_view.controls.append(header)

        current_line_name = get_common_line(path[0], path[1])
        current_line_color = metro_lines.get(current_line_name, {}).get("color", "grey")
        direction = get_direction(current_line_name, path[0], path[1])

        route_view.controls.append(
            ft.Container(
                content=ft.Row([
                    ft.Icon("trip_origin", color="green", size=30),
                    ft.Column([
                        ft.Text("مبدا: " + path[0], size=16, weight="bold"),
                        ft.Row([
                            ft.Text(f"سوار شوید: {current_line_name}", color=current_line_color, weight="bold"),
                            ft.Container(content=ft.Text(f"(سمت {direction})", size=12, color="white"), bgcolor=current_line_color, padding=3, border_radius=5)
                        ])
                    ])
                ]),
                padding=10, border=ft.border.all(1, "green"), border_radius=10
            )
        )

        for i in range(1, len(path) - 1):
            station = path[i]
            next_station = path[i+1]
            next_segment_line = get_common_line(station, next_station)
            
            if next_segment_line != current_line_name:
                new_color = metro_lines.get(next_segment_line, {}).get("color", "grey")
                new_direction = get_direction(next_segment_line, station, next_station)
                
                alert_card = ft.Container(
                    content=ft.Row([
                        ft.Icon("transfer_within_a_station", color="orange", size=40),
                        ft.Column([
                            ft.Text(f"ایستگاه تعویض: {station}", size=16, weight="bold", color=text_on_card),
                            ft.Text(f"پیاده شوید و به {next_segment_line} بروید", color="orange", weight="bold"),
                            ft.Container(
                                content=ft.Row([
                                    ft.Icon("arrow_forward", size=15, color="white"),
                                    ft.Text(f"قطار به سمت: {new_direction}", color="white", weight="bold")
                                ]),
                                bgcolor="orange", padding=5, border_radius=5
                            )
                        ])
                    ]),
                    bgcolor=card_color,
                    padding=15,
                    border_radius=10,
                    border=ft.border.all(2, "orange")
                )
                route_view.controls.append(alert_card)
                
                current_line_name = next_segment_line
                current_line_color = new_color
            
            else:
                route_view.controls.append(
                    ft.Container(
                        content=ft.Row([
                            ft.Container(width=4, height=20, bgcolor=current_line_color, margin=ft.margin.only(right=13, left=13)),
                            ft.Text(station, size=12, color=text_on_card)
                        ]),
                        padding=0
                    )
                )

        route_view.controls.append(
            ft.Container(
                content=ft.Row([
                    ft.Icon("location_on", color="red", size=30),
                    ft.Text("مقصد: " + path[-1], size=16, weight="bold")
                ]),
                padding=10, border=ft.border.all(1, "red"), border_radius=10, margin=ft.margin.only(top=10)
            )
        )
        
        page.update()

    btn = ft.ElevatedButton("محاسبه مسیر", on_click=run_simulation, height=50, style=ft.ButtonStyle(bgcolor="indigo", color="white"))

    page.add(
        ft.Row([ft.Text("مسیریاب مترو تهران", size=24, weight="bold"), theme_btn], alignment="spaceBetween"),
        ft.Divider(),
        ft.ResponsiveRow([
            ft.Column([
                ft.Container(
                    content=ft.Column([
                        ft.Text("تنظیمات", weight="bold"),
                        line_origin, st_origin,
                        line_dest, st_dest,
                        btn
                    ]),
                    padding=15, 
                    bgcolor=card_color,
                    border_radius=10
                ),
            ], col={"sm": 12, "md": 4}),
            
            ft.Column([
                ft.Container(
                    content=route_view,
                    padding=15,
                    bgcolor=card_color,
                    border_radius=10,
                    height=500
                )
            ], col={"sm": 12, "md": 4}),

            ft.Column([
                ft.Container(content=map_img, border_radius=10, border=ft.border.all(1, "grey"))
            ], col={"sm": 12, "md": 4})
        ])
    )

ft.app(target=main, view=ft.WEB_BROWSER, assets_dir=".")