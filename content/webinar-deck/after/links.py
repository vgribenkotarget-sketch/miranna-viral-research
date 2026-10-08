"""Ссылки и QR-коды для слайда «О Miranna» в версии презентации после вебинара 8 октября."""
import segno

CAMPAIGN = "webinar_sokolova_2026-10-08"
LINKS = {
    # OneLink (AppsFlyer): метки задаются параметрами pid / c, а не utm_*
    "app": f"https://miran.onelink.me/FJ1l?af_xp=custom&pid=webinar&c={CAMPAIGN}&af_adset=presentation",
    "club": f"https://club.miranna.io/?utm_source=webinar&utm_medium=presentation&utm_campaign={CAMPAIGN}",
    # Telegram не передаёт UTM-метки; для учёта переходов лучше отдельная пригласительная ссылка канала
    "cold": "https://t.me/holoddush",
}

if __name__ == "__main__":
    for k, url in LINKS.items():
        segno.make(url, error="m").save(f"qr-{k}.png", scale=20, border=1, dark="#14151C", light="#FFFFFF")
        print(k, url)
