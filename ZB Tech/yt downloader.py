import yt_dlp

link = input("Link daalo: ")

ydl_opts = {
    'outtmpl': 'downloads/%(title)s.%(ext)s',
}
try:
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([link])
        print("Ho gaya ZB! Download complete.")
except Exception as e:
	print(" Error aa gya h",e)