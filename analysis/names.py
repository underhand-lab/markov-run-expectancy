"""번역본에 함께 쓰는 구단·선수 이름 표기. lineup/scripts/team-pages.py와 analysis/translate-charts.py가 읽는다."""
LANGS = ['ja', 'en']

_TEAMS = 'KIA:KIA:KIA KT:KT:KT LG:LG:LG NC:NC:NC SSG:SSG:SSG 두산:斗山:Doosan 롯데:ロッテ:Lotte 삼성:サムスン:Samsung 키움:キウム:Kiwoom 한화:ハンファ:Hanwha'

# 한글:일본어:영어. 영어의 _는 빈칸이다
_PLAYERS = '''
박찬호:パク・チャンホ:Park_Chan-ho 최형우:チェ・ヒョンウ:Choi_Hyoung-woo 위즈덤:ウィズダム:Wisdom 오선우:オ・ソヌ:Oh_Sun-woo 김호령:キム・ホリョン:Kim_Ho-ryeong 나성범:ナ・ソンボム:Na_Sung-bum 김선빈:キム・ソンビン:Kim_Sun-bin 한준수:ハン・ジュンス:Han_Jun-su 김태군:キム・テグン:Kim_Tae-gun
최지훈:チェ・ジフン:Choi_Ji-hoon 박성한:パク・ソンハン:Park_Seong-han 한유섬:ハン・ユソム:Han_Yoo-seom 고명준:コ・ミョンジュン:Ko_Myeong-jun 정준재:チョン・ジュンジェ:Jung_Jun-jae 에레디아:エレディア:Heredia 최정:チェ・ジョン:Choi_Jeong 조형우:チョ・ヒョンウ:Cho_Hyeong-woo 안상현:アン・サンヒョン:An_Sang-hyun
안현민:アン・ヒョンミン:Ahn_Hyun-min 허경민:ホ・ギョンミン:Hur_Kyoung-min 장성우:チャン・ソンウ:Jang_Sung-woo 황재균:ファン・ジェギュン:Hwang_Jae-gyun 김상수:キム・サンス:Kim_Sang-su 김민혁:キム・ミンヒョク:Kim_Min-hyuck 로하스:ロハス:Rojas 강백호:カン・ベクホ:Kang_Baek-ho 권동진:クォン・ドンジン:Kwon_Dong-jin
노시환:ノ・シファン:Roh_Si-hwan 문현빈:ムン・ヒョンビン:Moon_Hyun-bin 채은성:チェ・ウンソン:Chae_Eun-seong 손아섭:ソン・アソプ:Son_Ah-seop 이진영:イ・ジニョン:Lee_Jin-young 최재훈:チェ・ジェフン:Choi_Jae-hoon 김태연:キム・テヨン:Kim_Tae-yean 하주석:ハ・ジュソク:Ha_Ju-suk 황영묵:ファン・ヨンムク:Hwang_Yeong-mook
문보경:ムン・ボギョン:Moon_Bo-gyeong 김현수:キム・ヒョンス:Kim_Hyun-soo 박해민:パク・ヘミン:Park_Hae-min 문성주:ムン・ソンジュ:Moon_Sung-ju 신민재:シン・ミンジェ:Shin_Min-jae 박동원:パク・トンウォン:Park_Dong-won 오스틴:オースティン:Austin 오지환:オ・ジファン:Oh_Ji-hwan 구본혁:ク・ボンヒョク:Koo_Bon-hyeok
송성문:ソン・ソンムン:Song_Sung-mun 이주형:イ・ジュヒョン:Lee_Ju-hyoung 최주환:チェ・ジュファン:Choi_Joo-hwan 임지열:イム・ジヨル:Im_Ji-yeol 카디네스:カーデナス:Cardenas 어준서:オ・ジュンソ:Eo_Jun-seo 김건희:キム・ゴンヒ:Kim_Gun-hee 김태진:キム・テジン:Kim_Tae-jin 박주홍:パク・チュホン:Park_Ju-hong
레이예스:レイエス:Reyes 고승민:コ・スンミン:Ko_Seung-min 전준우:チョン・ジュヌ:Jeon_Jun-woo 윤동희:ユン・ドンヒ:Yoon_Dong-hee 나승엽:ナ・スンヨプ:Na_Seung-yeup 손호영:ソン・ホヨン:Son_Ho-young 전민재:チョン・ミンジェ:Jeon_Min-jae 유강남:ユ・ガンナム:Yoo_Kang-nam 장두성:チャン・ドゥソン:Jang_Du-seong
김주원:キム・ジュウォン:Kim_Ju-won 김휘집:キム・フィジプ:Kim_Hwi-jip 박민우:パク・ミヌ:Park_Min-woo 권희동:クォン・ヒドン:Kwon_Hui-dong 최원준:チェ・ウォンジュン:Choi_Won-jun 박건우:パク・コンウ:Park_Kun-woo 데이비슨:デビッドソン:Davidson 김형준:キム・ヒョンジュン:Kim_Hyung-jun 이우성:イ・ウソン:Lee_Woo-sung
케이브:ケイブ:Cave 정수빈:チョン・スビン:Jung_Soo-bin 양의지:ヤン・ウィジ:Yang_Eui-ji 김재환:キム・ジェファン:Kim_Jae-hwan 강승호:カン・スンホ:Kang_Seung-ho 오명진:オ・ミョンジン:Oh_Myeong-jin 이유찬:イ・ユチャン:Lee_Yu-chan 박준순:パク・チュンスン:Park_Jun-soon 양석환:ヤン・ソクファン:Yang_Suk-hwan
디아즈:ディアス:Diaz 구자욱:ク・ジャウク:Koo_Ja-wook 이재현:イ・ジェヒョン:Lee_Jae-hyeon 김성윤:キム・ソンユン:Kim_Sung-yoon 김영웅:キム・ヨンウン:Kim_Young-woong 강민호:カン・ミンホ:Kang_Min-ho 류지혁:リュ・ジヒョク:Ryu_Ji-hyuk 김지찬:キム・ジチャン:Kim_Ji-chan 박병호:パク・ピョンホ:Park_Byung-ho
'''


def _table(text, i):
    return {k: v.replace('_', ' ') for k, *names in (x.split(':') for x in text.split()) for v in [names[i]]}


TEAMS = {lang: _table(_TEAMS, i) for i, lang in enumerate(LANGS)}
PLAYERS = {lang: _table(_PLAYERS, i) for i, lang in enumerate(LANGS)}
