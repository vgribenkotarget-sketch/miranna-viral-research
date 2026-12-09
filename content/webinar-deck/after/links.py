"""Ссылки и QR-коды для слайда «О Miranna» в версии презентации после вебинара 8 октября."""
import segno

CAMPAIGN = "sokolova_0810"
LINKS = {
    # OneLink (AppsFlyer): метки задаются параметрами pid / c, а не utm_*
    "app": f"https://miran.onelink.me/FJ1l?af_xp=custom&pid=webinar&c={CAMPAIGN}",
    "club": f"https://club.miranna.io/?utm_source=webinar&utm_medium=pdf&utm_campaign={CAMPAIGN}",
    # Telegram не передаёт UTM-метки; для учёта переходов лучше отдельная пригласительная ссылка канала
    "cold": "https://t.me/holoddush",
}

if __name__ == "__main__":
    for k, url in LINKS.items():
        segno.make(url, error="l").save(f"qr-{k}.png", scale=12, border=3, dark="#14151C", light="#FFFFFF")
        print(k, url)
