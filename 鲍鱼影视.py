import base64
import hashlib
import html as html_lib
import json
import random
import re
import string
import sys
import time
from urllib.parse import quote, urljoin
sys.path.append("..")
try:
    from base.spider import Spider as BaseSpider
except Exception:
    class BaseSpider(object):
        def fetch(self, url, headers=None, **kw):
            import urllib.request
            req = urllib.request.Request(url, headers=headers or {})
            with urllib.request.urlopen(req, timeout=4) as r:
                class R(object):
                    pass
                o = R()
                o.text = r.read().decode("utf-8", "ignore")
                o.content = o.text.encode()
                o.url = url
                o.status_code = 200
                return o
        def log(self, *a):
            print(*a)
def _sort_cats(cats):
    asian = ("亚洲", "中国", "韩国", "日本", "泰国", "越南", "台湾", "香港", "菲律宾", "印尼", "马来西亚", "探花", "糖心", "天美", "蜜桃", "91制片厂", "麻豆", "饼干姐姐", "玩偶姐姐", "传媒")
    beauty = ("WOWGIRLS", "MetArt", "SexArt", "Hegre", "Femjoy", "Playboy", "Vixen", "X-Art",
              "Joymii", "高画质", "美女", "精选", "女神", "粉", "馒头", "大长腿", "身材", "白虎", "特写")
    variety = [c for c in cats if "综艺" in c[1]]
    pool = [c for c in cats if c not in variety]
    a = [c for c in pool if any(k in c[1] for k in asian)]
    b = [c for c in pool if c not in a and any(k in c[1] for k in beauty)]
    rest = [c for c in pool if c not in a and c not in b]
    return [("nikia|recommend", "Nikia·推荐")] + a + b + rest + variety
class Spider(BaseSpider):
    HOST = "https://teenxy.com"
    UA = ("Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 "
          "(KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")
    DUA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
           "(KHTML, like Gecko) Chrome/120.0 Safari/537.36")
    HEADERS = {"User-Agent": UA, "Referer": "https://teenxy.com/"}
    CATS = [
        ('aijiao|madouchuanmei', '爱交·麻豆传媒免费'),
        ('aijiao|tianmeichuanmei', '爱交·天美传媒免费'),
        ('aijiao|tangxin', '爱交·糖心Vlog免费'),
        ('aijiao|bingganjiejie', '爱交·饼干姐姐免费'),
        ('aijiao|hongkongdoll', '爱交·玩偶姐姐免费'),
        ('aijiao|guodongchuanmei', '爱交·果冻传媒免费'),
        ('aijiao|xingkongchuanmei', '爱交·星空传媒免费'),
        ('aijiao|jingdong', '爱交·精东传媒免费'),
        ('aijiao|91zhipianchang', '爱交·91制片厂免费'),
        ('aijiao|tag:探花', '爱交·探花免费'),
        ('aijiao|tag:按摩', '爱交·按摩免费'),
        ('xv|chinese massage', 'XVideos·按摩店搜索'),
        ('aijiao|tag:自拍', '爱交·自拍免费'),
        ('xv|asian selfie masturbation', 'XVideos·自拍搜索'),
        ('xnxx|Jelly Media', 'XNXX·天美免费搜索'),
        ('eporner|糖心', 'Eporner·糖心Vlog免费搜索'),
        ('eporner|玩偶姐姐', 'Eporner·玩偶姐姐免费搜索'),
        ('xv|麻豆', 'XVideos·麻豆免费搜索'),
        ('xnxx|madou', 'XNXX·麻豆免费搜索'),
        ('txxx|麻豆', 'TXXX·麻豆免费搜索'),
        ('upornia|麻豆', 'Upornia·麻豆免费搜索'),
        ('hdzog|麻豆', 'HDZog·麻豆免费搜索'),
        ('eporner|madou', 'Eporner·麻豆免费搜索'),
        ('xv|chinese webcam', 'XVideos·中国网红搜索'),
        ('xv|tanhua chinese', 'XVideos·探花搜索'),
        ('xv|chinese couple', 'XVideos·糖心搜索'),
        ('xv|Jelly Media', 'XVideos·天美免费搜索'),
        ('xv|chinese pink', 'XVideos·蜜桃搜索'),
        ('xv|91CM', 'XVideos·91制片厂搜索'),
        ('teenxy|asian-porn', 'TEENXY·🌏亚洲'),
        ('teenxy|russian-porno', 'TEENXY·🇷🇺俄罗斯'),
        ('teenxy|couple', 'TEENXY·双人'),
        ('teenxy|lesbians', 'TEENXY·女同'),
        ('teenxy|beautiful', 'TEENXY·精选'),
        ('teenxy|search/blonde%20beautiful', 'TEENXY·金发美女搜索'),
        ('teenxy|search/brunette%20beautiful', 'TEENXY·黑发美女搜索'),
        ('teenxy|search/WOWGIRLS', 'TEENXY·WOWGIRLS高画质搜索'),
        ('xv|femjoy', 'XVideos·Femjoy搜索'),
        ('xv|playboy', 'XVideos·Playboy搜索'),
        ('teenxy|search/Vixen', 'TEENXY·Vixen搜索'),
        ('teenxy|search/X-Art', 'TEENXY·X-Art搜索'),
        ('teenxy|search/Joymii', 'TEENXY·Joymii搜索'),
        ('teenxy|search/21Naturals', 'TEENXY·21Naturals搜索'),
        ('teenxy|search/Bellesa', 'TEENXY·Bellesa搜索'),
        ('teenxy|search/Nubiles', 'TEENXY·Nubiles搜索'),
        ('teenxy|search/female masturbation', 'TEENXY·自慰搜索'),
        ('teenxy|search/Twistys', 'TEENXY·Twistys搜索'),
        ('teenxy|search/Brazzers', 'TEENXY·Brazzers搜索'),
        ('teenxy|search/Tushy', 'TEENXY·Tushy搜索'),
        ('teenxy|search/Blacked', 'TEENXY·Blacked搜索'),
        ('teenxy|search/Mofos', 'TEENXY·Mofos搜索'),
        ('teenxy|search/blonde', 'TEENXY·金发搜索'),
        ('teenxy|search/brunette', 'TEENXY·黑发搜索'),
        ('xv|mpl studios', 'XVideos·MPL搜索'),
        ('xv|pink pussy hd', 'XVideos·粉逼高清搜索'),
        ('xv|trans man pussy', 'XVideos·男生带逼搜索'),
        ('xv|korean girl', 'XVideos·韩国'),
        ('xv|japanese', 'XVideos·日本'),
        ('xv|thai', 'XVideos·泰国'),
        ('xv|vietnamese', 'XVideos·越南'),
        ('xv|indian girl', 'XVideos·印度'),
        ('xv|ukrainian', 'XVideos·乌克兰'),
        ('xv|american', 'XVideos·美国'),
        ('xv|british', 'XVideos·英国'),
        ('xv|french', 'XVideos·法国'),
        ('xv|german', 'XVideos·德国'),
        ('xv|italian', 'XVideos·意大利'),
        ('xv|spanish', 'XVideos·西班牙'),
        ('xv|brazilian', 'XVideos·巴西'),
        ('xv|latina', 'XVideos·拉丁'),
        ('xv|arab', 'XVideos·阿拉伯'),
        ('xv|turkish', 'XVideos·土耳其'),
        ('xv|canadian', 'XVideos·加拿大'),
        ('xv|australian', 'XVideos·澳大利亚'),
        ('xv|polish', 'XVideos·波兰'),
        ('xv|czech', 'XVideos·捷克'),
        ('xv|hungarian', 'XVideos·匈牙利'),
        ('xv|romanian', 'XVideos·罗马尼亚'),
        ('xv|bulgarian', 'XVideos·保加利亚'),
        ('xv|greek', 'XVideos·希腊'),
        ('xv|portuguese', 'XVideos·葡萄牙'),
        ('xv|dutch', 'XVideos·荷兰'),
        ('xv|swedish', 'XVideos·瑞典'),
        ('xv|norwegian girl', 'XVideos·挪威'),
        ('xv|denmark', 'XVideos·丹麦'),
        ('xv|finnish', 'XVideos·芬兰'),
        ('xv|mexican', 'XVideos·墨西哥'),
        ('xv|colombian', 'XVideos·哥伦比亚'),
        ('xv|argentinian', 'XVideos·阿根廷'),
        ('xv|chilean', 'XVideos·智利'),
        ('xv|peruvian', 'XVideos·秘鲁'),
        ('xv|filipina', 'XVideos·菲律宾'),
        ('xv|indonesian', 'XVideos·印尼'),
        ('xv|malaysian', 'XVideos·马来西亚'),
        ('xv|taiwanese girl', 'XVideos·台湾'),
        ('xv|hong kong girl', 'XVideos·香港'),
        ('xv|asian long legs', 'XVideos·亚洲大长腿'),
        ('xv|asian model', 'XVideos·亚洲'),
        ('xv|home', 'XVideos·首页全部'),
        ('xv|russian', 'XVideos·俄罗斯'),
        ('xv|standing carry', 'XVideos·站着抱起搜索'),
        ('xv|standing', 'XVideos·站着高难度搜索'),
        ('ph|search/onlyfans', 'Pornhub·OnlyFans'),
        ('ph|search/fansly', 'Pornhub·Fansly'),
        ('xv|brazzers', 'XVideos·Brazzers搜索'),
        ('xv|vixen', 'XVideos·Vixen搜索'),
        ('xv|manyvids', 'XVideos·ManyVids搜索'),
        ('xv|jk uniform cosplay', 'XVideos·JK制服搜索'),
        ('xv|black stockings', 'XVideos·黑丝搜索'),
        ('xv|european pink pussy', 'XVideos·欧洲'),
        ('xv|shemale', 'XVideos·人妖搜索'),
        ('xv|trans girl', 'XVideos·变性搜索'),
        ('xv|trans man', 'XVideos·变性男生搜索'),
        ('xv|masturbation', 'XVideos·自慰搜索'),
        ('xv|futanari', 'XVideos·双性人搜索'),
        ('xv|gay', 'XVideos·男同搜索'),
        ('xv|viv thomas', 'XVideos·VivThomas搜索'),
        ('xv|metart x', 'XVideos·MetArtX搜索'),
        ('xv|the life erotic', 'XVideos·LifeErotic搜索'),
        ('xv|rylsky art', 'XVideos·Rylsky搜索'),
        ('xv|chinese subtitles', 'XVideos·中文字幕搜索'),
        ('xv|pink pussy masturbation', 'XVideos·粉逼扣逼搜索'),
        ('xv|digital desire', 'XVideos·DigitalDesire搜索'),
        ('xv|ftv girls', 'XVideos·FTVGirls搜索'),
        ('xv|erika lust', 'XVideos·ErikaLust搜索'),
        ('xv|slayed lesbian', 'XVideos·Slayed搜索'),
        ('xv|girlfriends films', 'XVideos·Girlfriends搜索'),
        ('xv|new sensations', 'XVideos·NewSensations搜索'),
        ('xv|elegant angel', 'XVideos·ElegantAngel搜索'),
        ('xv|xl girls', 'XVideos·XLGirls搜索'),
        ('xv|reality kings', 'XVideos·RealityKings搜索'),
        ('xv|naughty america', 'XVideos·NaughtyAmerica搜索'),
        ('xv|bang bros', 'XVideos·BangBros搜索'),
        ('xv|jules jordan', 'XVideos·JulesJordan搜索'),
        ('xv|fake taxi', 'XVideos·FakeTaxi搜索'),
        ('xv|pink pussy close up', 'XVideos·特写搜索'),
        ('xv|puffy pink pussy closeup', 'XVideos·馒头特写搜索'),
        ('xv|asian pink pussy close up', 'XVideos·亚洲特写搜索'),
        ('xv|shaved pink pussy', 'XVideos·白虎搜索'),
        ('xv|evil angel', 'XVideos·EvilAngel搜索'),
        ('xv|digital playground', 'XVideos·DigitalPlayground搜索'),
        ('xv|wicked pictures', 'XVideos·Wicked搜索'),
        ('xv|mile high', 'XVideos·MileHigh搜索'),
        ('xv|blacked raw', 'XVideos·BlackedRaw搜索'),
        ('xv|tushy raw', 'XVideos·TushyRaw搜索'),
        ('xv|adult game show', 'XVideos·成人综艺搜索'),
        ('xv|japanese game show', 'XVideos·日本综艺搜索'),
        ('xv|naked news', 'XVideos·裸体新闻搜索'),
        ('xv|strip game show', 'XVideos·脱衣综艺搜索'),
        ('xv|mutual masturbation', 'XVideos·互相自慰搜索'),
        ('xv|chaturbate', 'XVideos·Chaturbate回放搜索'),
        ('xv|asian camgirl goddess', 'XVideos·亚洲主播女神搜索'),
        ('xv|stripchat asian goddess', 'XVideos·Stripchat搜索'),
        ('xv|puffy pussy', 'XVideos·馒头搜索'),
        ('xv|spankbang pink', 'XVideos·SpankBang搜索'),
        ('xv|european model', 'XVideos·欧美'),
        ('xv|lesbian two girls', 'XVideos·女女搜索'),
        ('xnxx|home', 'XNXX·热门趋势'),
        ('xnxx|asian', 'XNXX·亚洲'),
        ('porntrex|latest-updates', 'Porntrex·最新'),
        ('porntrex|categories/asian', 'Porntrex·亚洲'),
        ('porntrex|search/Nikia', 'Porntrex·Nikia搜索'),
        ('porntrex|categories/shemale', 'Porntrex·人妖'),
        ('ph|mv', 'Pornhub·热门趋势'),
        ('ph|asian', 'Pornhub·亚洲'),
        ('xv|hq porner', 'XVideos·HQPorner搜索'),
        ('elitebabes|new', 'EliteBabes·全部最新'),
        ('elitebabes|asian', 'EliteBabes·亚洲搜索'),
        ('teenxy|search/UltraFilms', 'TEENXY·UltraFilms搜索'),
        ('teenxy|new', 'TEENXY·全部最新'),
        ('teenxy|best', 'TEENXY·热门趋势'),
        ('teenxy|amateur-porn', 'TEENXY·素人'),
        ('teenxy|skinny', 'TEENXY·瘦'),
        ('teenxy|smalltits', 'TEENXY·小胸'),
        ('teenxy|anal', 'TEENXY·肛交'),
        ('teenxy|blowjobs', 'TEENXY·口交'),
        ('teenxy|american-porn', 'TEENXY·🇺🇸美国'),
        ('teenxy|ass-licking', 'TEENXY·舔臀'),
        ('teenxy|big-beautiful-woman', 'TEENXY·丰满'),
        ('teenxy|bdsm', 'TEENXY·BDSM'),
        ('teenxy|babe', 'TEENXY·美女'),
        ('teenxy|bathroom', 'TEENXY·浴室'),
        ('teenxy|beach', 'TEENXY·海滩'),
        ('teenxy|best-friend', 'TEENXY·闺蜜'),
        ('teenxy|big-ass', 'TEENXY·大屁股'),
        ('teenxy|big-black-cock', 'TEENXY·黑人大鸡吧'),
        ('teenxy|big-cock', 'TEENXY·大鸡吧'),
        ('teenxy|bigtits', 'TEENXY·大胸'),
        ('teenxy|big-white-cock', 'TEENXY·白人大鸡吧'),
        ('teenxy|black-porn', 'TEENXY·黑人专区'),
        ('teenxy|blonde-with-big-tits', 'TEENXY·金发大胸'),
        ('teenxy|bondage', 'TEENXY·捆绑'),
        ('teenxy|brazil-porno', 'TEENXY·🇧🇷巴西'),
        ('teenxy|british-porn', 'TEENXY·🇬🇧英国'),
        ('teenxy|brunette-with-big-tits', 'TEENXY·黑发大胸'),
        ('teenxy|brutal', 'TEENXY·粗暴'),
        ('teenxy|bustygirls', 'TEENXY·丰满女'),
        ('teenxy|fuck-in-car', 'TEENXY·车震'),
        ('teenxy|casting', 'TEENXY·试镜'),
        ('teenxy|chubby', 'TEENXY·微胖'),
        ('teenxy|close-up', 'TEENXY·特写'),
        ('teenxy|clothed', 'TEENXY·穿衣'),
        ('teenxy|compilation', 'TEENXY·合集'),
        ('teenxy|cosplay', 'TEENXY·Cosplay'),
        ('teenxy|cougar', 'TEENXY·熟女姐姐'),
        ('teenxy|creampie', 'TEENXY·中出'),
        ('teenxy|cuckold', 'TEENXY·绿帽'),
        ('teenxy|doggystyle', 'TEENXY·后入'),
        ('teenxy|ebony', 'TEENXY·黑人'),
        ('teenxy|fetish', 'TEENXY·恋物'),
        ('teenxy|fingering', 'TEENXY·扣逼'),
        ('teenxy|gangbang', 'TEENXY·群交'),
        ('teenxy|interracial', 'TEENXY·跨种族'),
        ('teenxy|japanese-porn', 'TEENXY·🇯🇵日本'),
        ('teenxy|lingerie', 'TEENXY·内衣'),
        ('teenxy|massage', 'TEENXY·按摩'),
        ('teenxy|milf', 'TEENXY·熟女'),
        ('teenxy|orgasm', 'TEENXY·高潮'),
        ('teenxy|outdoor', 'TEENXY·户外'),
        ('teenxy|petite', 'TEENXY·娇小'),
        ('teenxy|pov', 'TEENXY·POV'),
        ('teenxy|public', 'TEENXY·公共场所'),
        ('teenxy|redhead', 'TEENXY·红发'),
        ('teenxy|shower', 'TEENXY·淋浴'),
        ('teenxy|stockings', 'TEENXY·丝袜'),
        ('teenxy|threesome', 'TEENXY·三人'),
        ('teenxy|uniform', 'TEENXY·制服'),
        ('teenxy|voyeur', 'TEENXY·偷窥'),
        ('teenxy|wife', 'TEENXY·人妻'),
        ('teenxy|pussy-licking', 'TEENXY·舔逼'),
        ('teenxy|indian-porn', 'TEENXY·🇮🇳印度'),
        ('teenxy|hard', 'TEENXY·硬核'),
        ('teenxy|female-masturbation', 'TEENXY·女生自慰'),
        ('teenxy|solo-girls', 'TEENXY·女生单人'),
        ('teenxy|bald-pussies', 'TEENXY·白虎'),
        ('teenxy|handjobs', 'TEENXY·手活'),
        ('xnxx|all', 'XNXX·全部搜索'),
        ('ph|new', 'Pornhub·最新'),
        ('youporn|new', 'YouPorn·首页全部'),
        ('youporn|asian', 'YouPorn·亚洲'),
        ('redtube|new', 'RedTube·全部最新'),
        ('redtube|asian', 'RedTube·亚洲'),
        ('tube8|new', 'Tube8·全部最新'),
        ('tube8|asian', 'Tube8·亚洲'),
        ('eporner|new', 'Eporner·首页全部'),
        ('eporner|asian', 'Eporner·亚洲'),
        ('pornone|new', 'PornOne·首页全部'),
        ('pornone|asian', 'PornOne·亚洲'),
        ('xhamster|new', 'xHamster·全部最新'),
        ('xhamster|asian', 'xHamster·亚洲'),
        ('txxx|new', 'TXXX·全部最新'),
        ('txxx|asian', 'TXXX·亚洲'),
        ('thumbzilla|new', 'Thumbzilla·首页全部'),
        ('sunporno|new', 'SunPorno·热门趋势'),
        ('sunporno|asian', 'SunPorno·亚洲'),
        ('empflix|new', 'EmpFlix·精选'),
        ('pornzog|new', 'PornZog·最新'),
        ('pornzog|asian', 'PornZog·亚洲'),
        ('rule34|new', 'Rule34Video·全部最新'),
        ('rule34|asian', 'Rule34Video·亚洲'),
        ('hclips|new', 'HClips·全部最新'),
        ('hclips|asian', 'HClips·亚洲'),
        ('upornia|new', 'Upornia·全部最新'),
        ('upornia|asian', 'Upornia·亚洲'),
        ('hdzog|new', 'HDZog·全部最新'),
        ('hdzog|asian', 'HDZog·亚洲'),
        ('youporn|japanese', 'YouPorn·日本'),
        ('youporn|korean', 'YouPorn·韩国'),
        ('youporn|russian', 'YouPorn·俄罗斯'),
        ('youporn|lesbian', 'YouPorn·女同'),
        ('redtube|japanese', 'RedTube·日本'),
        ('redtube|korean', 'RedTube·韩国'),
        ('redtube|russian', 'RedTube·俄罗斯'),
        ('redtube|lesbian', 'RedTube·女同'),
        ('tube8|japanese', 'Tube8·日本'),
        ('tube8|korean', 'Tube8·韩国'),
        ('tube8|russian', 'Tube8·俄罗斯'),
        ('tube8|lesbian', 'Tube8·女同'),
        ('eporner|japanese', 'Eporner·日本'),
        ('eporner|korean', 'Eporner·韩国'),
        ('eporner|russian', 'Eporner·俄罗斯'),
        ('eporner|lesbian', 'Eporner·女同'),
        ('pornone|japanese', 'PornOne·日本'),
        ('pornone|korean', 'PornOne·韩国'),
        ('pornone|russian', 'PornOne·俄罗斯'),
        ('pornone|lesbian', 'PornOne·女同'),
        ('xhamster|japanese', 'xHamster·日本'),
        ('xhamster|korean', 'xHamster·韩国'),
        ('xhamster|russian', 'xHamster·俄罗斯'),
        ('xhamster|lesbian', 'xHamster·女同'),
        ('txxx|japanese', 'TXXX·日本'),
        ('txxx|korean', 'TXXX·韩国'),
        ('txxx|russian', 'TXXX·俄罗斯'),
        ('txxx|lesbian', 'TXXX·女同'),
        ('pornzog|japanese', 'PornZog·日本'),
        ('pornzog|korean', 'PornZog·韩国'),
        ('pornzog|russian', 'PornZog·俄罗斯'),
        ('pornzog|lesbian', 'PornZog·女同'),
        ('rule34|japanese', 'Rule34Video·日本'),
        ('rule34|korean', 'Rule34Video·韩国'),
        ('rule34|russian', 'Rule34Video·俄罗斯'),
        ('rule34|lesbian', 'Rule34Video·女同'),
        ('hclips|japanese', 'HClips·日本'),
        ('hclips|korean', 'HClips·韩国'),
        ('hclips|russian', 'HClips·俄罗斯'),
        ('hclips|lesbian', 'HClips·女同'),
        ('upornia|japanese', 'Upornia·日本'),
        ('upornia|korean', 'Upornia·韩国'),
        ('upornia|russian', 'Upornia·俄罗斯'),
        ('upornia|lesbian', 'Upornia·女同'),
        ('hdzog|japanese', 'HDZog·日本'),
        ('hdzog|korean', 'HDZog·韩国'),
        ('hdzog|russian', 'HDZog·俄罗斯'),
        ('hdzog|lesbian', 'HDZog·女同'),
        ('thumbzilla|asian', 'Thumbzilla·亚洲'),
        ('thumbzilla|japanese', 'Thumbzilla·日本'),
        ('thumbzilla|korean', 'Thumbzilla·韩国'),
        ('thumbzilla|russian', 'Thumbzilla·俄罗斯'),
        ('thumbzilla|lesbian', 'Thumbzilla·女同'),
        ('sunporno|japanese', 'SunPorno·日本'),
        ('sunporno|korean', 'SunPorno·韩国'),
        ('sunporno|russian', 'SunPorno·俄罗斯'),
        ('empflix|asian', 'EmpFlix·亚洲'),
        ('empflix|japanese', 'EmpFlix·日本'),
        ('empflix|korean', 'EmpFlix·韩国'),
        ('empflix|russian', 'EmpFlix·俄罗斯'),
        ('empflix|lesbian', 'EmpFlix·女同'),
        ('elitebabes|korean', 'EliteBabes·韩国搜索'),
        ('elitebabes|lesbian', 'EliteBabes·女同搜索'),
        ('beeg|index', 'Beeg·首页全部'),
        ('beeg|asian', 'Beeg·亚洲'),
        ('beeg|japanese', 'Beeg·日本'),
        ('beeg|korean', 'Beeg·韩国'),
        ('beeg|russian', 'Beeg·俄罗斯'),
        ('beeg|lesbian', 'Beeg·女同'),
        ('beeg|chinese', 'Beeg·中国'),
        ('beeg|thai', 'Beeg·泰国'),
        ('beeg|pink', 'Beeg·粉逼'),
        ('beeg|milf', 'Beeg·熟女'),
        ('cb|all', 'Chaturbate·直播·全部'),
        ('cb|asia', 'Chaturbate·直播·亚洲'),
        ('cb|asia_female', 'Chaturbate·直播·亚洲女'),
        ('cb|chinese', 'Chaturbate·直播·中国'),
        ('cb|female', 'Chaturbate·直播·女'),
        ('cb|couple', 'Chaturbate·直播·情侣'),
        ('cb|trans', 'Chaturbate·直播·变性'),
        ('sc|all', 'Stripchat·直播·全部'),
        ('sc|chinese', 'Stripchat·直播·中国'),
        ('sc|asia', 'Stripchat·直播·亚洲'),
        ('sc|couple', 'Stripchat·直播·情侣'),
        ('sc|trans', 'Stripchat·直播·变性'),
        ('sunporno|lesbian', 'SunPorno·女同'),
        ('ph|search/japanese', 'Pornhub·日本'),
        ('ph|search/korean', 'Pornhub·韩国'),
        ('ph|search/russian', 'Pornhub·俄罗斯'),
        ('ph|search/lesbian', 'Pornhub·女同'),
        ('xnxx|japanese', 'XNXX·日本'),
        ('xnxx|korean', 'XNXX·韩国'),
        ('xnxx|russian', 'XNXX·俄罗斯'),
        ('xnxx|lesbian', 'XNXX·女同'),
        ('xnxx|chinese', 'XNXX·中国'),
        ('xnxx|thai', 'XNXX·泰国'),
        ('xnxx|indian', 'XNXX·印度'),
        ('xnxx|latina', 'XNXX·拉丁'),
        ('xnxx|milf', 'XNXX·熟女'),
        ('xnxx|shemale', 'XNXX·人妖'),
        ('xnxx|cosplay', 'XNXX·Cosplay'),
        ('xnxx|stockings', 'XNXX·丝袜'),
        ('xnxx|masturbation', 'XNXX·自慰'),
        ('youporn|thai', 'YouPorn·泰国'),
        ('youporn|indian', 'YouPorn·印度'),
        ('youporn|latina', 'YouPorn·拉丁'),
        ('youporn|ebony', 'YouPorn·黑人'),
        ('youporn|milf', 'YouPorn·熟女'),
        ('youporn|amateur', 'YouPorn·素人'),
        ('youporn|masturbation', 'YouPorn·自慰'),
        ('youporn|transgender', 'YouPorn·变性'),
        ('youporn|cosplay', 'YouPorn·Cosplay'),
        ('youporn|webcam', 'YouPorn·主播'),
        ('redtube|chinese', 'RedTube·中国'),
        ('redtube|blonde', 'RedTube·金发'),
        ('redtube|thai', 'RedTube·泰国'),
        ('redtube|indian', 'RedTube·印度'),
        ('redtube|latina', 'RedTube·拉丁'),
        ('redtube|ebony', 'RedTube·黑人'),
        ('redtube|milf', 'RedTube·熟女'),
        ('redtube|amateur', 'RedTube·素人'),
        ('redtube|masturbation', 'RedTube·自慰'),
        ('redtube|transgender', 'RedTube·变性'),
        ('redtube|cosplay', 'RedTube·Cosplay'),
        ('redtube|webcam', 'RedTube·主播'),
        ('tube8|chinese', 'Tube8·中国'),
        ('tube8|blonde', 'Tube8·金发'),
        ('tube8|thai', 'Tube8·泰国'),
        ('tube8|indian', 'Tube8·印度'),
        ('tube8|latina', 'Tube8·拉丁'),
        ('tube8|ebony', 'Tube8·黑人'),
        ('tube8|milf', 'Tube8·熟女'),
        ('tube8|amateur', 'Tube8·素人'),
        ('tube8|masturbation', 'Tube8·自慰'),
        ('tube8|transgender', 'Tube8·变性'),
        ('tube8|cosplay', 'Tube8·Cosplay'),
        ('tube8|webcam', 'Tube8·主播'),
        ('thumbzilla|chinese', 'Thumbzilla·中国'),
        ('thumbzilla|thai', 'Thumbzilla·泰国'),
        ('thumbzilla|indian', 'Thumbzilla·印度'),
        ('thumbzilla|latina', 'Thumbzilla·拉丁'),
        ('thumbzilla|ebony', 'Thumbzilla·黑人'),
        ('thumbzilla|blonde', 'Thumbzilla·金发'),
        ('thumbzilla|milf', 'Thumbzilla·熟女'),
        ('thumbzilla|amateur', 'Thumbzilla·素人'),
        ('thumbzilla|cosplay', 'Thumbzilla·Cosplay'),
        ('thumbzilla|webcam', 'Thumbzilla·主播'),
        ('thumbzilla|bigass', 'Thumbzilla·大屁股'),
        ('thumbzilla|small-tits', 'Thumbzilla·小胸'),
        ('thumbzilla|threesome', 'Thumbzilla·三人'),
        ('thumbzilla|pussy-licking', 'Thumbzilla·舔逼'),
        ('eporner|tag:chinese', 'Eporner·中国'),
        ('eporner|tag:thai', 'Eporner·泰国'),
        ('eporner|tag:indian', 'Eporner·印度'),
        ('eporner|tag:latina', 'Eporner·拉丁'),
        ('eporner|tag:pinay', 'Eporner·菲律宾'),
        ('eporner|ebony', 'Eporner·黑人'),
        ('eporner|shemale', 'Eporner·人妖'),
        ('eporner|pregnant', 'Eporner·孕妇'),
        ('eporner|cosplay', 'Eporner·Cosplay'),
        ('eporner|webcam', 'Eporner·主播'),
        ('eporner|blonde', 'Eporner·金发'),
        ('eporner|uniform', 'Eporner·制服'),
        ('pornone|chinese', 'PornOne·中国'),
        ('pornone|thai', 'PornOne·泰国'),
        ('pornone|indian', 'PornOne·印度'),
        ('pornone|latina', 'PornOne·拉丁'),
        ('pornone|ebony', 'PornOne·黑人'),
        ('pornone|blonde', 'PornOne·金发'),
        ('pornone|milf', 'PornOne·熟女'),
        ('pornone|amateur', 'PornOne·素人'),
        ('pornone|shemale', 'PornOne·人妖'),
        ('pornone|pregnant', 'PornOne·孕妇'),
        ('pornone|cosplay', 'PornOne·Cosplay'),
        ('pornone|onlyfans', 'PornOne·OnlyFans'),
        ('pornone|stockings', 'PornOne·丝袜'),
        ('pornone|massage', 'PornOne·按摩'),
        ('xhamster|chinese', 'xHamster·中国'),
        ('xhamster|indian', 'xHamster·印度'),
        ('xhamster|latina', 'xHamster·拉丁'),
        ('xhamster|black', 'xHamster·黑人'),
        ('xhamster|blonde', 'xHamster·金发'),
        ('xhamster|milf', 'xHamster·熟女'),
        ('xhamster|amateur', 'xHamster·素人'),
        ('xhamster|futanari', 'xHamster·双性人'),
        ('xhamster|pregnant', 'xHamster·孕妇'),
        ('xhamster|cosplay', 'xHamster·Cosplay'),
        ('xhamster|stockings', 'xHamster·丝袜'),
        ('xhamster|uncensored', 'xHamster·无码'),
        ('sunporno|chinese', 'SunPorno·中国'),
        ('sunporno|thai', 'SunPorno·泰国'),
        ('sunporno|indian', 'SunPorno·印度'),
        ('sunporno|latina', 'SunPorno·拉丁'),
        ('sunporno|ebony', 'SunPorno·黑人'),
        ('sunporno|blonde', 'SunPorno·金发'),
        ('sunporno|milf', 'SunPorno·熟女'),
        ('sunporno|amateur', 'SunPorno·素人'),
        ('sunporno|shemale', 'SunPorno·人妖'),
        ('sunporno|pregnant', 'SunPorno·孕妇'),
        ('sunporno|cosplay', 'SunPorno·Cosplay'),
        ('sunporno|stockings', 'SunPorno·丝袜'),
        ('sunporno|massage', 'SunPorno·按摩'),
        ('empflix|chinese', 'EmpFlix·中国'),
        ('empflix|thai', 'EmpFlix·泰国'),
        ('empflix|indian', 'EmpFlix·印度'),
        ('empflix|latina', 'EmpFlix·拉丁'),
        ('empflix|ebony', 'EmpFlix·黑人'),
        ('empflix|blonde', 'EmpFlix·金发'),
        ('empflix|milf', 'EmpFlix·熟女'),
        ('empflix|amateur', 'EmpFlix·素人'),
        ('empflix|shemale', 'EmpFlix·人妖'),
        ('empflix|cosplay', 'EmpFlix·Cosplay'),
        ('empflix|webcam', 'EmpFlix·主播'),
        ('empflix|stockings', 'EmpFlix·丝袜'),
        ('empflix|massage', 'EmpFlix·按摩'),
        ('pornzog|chinese', 'PornZog·中国'),
        ('pornzog|thai', 'PornZog·泰国'),
        ('pornzog|indian', 'PornZog·印度'),
        ('pornzog|latina', 'PornZog·拉丁'),
        ('pornzog|ebony', 'PornZog·黑人'),
        ('pornzog|blonde', 'PornZog·金发'),
        ('pornzog|milf', 'PornZog·熟女'),
        ('pornzog|amateur', 'PornZog·素人'),
        ('pornzog|futanari', 'PornZog·双性人'),
        ('pornzog|pregnant', 'PornZog·孕妇'),
        ('pornzog|cosplay', 'PornZog·Cosplay'),
        ('pornzog|pink-pussy', 'PornZog·粉逼'),
        ('pornzog|close-up', 'PornZog·特写'),
        ('pornzog|ukrainian', 'PornZog·乌克兰'),
        ('rule34|futanari', 'Rule34Video·双性人'),
        ('rule34|yuri', 'Rule34Video·百合'),
        ('rule34|milf', 'Rule34Video·熟女'),
        ('rule34|cosplay', 'Rule34Video·Cosplay'),
        ('rule34|creampie', 'Rule34Video·中出'),
        ('rule34|anal', 'Rule34Video·肛交'),
        ('rule34|maid', 'Rule34Video·女仆'),
        ('rule34|nurse', 'Rule34Video·护士'),
        ('rule34|pregnant', 'Rule34Video·孕妇'),
        ('rule34|stockings', 'Rule34Video·丝袜'),
        ('rule34|tentacles', 'Rule34Video·触手'),
        ('rule34|uncensored', 'Rule34Video·无码'),
        ('rule34|ahegao', 'Rule34Video·阿嘿颜'),
        ('elitebabes|blonde', 'EliteBabes·金发搜索'),
        ('elitebabes|brunette', 'EliteBabes·黑发搜索'),
        ('elitebabes|lingerie', 'EliteBabes·内衣搜索'),
        ('elitebabes|stockings', 'EliteBabes·丝袜搜索'),
        ('elitebabes|cosplay', 'EliteBabes·Cosplay搜索'),
        ('elitebabes|petite', 'EliteBabes·娇小搜索'),
        ('elitebabes|solo', 'EliteBabes·单人搜索'),
        ('elitebabes|milf', 'EliteBabes·熟女搜索'),
        ('elitebabes|chinese', 'EliteBabes·中国搜索'),
        ('elitebabes|indian', 'EliteBabes·印度搜索'),
        ('elitebabes|latina', 'EliteBabes·拉丁搜索'),
        ('txxx|chinese', 'TXXX·中国'),
        ('txxx|thai', 'TXXX·泰国'),
        ('txxx|indian', 'TXXX·印度'),
        ('txxx|latina', 'TXXX·拉丁'),
        ('txxx|ebony', 'TXXX·黑人'),
        ('txxx|blonde', 'TXXX·金发'),
        ('txxx|milf', 'TXXX·熟女'),
        ('txxx|amateur', 'TXXX·素人'),
        ('txxx|shemale', 'TXXX·人妖'),
        ('txxx|cosplay', 'TXXX·Cosplay'),
        ('txxx|webcam', 'TXXX·主播'),
        ('txxx|onlyfans', 'TXXX·OnlyFans'),
        ('txxx|stockings', 'TXXX·丝袜'),
        ('txxx|massage', 'TXXX·按摩'),
        ('hclips|chinese', 'HClips·中国'),
        ('hclips|thai', 'HClips·泰国'),
        ('hclips|indian', 'HClips·印度'),
        ('hclips|latina', 'HClips·拉丁'),
        ('hclips|ebony', 'HClips·黑人'),
        ('hclips|blonde', 'HClips·金发'),
        ('hclips|milf', 'HClips·熟女'),
        ('hclips|amateur', 'HClips·素人'),
        ('hclips|shemale', 'HClips·人妖'),
        ('hclips|cosplay', 'HClips·Cosplay'),
        ('hclips|webcam', 'HClips·主播'),
        ('hclips|onlyfans', 'HClips·OnlyFans'),
        ('hclips|stockings', 'HClips·丝袜'),
        ('hclips|massage', 'HClips·按摩'),
        ('upornia|chinese', 'Upornia·中国'),
        ('upornia|thai', 'Upornia·泰国'),
        ('upornia|indian', 'Upornia·印度'),
        ('upornia|latina', 'Upornia·拉丁'),
        ('upornia|ebony', 'Upornia·黑人'),
        ('upornia|blonde', 'Upornia·金发'),
        ('upornia|milf', 'Upornia·熟女'),
        ('upornia|amateur', 'Upornia·素人'),
        ('upornia|shemale', 'Upornia·人妖'),
        ('upornia|cosplay', 'Upornia·Cosplay'),
        ('upornia|webcam', 'Upornia·主播'),
        ('upornia|onlyfans', 'Upornia·OnlyFans'),
        ('upornia|stockings', 'Upornia·丝袜'),
        ('upornia|massage', 'Upornia·按摩'),
        ('hdzog|chinese', 'HDZog·中国'),
        ('hdzog|thai', 'HDZog·泰国'),
        ('hdzog|indian', 'HDZog·印度'),
        ('hdzog|latina', 'HDZog·拉丁'),
        ('hdzog|ebony', 'HDZog·黑人'),
        ('hdzog|blonde', 'HDZog·金发'),
        ('hdzog|milf', 'HDZog·熟女'),
        ('hdzog|amateur', 'HDZog·素人'),
        ('hdzog|shemale', 'HDZog·人妖'),
        ('hdzog|cosplay', 'HDZog·Cosplay'),
        ('hdzog|webcam', 'HDZog·主播'),
        ('hdzog|onlyfans', 'HDZog·OnlyFans'),
        ('hdzog|stockings', 'HDZog·丝袜'),
        ('hdzog|massage', 'HDZog·按摩'),
        ('ph|search/chinese', 'Pornhub·中国'),
        ('ph|search/thai', 'Pornhub·泰国'),
        ('ph|search/indian', 'Pornhub·印度'),
        ('ph|search/latina', 'Pornhub·拉丁'),
        ('ph|search/milf', 'Pornhub·熟女'),
        ('ph|search/amateur', 'Pornhub·素人'),
        ('ph|search/shemale', 'Pornhub·人妖'),
        ('ph|search/cosplay', 'Pornhub·Cosplay'),
        ('ph|search/stockings', 'Pornhub·丝袜'),
        ('ph|search/masturbation', 'Pornhub·自慰'),
        ('porntrex|categories/japanese', 'Porntrex·日本'),
        ('porntrex|categories/russian', 'Porntrex·俄罗斯'),
        ('porntrex|categories/lesbian', 'Porntrex·女同'),
        ('porntrex|categories/indian', 'Porntrex·印度'),
        ('porntrex|categories/blonde', 'Porntrex·金发'),
        ('porntrex|categories/milf', 'Porntrex·熟女'),
        ('porntrex|categories/amateur', 'Porntrex·素人'),
        ('porntrex|categories/uniform', 'Porntrex·制服'),
        ('porntrex|categories/petite', 'Porntrex·娇小'),
        ('porntrex|categories/skinny', 'Porntrex·瘦'),
        ('porntrex|categories/solo', 'Porntrex·单人'),
        ('porntrex|categories/masturbation', 'Porntrex·自慰'),
        ('porntrex|categories/creampie', 'Porntrex·中出'),
        ('porntrex|categories/czech', 'Porntrex·捷克'),
        ('teenxy|latinas', 'TEENXY·🌎拉丁'),
        ('teenxy|czech-porn', 'TEENXY·🇨🇿捷克'),
        ('teenxy|search/vietnamese', 'TEENXY·🇻🇳越南搜索'),
        ('teenxy|search/filipina', 'TEENXY·🇵🇭菲律宾搜索'),
        ('teenxy|search/sri%20lankan', 'TEENXY·🇱🇰斯里兰卡搜索'),
        ('teenxy|search/kazakh', 'TEENXY·🇰🇿哈萨克斯坦搜索'),
        ('teenxy|search/ukrainian', 'TEENXY·🇺🇦乌克兰搜索'),
        ('teenxy|search/belarusian', 'TEENXY·🇧🇾白俄罗斯搜索'),
        ('teenxy|search/slovak', 'TEENXY·🇸🇰斯洛伐克搜索'),
        ('teenxy|search/hungarian', 'TEENXY·🇭🇺匈牙利搜索'),
        ('teenxy|search/romanian', 'TEENXY·🇷🇴罗马尼亚搜索'),
        ('teenxy|search/turkish', 'TEENXY·🇹🇷土耳其搜索'),
        ('teenxy|search/french', 'TEENXY·🇫🇷法国搜索'),
        ('teenxy|search/german', 'TEENXY·🇩🇪德国搜索'),
        ('teenxy|search/italian', 'TEENXY·🇮🇹意大利搜索'),
        ('teenxy|search/spanish', 'TEENXY·🇪🇸西班牙搜索'),
        ('teenxy|search/dutch', 'TEENXY·🇳🇱荷兰搜索'),
        ('teenxy|search/swedish', 'TEENXY·🇸🇪瑞典搜索'),
        ('teenxy|search/danish', 'TEENXY·🇩🇰丹麦搜索'),
        ('teenxy|search/irish', 'TEENXY·🇮🇪爱尔兰搜索'),
        ('teenxy|search/canadian', 'TEENXY·🇨🇦加拿大搜索'),
        ('teenxy|search/mexican', 'TEENXY·🇲🇽墨西哥搜索'),
        ('teenxy|search/argentina', 'TEENXY·🇦🇷阿根廷搜索'),
        ('teenxy|search/colombian', 'TEENXY·🇨🇴哥伦比亚搜索'),
        ('teenxy|search/venezuelan', 'TEENXY·🇻🇪委内瑞拉搜索'),
        ('teenxy|search/cuban', 'TEENXY·🇨🇺古巴搜索'),
        ('teenxy|search/puerto%20rican', 'TEENXY·🇵🇷波多黎各搜索'),
        ('teenxy|search/australian', 'TEENXY·🇦🇺澳大利亚搜索'),
        ('teenxy|search/south%20african', 'TEENXY·🇿🇦南非搜索'),
        ('teenxy|search/afghan', 'TEENXY·🇦🇫阿富汗搜索'),
        ('teenxy|search/arab', 'TEENXY·🌙阿拉伯搜索'),
        ('teenxy|search/african', 'TEENXY·🌍非洲搜索'),
        ('teenxy|search/european', 'TEENXY·🇪🇺欧洲搜索'),
        ('teenxy|search/chinese%20beautiful', 'TEENXY·🇨🇳中国精选搜索'),
        ('teenxy|search/japanese%20beautiful', 'TEENXY·🇯🇵日本精选搜索'),
        ('teenxy|search/thai%20beautiful', 'TEENXY·🇹🇭泰国精选搜索'),
        ('teenxy|search/russian%20beautiful', 'TEENXY·🇷🇺俄罗斯精选搜索'),
        ('teenxy|search/ukrainian%20beautiful', 'TEENXY·🇺🇦乌克兰精选搜索'),
        ('teenxy|search/czech%20beautiful', 'TEENXY·🇨🇿捷克精选搜索'),
        ('teenxy|search/british%20beautiful', 'TEENXY·🇬🇧英国精选搜索'),
        ('teenxy|search/french%20beautiful', 'TEENXY·🇫🇷法国精选搜索'),
        ('teenxy|search/italian%20beautiful', 'TEENXY·🇮🇹意大利精选搜索'),
        ('teenxy|search/latina%20beautiful', 'TEENXY·🌎拉丁精选搜索'),
        ('teenxy|search/european%20beautiful', 'TEENXY·🇪🇺欧洲精选搜索'),
        ('teenxy|search/chinese', 'TEENXY·🇨🇳中国搜索'),
        ('teenxy|search/thai', 'TEENXY·🇹🇭泰国搜索'),
        ('teenxy|search/korean', 'TEENXY·🇰🇷韩国搜索'),
        ('teenxy|search/latina', 'TEENXY·🌎拉丁搜索'),
        ('teenxy|search/ebony', 'TEENXY·黑人搜索'),
        ('teenxy|search/pregnant', 'TEENXY·孕妇搜索'),
        ('teenxy|search/onlyfans', 'TEENXY·OnlyFans搜索'),
        ('teenxy|search/webcam', 'TEENXY·主播搜索'),
        ('teenxy|search/maid', 'TEENXY·女仆搜索'),
        ('teenxy|search/nurse', 'TEENXY·护士搜索'),
        ('teenxy|search/bikini', 'TEENXY·比基尼搜索'),
        ('teenxy|search/yoga', 'TEENXY·瑜伽搜索'),
        ('teenxy|search/massage', 'TEENXY·按摩搜索'),
        ('xv|pregnant', 'XVideos·孕妇搜索'),
        ('xv|maid', 'XVideos·女仆搜索'),
        ('xv|bikini', 'XVideos·比基尼搜索'),
        ('xv|yoga', 'XVideos·瑜伽搜索'),
        ('xv|voyeur', 'XVideos·偷窥搜索'),
        ('xv|massage', 'XVideos·按摩搜索'),
        ('xv|lingerie', 'XVideos·内衣搜索'),
        ('xv|casting', 'XVideos·试镜搜索'),
        ('xv|webcam', 'XVideos·主播搜索'),
        ('xv|glasses', 'XVideos·眼镜搜索'),
        ('xv|hairy', 'XVideos·多毛搜索'),
        ('xv|big clit', 'XVideos·大阴蒂搜索'),
        ('youporn|model/angela-white', 'YouPorn·模特·Angela White'),
        ('youporn|channel/brazzers', 'YouPorn·频道·Brazzers'),
        ('redtube|model/angela+white', 'RedTube·模特·Angela White'),
        ('tube8|model/angela-white', 'Tube8·模特·Angela White'),
        ('thumbzilla|model/angela-white', 'Thumbzilla·模特·Angela White'),
        ('thumbzilla|channel/puba', 'Thumbzilla·频道·Puba'),
        ('pornzog|model/angela-white', 'PornZog·模特·Angela White'),
        ('rule34|model/jackerman', 'Rule34Video·模特·Jackerman'),
        ('elitebabes|metart', 'EliteBabes·MetArt视频搜索'),
        ('teenxy|models/sweetie-fox', 'TEENXY·模特·Sweetie Fox'),
        ('porntrex|models/angela-white', 'Porntrex·模特·Angela White'),
        ('porntrex|channels/faphouse', 'Porntrex·频道·FapHouse'),
        ('ph|channel/brazzers', 'Pornhub·频道·Brazzers'),
        ('sunporno|model/angela-white', 'SunPorno·模特·Angela White'),
        ('teenxy|models/eva-elfie', 'TEENXY·模特·Eva Elfie'),
        ('youporn|model/eva-elfie', 'YouPorn·模特·Eva Elfie'),
        ('redtube|model/eva+elfie', 'RedTube·模特·Eva Elfie'),
        ('pornzog|model/eva-elfie', 'PornZog·模特·Eva Elfie'),
        ('eporner|eva elfie', 'Eporner·Eva Elfie搜索'),
        ('javtiful|videos', 'Javtiful·日本全部最新'),
        ('javtiful|videos?sort=most_viewed', 'Javtiful·日本热门'),
        ('javtiful|videos?sort=most_liked', 'Javtiful·日本精选'),
        ('javtiful|category/beautiful-girl', 'Javtiful·日本美女粉嫩'),
        ('javtiful|category/big-tits', 'Javtiful·日本大胸'),
        ('javtiful|category/chinese-av', 'Javtiful·中国'),
        ('javtiful|category/cosplay', 'Javtiful·日本Cosplay'),
        ('javtiful|category/amateur', 'Javtiful·日本素人'),
        ('javtiful|category/office-lady', 'Javtiful·日本OL'),
        ('javtiful|category/nurse', 'Javtiful·日本护士'),
        ('javtiful|category/drama', 'Javtiful·日本剧情'),
        ('javtiful|category/affair', 'Javtiful·日本出轨'),
        ('javtiful|category/married-woman', 'Javtiful·日本人妻'),
        ('javtiful|category/milf', 'Javtiful·日本熟女'),
        ('javtiful|category/female-boss', 'Javtiful·日本女上司'),
        ('javtiful|category/mature-woman', 'Javtiful·日本成熟女人'),
        ('javtiful|actress/hatano-yui', 'Javtiful·女优·波多野结衣'),
        ('javtiful|actress/iioka-kanako', 'Javtiful·女优·饭冈加奈子'),
        ('javtiful|actress/misono-waka', 'Javtiful·女优·美园和花'),
        ('javtiful|actress/yayoi-mizuki', 'Javtiful·女优·弥生美月'),
        ('javtiful|actress/minatsuki-hikaru', 'Javtiful·女优·皆月光'),
        ('javtiful|actress/hanazawa-himari', 'Javtiful·女优·花泽日葵'),
        ('javtiful|actress/tenma-yui', 'Javtiful·女优·天马唯'),
        ('javtiful|actress/kitano-mina', 'Javtiful·女优·北野未奈'),
        ('javtiful|actress/kuramoto-sumire', 'Javtiful·女优·仓本菫'),
        ('javtiful|actress/shinoda-yuu', 'Javtiful·女优·筱田优'),
        ('javtiful|actress/julia', 'Javtiful·女优·Julia'),
        ('javtiful|actress/hamasaki-mao', 'Javtiful·女优·滨崎真绪'),
        ('av123|all', '123AV·日本全部最新'),
        ('av123|hot', '123AV·日本热门'),
        ('av123|all?sort=week', '123AV·日本周榜'),
        ('av123|genres/beautiful-girl', '123AV·日本美女粉嫩'),
        ('av123|genres/slender', '123AV·日本身材苗条'),
        ('av123|genres/shaved-pussy', '123AV·日本白虎粉嫩'),
        ('av123|genres/big-tits', '123AV·日本大胸'),
        ('av123|genres/beautiful-breasts', '123AV·日本美乳'),
        ('av123|genres/big-ass', '123AV·日本美臀'),
        ('av123|genres/solowork', '123AV·日本自慰单人'),
        ('av123|genres/squirting', '123AV·日本喷水'),
        ('av123|genres/creampie', '123AV·日本中出'),
        ('av123|genres/amateur', '123AV·日本素人'),
        ('av123|genres/high-vision', '123AV·日本高画质'),
        ('av123|genres/drama', '123AV·日本剧情'),
        ('av123|genres/older-sister', '123AV·日本姐姐'),
        ('av123|makers/s-cute', '123AV·日本S-Cute粉嫩'),
        ('av123|actresses/yua-mikami', '123AV·女优·三上悠亚'),
        ('av123|actresses/yui-hatano', '123AV·女优·波多野结衣'),
        ('av123|actresses/shinoda-yu', '123AV·女优·筱田优'),
        ('av123|actresses/hibiki-ohtsuki', '123AV·女优·大槻响'),
        ('av123|actresses/hamazaki-mao', '123AV·女优·滨崎真绪'),
        ('av123|actresses/ichika-matsumoto', '123AV·女优·松本一香'),
        ('av123|actresses/aika', '123AV·女优·Aika'),
        ('av123|actresses/kaede-karen', '123AV·女优·枫可怜'),
        ('av123|actresses/mina-kitano', '123AV·女优·北野未奈'),
        ('av123|actresses/miu-shiramine', '123AV·女优·白峰美羽'),
        ('av123|actresses/nagi-hikaru', '123AV·女优·凪光'),
        ('sexvid|home', 'Sexvid·全部热门'),
        ('sexvid|c/asian/duration', 'Sexvid·亚洲粉嫩'),
        ('sexvid|c/japanese/duration', 'Sexvid·日本粉嫩'),
        ('sexvid|c/chinese/duration', 'Sexvid·中国'),
        ('sexvid|c/thai/duration', 'Sexvid·泰国'),
        ('sexvid|c/asian/date', 'Sexvid·亚洲最新'),
        ('sexvid|c/japanese/date', 'Sexvid·日本最新'),
        ('sexvid|c/babes/duration', 'Sexvid·美女粉嫩'),
        ('sexvid|c/petite/duration', 'Sexvid·身材苗条'),
        ('sexvid|c/shaved/duration', 'Sexvid·白虎粉嫩'),
        ('sexvid|c/masturbation/duration', 'Sexvid·自慰'),
        ('sexvid|c/solo/duration', 'Sexvid·单人自慰'),
        ('sexvid|c/squirting/duration', 'Sexvid·喷水'),
        ('sexvid|c/stockings/duration', 'Sexvid·丝袜'),
        ('sexvid|c/lingerie/duration', 'Sexvid·内衣'),
        ('sexvid|c/massage/duration', 'Sexvid·按摩'),
        ('sexvid|c/amateur/duration', 'Sexvid·素人'),
        ('sexvid|c/homemade/duration', 'Sexvid·自拍'),
        ('sexvid|c/pov/duration', 'Sexvid·POV'),
        ('sexvid|c/big-ass/duration', 'Sexvid·美臀'),
        ('sexvid|c/tits/duration', 'Sexvid·美乳'),
        ('sexvid|c/hardcore/duration', 'Sexvid·硬核'),
        ('sexvid|c/anal/duration', 'Sexvid·肛交'),
        ('sexvid|c/interracial/duration', 'Sexvid·跨种族'),
        ('sexvid|c/latina/duration', 'Sexvid·拉丁'),
        ('sexvid|c/russian/duration', 'Sexvid·俄罗斯'),
        ('sexvid|c/indian/duration', 'Sexvid·印度'),
        ('sexvid|c/old-young/duration', 'Sexvid·熟女'),
        ('zbporn|latest-updates', 'ZBPorn·全部最新'),
        ('zbporn|most-popular', 'ZBPorn·全部热门'),
        ('zbporn|categories/asian', 'ZBPorn·亚洲粉嫩'),
        ('zbporn|categories/japanese', 'ZBPorn·日本粉嫩'),
        ('zbporn|search/chinese', 'ZBPorn·中国搜索'),
        ('zbporn|search/thai', 'ZBPorn·泰国搜索'),
        ('zbporn|search/korean', 'ZBPorn·韩国搜索'),
        ('zbporn|search/filipina', 'ZBPorn·菲律宾搜索'),
        ('zbporn|categories/babes', 'ZBPorn·美女粉嫩'),
        ('zbporn|categories/brunettes', 'ZBPorn·黑发美女'),
        ('zbporn|categories/blondes', 'ZBPorn·金发美女'),
        ('zbporn|categories/big-tits', 'ZBPorn·大胸'),
        ('zbporn|categories/big-asses', 'ZBPorn·美臀'),
        ('zbporn|categories/tits', 'ZBPorn·美乳'),
        ('zbporn|categories/close-ups', 'ZBPorn·特写粉嫩'),
        ('zbporn|categories/solo', 'ZBPorn·单人自慰'),
        ('zbporn|categories/fingering', 'ZBPorn·扣逼自慰'),
        ('zbporn|categories/sex-toys', 'ZBPorn·玩具自慰'),
        ('zbporn|categories/stockings', 'ZBPorn·丝袜'),
        ('zbporn|categories/massage', 'ZBPorn·按摩'),
        ('zbporn|categories/amateur', 'ZBPorn·素人'),
        ('zbporn|categories/webcams', 'ZBPorn·主播'),
        ('zbporn|categories/pornstars', 'ZBPorn·女优'),
        ('zbporn|categories/hd-videos', 'ZBPorn·高画质'),
        ('zbporn|categories/creampie', 'ZBPorn·中出'),
        ('zbporn|categories/shemales', 'ZBPorn·变性'),
        ('zbporn|categories/milfs', 'ZBPorn·熟女'),
        ('zbporn|categories/russian', 'ZBPorn·俄罗斯'),
        ('korean|home', '韩国粉嫩·全部最新'),
        ('korean|category/korean', '韩国粉嫩·韩国电影'),
        ('korean|tag/korean-erotic', '韩国粉嫩·韩国情色粉嫩'),
        ('korean|tag/asian-erotic', '韩国粉嫩·亚洲情色'),
        ('korean|tag/beautiful-girl', '韩国粉嫩·美女粉嫩'),
        ('korean|tag/actress', '韩国粉嫩·女演员'),
        ('korean|tag/celebrity-porn-movies', '韩国粉嫩·明星女神'),
        ('korean|tag/young', '韩国粉嫩·年轻美女'),
        ('korean|tag/big-tits', '韩国粉嫩·大胸'),
        ('korean|tag/nude-boobs', '韩国粉嫩·美乳'),
        ('korean|tag/wife', '韩国粉嫩·人妻'),
        ('korean|tag/sister', '韩国粉嫩·姐姐'),
        ('korean|tag/mother', '韩国粉嫩·妈妈'),
        ('korean|tag/milf', '韩国粉嫩·熟女'),
        ('korean|tag/amateur', '韩国粉嫩·素人'),
        ('korean|tag/lesbian', '韩国粉嫩·女同'),
        ('korean|tag/massage', '韩国粉嫩·按摩'),
        ('korean|tag/uniform', '韩国粉嫩·制服'),
        ('korean|tag/nurse', '韩国粉嫩·护士'),
        ('korean|tag/office', '韩国粉嫩·办公室OL'),
        ('korean|tag/romance', '韩国粉嫩·浪漫剧情'),
        ('korean|tag/drama', '韩国粉嫩·剧情'),
        ('korean|tag/creampie', '韩国粉嫩·中出'),
        ('korean|tag/korean-sex', '韩国粉嫩·韩国性爱'),
        ('korean|tag/solo', '韩国粉嫩·单人'),
        ('korean|tag/threesome', '韩国粉嫩·三人'),
        ('korean|tag/hd', '韩国粉嫩·高画质'),
        ('korean|tag/korean-adult-movies', '韩国粉嫩·韩国成人电影'),
        ('porndig|home', 'PornDig·全部热门'),
        ('porndig|channels/38/asian', 'PornDig·亚洲粉嫩'),
        ('porndig|videos/s=thai', 'PornDig·泰国搜索'),
        ('porndig|studios/42/javhd.html', 'PornDig·日本JAV'),
        ('porndig|channels/882/full-hd', 'PornDig·全高清1080'),
        ('porndig|channels/1172/uhd-4k', 'PornDig·超高清4K'),
        ('porndig|channels/34/young', 'PornDig·年轻美女'),
        ('porndig|videos/s=petite', 'PornDig·身材苗条搜索'),
        ('porndig|channels/43/big-boobs', 'PornDig·大胸'),
        ('porndig|channels/67/small-tits', 'PornDig·小胸粉嫩'),
        ('porndig|channels/1198/big-ass', 'PornDig·美臀'),
        ('porndig|channels/68/squirters', 'PornDig·喷水'),
        ('porndig|channels/47/creampie', 'PornDig·中出'),
        ('porndig|channels/48/masturbation', 'PornDig·自慰'),
        ('porndig|channels/1178/solo', 'PornDig·单人自慰'),
        ('porndig|channels/40/lesbian', 'PornDig·女同'),
        ('porndig|channels/39/milf', 'PornDig·熟女'),
        ('porndig|channels/41/mature', 'PornDig·成熟女人'),
        ('porndig|channels/816/stockings', 'PornDig·丝袜'),
        ('porndig|channels/74/massage', 'PornDig·按摩'),
        ('porndig|channels/1233/cosplay', 'PornDig·Cosplay'),
        ('porndig|channels/1234/nurse', 'PornDig·护士'),
        ('porndig|channels/1243/erotic', 'PornDig·情色粉嫩'),
        ('porndig|channels/1117/european', 'PornDig·欧洲'),
        ('porndig|channels/36/blonde', 'PornDig·金发美女'),
        ('porndig|channels/33/anal', 'PornDig·肛交'),
        ('porndig|videos/s=big-tits', 'PornDig·大胸搜索'),
        ('porndig|videos/s=cosplay', 'PornDig·Cosplay搜索'),
    ]
    CATS = _sort_cats(CATS)
    BLOCK_WORDS = ("teen", "school", "college", "18 year", "18-year", "young girl", "little girl")
    CN_TIDS = {"xv|chinese webcam", "xv|tanhua chinese", "xv|chinese couple",
               "xv|chinese pink", "xv|91CM"}
    KEEP_CN = re.compile(
        r"chinese|china|mainland|domestic|jelly media|model\s?media|maitreya|中文|国产|探花|糖心|天美|蜜桃|网红|主播|华人|国模|91\s?cm|tangxin|tianmei|mitao|tanhua|madou|麻豆|beijing|shanghai|guangzhou|shenzhen|\bMD-\d|\bMDCM\b|\bGDCM\b|\bMLCM\b|[一-鿿]",
        re.I)
    DROP_NONCN = re.compile(
        r"japanese|japan|korean|korea|thai\b|thailand|vietnamese|vietnam|indian|india|taiwan|hong\s?kong|filipina|indonesian|malaysian|latina|colombia|brazilian|russian|ukrainian|american|british|french|german|italian|spanish|arab|turkish|ebony|african|mexican|czech|polish|romanian|[぀-ヿ가-힯฀-๿]",
        re.I)
    XV_COUNTRY_FILTER = {
        "korean girl": r"korean|korea|[가-힯]",
        "japanese": r"japanese|japan|jav|[぀-ヿ]",
        "thai": r"thai|thailand|[฀-๿]",
        "vietnamese": r"vietnamese|vietnam",
        "indian girl": r"indian|india|hindi|desi",
        "taiwanese girl": r"taiwan|台湾|台灣",
        "hong kong girl": r"hong\s?kong|香港",
    }
    TEENXY_COUNTRY_FILTER = {
        "teenxy|search/chinese%20beautiful": r"chinese|china",
        "teenxy|search/japanese%20beautiful": r"japanese|japan",
        "teenxy|search/thai%20beautiful": r"thai|thailand",
        "teenxy|search/russian%20beautiful": r"russian|russia",
        "teenxy|search/ukrainian%20beautiful": r"ukrainian|ukraine",
        "teenxy|search/czech%20beautiful": r"czech",
        "teenxy|search/british%20beautiful": r"british|britain",
        "teenxy|search/french%20beautiful": r"french|france",
        "teenxy|search/italian%20beautiful": r"italian|italy",
        "teenxy|search/latina%20beautiful": r"latina|latino",
        "teenxy|search/european%20beautiful": r"european|europe",
        "teenxy|search/chinese": r"chinese|china",
        "teenxy|search/thai": r"thai|thailand",
        "teenxy|search/korean": r"korean|korea",
        "teenxy|search/vietnamese": r"vietnamese|vietnam",
        "teenxy|search/filipina": r"filipina|filipino|philippines",
        "teenxy|search/sri%20lankan": r"sri\s?lankan|sri\s?lanka",
        "teenxy|search/kazakh": r"kazakh",
        "teenxy|search/ukrainian": r"ukrainian|ukraine",
        "teenxy|search/belarusian": r"belarusian|belarus",
        "teenxy|search/slovak": r"slovak",
        "teenxy|search/hungarian": r"hungarian|hungary",
        "teenxy|search/romanian": r"romanian|romania",
        "teenxy|search/turkish": r"turkish|turkey|\bturk\b",
        "teenxy|search/french": r"french|france",
        "teenxy|search/german": r"german|germany",
        "teenxy|search/italian": r"italian|italy",
        "teenxy|search/spanish": r"spanish|spain",
        "teenxy|search/dutch": r"dutch|netherlands|holland|amsterdam",
        "teenxy|search/swedish": r"swedish|sweden",
        "teenxy|search/danish": r"danish|denmark",
        "teenxy|search/irish": r"irish|ireland",
        "teenxy|search/canadian": r"canadian|canada",
        "teenxy|search/mexican": r"mexican|mexico",
        "teenxy|search/argentina": r"argentina|argentinian",
        "teenxy|search/colombian": r"colombian|colombia",
        "teenxy|search/venezuelan": r"venezuelan|venezuela",
        "teenxy|search/cuban": r"cuban|cuba",
        "teenxy|search/puerto%20rican": r"puerto\s?rican|puerto\s?rico",
        "teenxy|search/australian": r"australian|australia",
        "teenxy|search/south%20african": r"south[\s-]african|south\s?africa",
        "teenxy|search/afghan": r"afghan",
        "teenxy|search/arab": r"arab|muslim",
        "teenxy|search/african": r"african|africa",
        "teenxy|search/european": r"european|europe",
    }
    TEENXY_COLD_MERGE = {
        "teenxy|search/thai": ("thai", r"thai|thailand|[\u0e00-\u0e7f]"),
        "teenxy|search/vietnamese": ("vietnamese", r"vietnam"),
        "teenxy|search/filipina": ("filipina", r"filipin|philippine"),
        "teenxy|search/sri%20lankan": ("sri lankan", r"sri lank"),
        "teenxy|search/kazakh": ("kazakh", r"kazakh"),
        "teenxy|search/belarusian": ("belarusian", r"belarus"),
        "teenxy|search/slovak": ("slovak", r"slovak"),
        "teenxy|search/turkish": ("turkish", r"turkish|\\bturk\\b"),
        "teenxy|search/dutch": ("dutch", r"dutch|netherlands|holland"),
        "teenxy|search/swedish": ("swedish", r"swed"),
        "teenxy|search/danish": ("danish", r"danish|denmark"),
        "teenxy|search/irish": ("irish", r"irish|ireland"),
        "teenxy|search/mexican": ("mexican", r"mexican|mexico"),
        "teenxy|search/venezuelan": ("venezuelan", r"venezuel"),
        "teenxy|search/cuban": ("cuban", r"cuban|\\bcuba\\b"),
        "teenxy|search/puerto%20rican": ("puerto rican", r"puerto ric"),
        "teenxy|search/australian": ("australian", r"australia"),
        "teenxy|search/south%20african": ("south african", r"south africa"),
        "teenxy|search/afghan": ("afghan", r"afghan"),
    }
    TEENXY_MERGE = {
        "teenxy|search/chinese%20beautiful": ["chinese beautiful", "chinese babe", "chinese girl", "chinese cutie", "chinese amateur", "chinese beauty"],
        "teenxy|search/japanese%20beautiful": ["japanese beautiful", "japanese babe", "japanese beauty", "japanese girl", "japanese model", "japanese amateur"],
        "teenxy|search/thai%20beautiful": ["thai beautiful", "thai babe", "thai beauty", "thai girl", "may thai", "thai amateur"],
        "teenxy|search/russian%20beautiful": ["russian beautiful", "russian babe", "russian beauty", "russian girl", "russian model"],
        "teenxy|search/ukrainian%20beautiful": ["ukrainian beautiful", "ukrainian babe", "ukrainian beauty", "ukrainian girl", "ukrainian model", "ukrainian amateur"],
        "teenxy|search/czech%20beautiful": ["czech beautiful", "czech babe", "czech beauty", "czech girl", "czech model", "czech amateur"],
        "teenxy|search/british%20beautiful": ["british beautiful", "british babe", "british beauty", "british girl", "british amateur"],
        "teenxy|search/french%20beautiful": ["french beautiful", "french babe", "french beauty", "french girl", "french model", "french amateur"],
        "teenxy|search/italian%20beautiful": ["italian beautiful", "italian babe", "italian beauty", "italian girl", "italian model", "italian amateur"],
        "teenxy|search/latina%20beautiful": ["latina beautiful", "latina babe", "latina beauty", "latina girl", "latina model", "latina amateur"],
        "teenxy|search/european%20beautiful": ["european beautiful", "european babe", "european beauty", "european girl", "european model", "european amateur"],
        "teenxy|search/vietnamese": ["vietnamese", "vietnam"],
        "teenxy|search/filipina": ["filipina", "philippines", "filipina babe"],
        "teenxy|search/sri%20lankan": ["sri lankan", "sri lankan girl", "sri lankan babe"],
        "teenxy|search/kazakh": ["kazakh", "kazakh girl", "kazakh babe"],
        "teenxy|search/belarusian": ["belarusian", "belarusian girl", "belarusian babe"],
        "teenxy|search/slovak": ["slovak", "slovak girl", "slovak babe"],
        "teenxy|search/turkish": ["turkish", "turk", "turkish girl"],
        "teenxy|search/danish": ["danish", "danish girl", "danish babe"],
        "teenxy|search/afghan": ["afghan", "afghan girl", "afghan babe"],
        "teenxy|search/australian": ["australian", "australia", "australian babe"],
        "teenxy|search/swedish": ["swedish", "swedish babe", "swedish girl"],
        "teenxy|search/irish": ["irish", "irish babe", "irish girl"],
        "teenxy|search/cuban": ["cuban", "cuban babe", "cuban girl"],
        "teenxy|search/dutch": ["dutch", "amsterdam", "dutch girl"],
        "teenxy|search/venezuelan": ["venezuelan", "venezuelan babe", "venezuelan girl"],
        "teenxy|search/puerto%20rican": ["puerto rican", "puerto rican babe", "puerto rican girl"],
        "teenxy|search/south%20african": ["south african", "south african babe", "south african girl"],
        "teenxy|search/mexican": ["mexican", "mexico", "mexican babe"],
        "teenxy|search/colombian": ["colombian", "colombia", "colombian babe"],
        "teenxy|search/arab": ["arab", "arabic", "muslim", "arab babe"],
        "teenxy|search/african": ["african", "africa", "african babe"],
        "teenxy|search/european": ["european", "europe", "european babe"],
        "teenxy|search/hungarian": ["hungarian", "hungarian babe", "hungarian girl"],
        "teenxy|search/romanian": ["romanian", "romanian babe", "romanian girl"],
        "teenxy|search/canadian": ["canadian", "canadian babe", "canadian girl"],
        "teenxy|search/argentina": ["argentina", "argentina babe", "argentinian"],
        "teenxy|search/korean": ["korean", "korean babe", "korean girl", "korea"],
    }
    SC_MIRRORS = ["https://xlivesex.com", "https://zh.xlivesex.com", "https://zh.stripchats.io",
                  "https://stripchats.io", "https://zh.stripol.com", "https://stripchat.global",
                  "https://stripchat.cam", "https://stripchat.com"]
    SC_KEY_MAP = {
        "Zokee2OhPh9kugh4": "Quean4cai9boJa5a", "Zeechoej4aleeshi": "ubahjae7goPoodi6",
        "Ook7quaiNgiyuhai": "EQueeGh2kaewa3ch", "Fq6m2TO2ZeBkRPm9": "xb6di1NF9EFXHUwb",
        "GrRncsoByZmsiT6L": "NigHYyOD9l4rvAEb", "1Dzcc6OjP73LKbtI": "Y64UVwX5RrIWnOLp",
        "N2oLovTIXb0o28Uj": "ABE7Sj8jh3oPM2ae", "NTK9aqcLmNFMWrpQ": "tOcYOap4Ty1l9Jzb",
        "7uUnbD0jMCB9GH32": "lzCQ6QBTnLpB0zMF", "Ohi7eTRBpkAuML0l": "kExe29N2sLFrHGqu",
        "OLzu7QlySkG2fVRn": "CsovScFH9VirSJ4Z",
    }
    _sess = None
    _cache = {}
    def getName(self):
        return "鲍鱼tv4.0"
    def init(self, extend=""):
        if getattr(Spider, "_warmed", False):
            return
        Spider._warmed = True
        def _warm():
            try:
                self._session(); self._groups()
                _preset = self._preset()
                _home = (_preset.get("home") or [])
                _nikia = ((_preset.get("groups") or {}).get("nikia|recommend") or [])
                _vids = [{"vod_id": i[0], "vod_name": i[1], "vod_pic": i[2], "vod_remarks": i[3]} for i in list(_home)]
                if _vids:
                    self._shrink_list(_vids, prio=0)
                self._load_poster_bundle()
                import threading as _t
                _t.Event().wait(8)
                self._home_list(); self._prefetch_top()
            except Exception:
                pass
        try:
            import threading
            threading.Thread(target=_warm, daemon=True).start()
        except Exception:
            pass
    def getDependence(self):
        return []
    def isVideoFormat(self, url):
        return bool(re.search(r"\.(mp4|m3u8)(\?|$)", url or "", re.I))
    def manualVideoCheck(self):
        return False
    def destroy(self):
        pass
    def _session(self, new=False):
        import requests
        if new:
            sess = requests.Session()
            try:
                from requests.adapters import HTTPAdapter
                sess.mount("https://", HTTPAdapter(pool_connections=64, pool_maxsize=64, max_retries=0))
                sess.mount("http://", HTTPAdapter(pool_connections=64, pool_maxsize=64, max_retries=0))
            except Exception:
                pass
            return sess
        if Spider._sess is None:
            Spider._sess = self._session(new=True)
        return Spider._sess
    def _cache_put(self, key, val):
        Spider._cache[key] = (time.time(), val)
        if len(Spider._cache) > 520:
            for k in list(Spider._cache)[:120]:
                Spider._cache.pop(k, None)
    def _cached(self, key, ttl, fn):
        hit = Spider._cache.get(key)
        if hit and time.time() - hit[0] < ttl:
            return hit[1]
        val = fn()
        if val:
            self._cache_put(key, val)
        return val
    _pic_cache = {}
    _HOME_PIC_B64 = {'https://icdn05.teenxy.com/47973/2398621_1.jpg': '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', 'https://ptx.cdntrex.com/contents/videos_screenshots/1911000/1911532/preview.jpg': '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', 'https://icdn04.teenxy.com/16000/16443/preview_360p.mp4.jpg': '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', 'https://icdn04.teenxy.com/14000/14599/preview_360p.mp4.jpg': '/9j/4AAQSkZJRgABAQAAAQABAAD/2wBDAAoHCAkIBgoJCAkMCwoMDxoRDw4ODx8WGBMaJSEnJiQhJCMpLjsyKSw4LCMkM0Y0OD0/QkNCKDFITUhATTtBQj//2wBDAQsMDA8NDx4RER4/KiQqPz8/Pz8/Pz8/Pz8/Pz8/Pz8/Pz8/Pz8/Pz8/Pz8/Pz8/Pz8/Pz8/Pz8/Pz8/Pz8/Pz//wgARCAD3AbgDASIAAhEBAxEB/8QAGwAAAgMBAQEAAAAAAAAAAAAAAgMABAUBBgf/xAAYAQEBAQEBAAAAAAAAAAAAAAAAAQIDBP/aAAwDAQACEAMQAAABnWEJVZ4BZ6dj2KM1nVbUskhJISSEkhzI18OxdC9R1IJr1limqzctizS/maeWsSxK7mtm6OdNICmuzgrxZLMvE38GSwh6CwYMVnOwQ5ThXD4i+winOw9MQ9ueTssb2dGdHhpXsrVjskWSQkkJJDmHuY9lahdzqcti9YNbAlyi5E0snWyGudboY0tyl463hHRPMK1sbWLBqYV+QhqLCB5gxWSQS9Dged4AXCSnOw9QDO3OdNEjPttEYEWlzZwderUGSlOdJOQ7OQmTqZaUqN6joxTV6wa2LlzBIE1M/QDO0WsX1PLsNO0maq6VKmm55b0uHrKGLZqVzBiMU0A2gxS52CXLYgiQggdcKPhuGvqNNRnR6NkS2sNdUNL3KhVo9odLgVllpdXo0qzQ6N6hTlsDWOgxZmAa41a1mvjqN6no8u+bafmD6TeJZQcZz2AfTCGqcEBgNapoXO8VbVNQR7FTBWlqVIvpe86yfedJzvEGrap0ZLNGEoh3VdsbVauMnp6WemPotbqNoX8/WbAGOsQDAzAYuNUTHHZOnk3OPZtOpetSHOyNCju3OAzk6YRepakqQcyaQbeoqN6VTsdqpLnDMZoRKMuwvTsuIQkQeinKN2gManWsq80F1SIRRww1y7VPRmgKldHZ+hm3NqSawPO8rM2Mrf5deZ9iny717givMnWr2PdR2mfP7PbK41PbxN8+X6tiaIoUo9KHO96DDgEZKXGcFRkLvU93yaS2RAMEDN080fpYulZaBI6goWjN06F3NVJpVnT9PE0rNbO0MrWb8ndYXJKzN3J2eXaDD5dQVYWqFWJVZ0CHxBVXzt/z++dhskrSDspTnTsnTnZDvR6dnIdkgZqLfJrEmGPRTmZpefLTsYq2ZhWS63JM380hKwkrO33crQs18zSztYtkB6wuQmrQvqef0lYTaFrdRWw+s8r0L9EYSHK7B38LXO+QNUZ3sDGQCMgvrOi+O4LLsJBgXRLfMzWYQEuTvlvS+asqdjKF/o9DO/JUveEvk7WjRua4dqy2ruZfTWzdHM3i6a2awBEjn3uLWHPtfYlbLUKisdWtA0NDNsZ2lYNHH00lVguQI1xV7YXQF2E7Id7yJ2c6cnIcIe6wRgZ1bFQHnPR+csqen8x62a0awqx1bdS1G84VZmF7BbPkNBgbxqZenmazcMX3PV8Ph6q7WSWLLqB13aB1OwKzH1unGparBW4+pc5d68069z5q/apnodX59vax6Pk7ciLYI5ZhTC+K0Jbh5vs4hMRyLKQUH53axrKvtPLenztLOJz12apIRz6JFwkGjpV6MztFms5lm4pEdPuOil2RKjFcVrqj6UNnJ1jg95189WXvR53idYjn6LVZ1SNUqWZY3Pt1bn3FzNvXDer7YcGHZxQUVDCAkBq4EEtnBNW9Xpe1lauN8qWamenL2SG+e32tYzsn14X6nbKUGrU1fbmsTRGu5JCEHL1c2Um1rKzM2g6cse36A9YiLXn87p9IcdmW6L0HF2MihtU/Ra57LFdZsEBB8gV1YJBlSRlCQ2GQ3pR7YVnaUWQWqw1ypGOqrLit8Qt1LK2OznPqTEkXqDLaZJMRNObVIvSq1GULFKtBKmjLFMzUsY53Ov50V21Di89HtQwuZOgFlD1eRoXlbgHcnYrPC5xVBSbAouR4uaGkK0AVnbFCqabxJKQd5XJOHSDiNfTaXHVnIpF+rLG0nGjm2LBkdIJoyqhZoOrXLOdaKdo2xlQSyW0KHJTTrVLaU2XGDeZRNw1N1z4u0xmk94ne8lMX2FaWIYArHn0MAC01cAjLmRZolTfK3kI5H2hTVqgup4ts6jEs5t0irayrpaoPemQzezFrPrdNMFdsHvHLWG7XFszTTWbkoTeYi/YqppMsquZLB6XCARAQoQCUdi4ZHZM2SS3hyQefJZ1kmdMbJKwJBSpGoUhwpE6yQpMkLjZGSTJbVbIW7UmsO5JYNGQwZIo05Er+ikTddJK7klcGQWchJIB2Q5JD/8QAKhAAAgECBQQCAgMBAQAAAAAAAQIAAxEEEBIxMhMgIUEiMBQzI0BCBUP/2gAIAQEAAQUCtLQiEeFWASnPdPj9Vf8AdP8ATQZNKnKjyaNvlhB8B3GYsfBeU9vwTbL36PY37JbIiAZJPdHb6nN6k/0YMjKnKjybZt4Zh/1gy8vLiXE1CFhK5UonKe34Jtl77W/Zl7MGSz3QP1vfqQ88zKnKlybZ+UVCxVdM1TeMGMdmFVnaIxsTDE5T2/BNsvY7X5+sjBkuVE+fqrNqqHf/ANJ7hlTlT5Hi3KmmsmyzzGMoEXtMXR8tE2hib+vb8V2yO4h7N6sY2DV51TOq0RtQyp7jb6a9uoYeU9wypyTkeKpreq+gYZfDCMggBEp1AwqC6VBZkyMSevdTZdsjuIc3ay0xYZaRLDtQ+UaXl++4le2sw8od4ZU5Jy9D4Lc1K4siXhyDWanUuMWLVEhhiT17qbDbMQ5j5v2nsBgcidYzqG/WM65nWadVp1GmszUYI0/1DvDKnJd/Vc/DAJ5rVdBSpd2NoCDDups2NEp7GGJt691IOwZtxpj4f0GYLOqs1rNaxGBjQ8oYIZU5LuONbyMH4quLxaaqtS5NNpUWL5qYzikMMXjPbwdg2yqcFdtOt/6FfgDnhY0PKNBDKnMbrs4+OH/efJqN4tDYGtEexxa3VIYYq/HTOmbshMtLSxmky2dTgnDMdvvvcfGml4lJWXoLKaBY0PKNBDH5jdB4aJ4rYgEoj1LmD+SVToSk2pgNdMQz3F+vxLDMdvsQAmdMzScxGJtSNqlys6kptqZo3IQwRo3mpToKkvKhieSr6lYgSvVJn/NscPi0BXokGjeVqZRzKYvUOwHj+md18lfEvDH8EGDLau2zGUvEaPyEMEaXtiLx3tOm1QlLUwnhkEanKGqmytqUppigMK7jpNKI+Tfbb6GPmg3m+RMqGBhAY9VgzMZ12M6nnDNqjx+QhgjQ/tA+OkS2REtLS0Bmq60zY4tT1WlHieX3jtbembENLwmVDee12qcn4jaYPk8qH+QZmU1LYiA5mWmmEZjesf4GlPwn+vvHa/KXtOpC1wIInGpybireNQmFI1PKnIZnamoVGgghhgglXxL5v+g7xB8dImkTTLSxnmec7y47R21qtqnVjVbzWYtWdQwYi0w1bWanIi4C+NJmDFnePyHY3iGLkYxOoQSrGimCWvTXy5gNk+q0tLZjtxP7s0o1Xn4eIjKynA86nL1lhubx+QzUjrO0XzBLwmHIGNHmiyCJAtq78f6A7cT+6IrO9DBpTF4I6JUVcGKT1lKt6XLCc3jbjbJQdZJum/rVC/m8HmKLRtj5OIqWCG4pmVVtVPKWgpOYaTiaTLH+hif3T/nUwKJMJgaLqyNiKuFUw03pmYTnUj7jjALC4vZ3ipaNtzQfKWsQMqh8X815RPlT5qi6UqLVHrjpksb0MSUlHFBjlYTSJ00nSSdFJ0Kc6CTop9GJ/bMH8cGTLymmmX7GQMKuEZZhwRUqbNuvFRDNMCgS8Y2lpbVl1PlfxVa5mI4o3ylNo1QwpePhtUOEZYzFGwuMMHn6DPfYSIWExBvVHkkaVlH9svA0vLy8vk1MMGw7ArNJtptLZERT5X4y94PM6dqtRrZGYjhRQsxBUgyrd6OHrknVYmoLVwHFE6Xwz6qPbfNt4Z5hEIhtKi/Oiv8AO3ljNWk6rg5AwGaYSRNU1QHIr2WlQQNqEEvYMbmGLh2xBpUUorXN6oitY1l0VNV0ZzrBlvnhRpo37tpqj7xjaazCxzI80x/L/to0Sr04GDditPDB10y8DQNLzeaZYy0K3nB4srX0ZUaBqMqhVrsERr3B8RPkreA7XKtKY1OPAHcTGcSofOsRmvnaWjRB8zzaNGgNpSqa+wNLhg6lTAYGgaBpqmqapXlNrgGCLRQ1QumXyxFS9W4yEU+cSpM6RhUhsJRGnJTmYTYs0N6hZ9ctlaLTmlZ01jUQYlLTUdvJeesl3D9gMBDCohQ5XgMvnUOpk6S09iDAYjzWpyxOlqmYnNNJEpDXUprpXITfIx9rap6OdNe4woGiooHTEam0ppXdmw+JvTo4ixBU5AwEMKtPQcrwGXjtYWJgSCnOJvA0IDR1qKfIjC/YraTVoa6iAUilVTAchB5F4xl9UvkcQxgNR5h6RteaoTL9t5eXl4tZ1n5DmDovKydOBoIDAbirT0HO8HmAS0tGXUu2QMDRqcKzRNJhDAK15RbyVAi0lv0ZZ1msRGuTAuRUNGpRMEyynTVZfIwn6lRmgpAQKsNNbGgIyvTiteLNw6aGjOBASxWLkYDKg1dgaMocdN7qtsqlAGDekdSarMh+Cm8IvLTaas75Xl5eXhM1QHttApJWmFhMvNUDS+VVNBU3AaXUh8M0/GIlrZKcjkDGzEE3ggBmlo+EZqlOiFGhbjSJeXl5aaewnsvNz0EVGqBSrBgDmFvNgTCcxLwGHyB8KmVM2JAIqrbIG0By0sYKLzotDQqXZ616dYmaq0as6EYijpRtUDS95bM2gA7TfLoNOhPxxPx1n46RaSIXQMpwVMxcMlMdGCmIEGV4Ye28vKovKZ1KtpaXlQzpOYMNUMXDAQIoytNMxTCnh6VZ+jrCw1ZVN1p1WpvhjiCbGKLdjZXvneXy/8QAIBEAAgIDAAIDAQAAAAAAAAAAAREAAhAgMBJAAyExQf/aAAgBAwEBPwHkdh6x1AcWF6h0rofSWDpSDJ9Nw6UyciKKKKKKLtQZOTB3G3xjYwdxrUM5GluwrPGLJx8Y+nq1AXD1roRCFDKhmALW5/kqcKKEcqaqGrlarW1lgZPOmPL7n7otb1c8ZUZPBRRQBQzxMBIjfFQBZah2AgG66OfvJ9nGI55R8HkcnH1//8QAHREAAgIDAQEBAAAAAAAAAAAAAREAMAIQIEAxEv/aAAgBAgEBPwGkewdExx+kw7Hoyh2PviUXOXHzRjjjj047sz0IbBTn0PAeSexc5+tgbzPREFp4ccEJUfOImVomXQKhyfOIejdlpVYmOHYpcehHE4qXWT71eoooqz6P/8QAMBAAAQIEBAYBAwQDAQAAAAAAAQARAhAhMRIgMGEiMkBBUXGBA1CRM0JioRMjcsH/2gAIAQEABj8C6M/Yx0h1Rlurq6NdaHpC4bUoFUuqqivVcxXMVfoB1+yaG6rLeWMdF6nQFcpXKVXqcMCee4kQei3nZW17qmkSsI7ppn0h7XF0Ow6K6vq4iq2XCqosvlMoT8ZxoHoqyurqmnENpOqJpD0gM40Chwrl6Q6fxJpwrCoYvGuUOiM6aVVCuEkFNFWRw9kCVum+xHSZVrFLEVimwUY74lC8NNligLyJ/aZD7C2gDvN4/wAIiEKsrI+CmiCcWVLog3Mj1+LTA0WMsX7WmPsJkMtO2oZDrjkPRxes11dXlZW1SJ3yEI5D0cQ2QkNSytoHJwQRFfpFNECDuijpQjT3nFt05kIYQ5KePji/qbRwghYvpn4KqNJ1wh0STJkxzBj3mT5QlcflUhVYVY9CZH6neKmZiuCiaMNoeVdhLhW6aK6bKE0gfCsw8rCJcMSwxsDOysuULlC5QuVcqtpQP7m5vlY1TwVHhVDZHVfwF/5PELLFCt1uFhGQISYrDb1KkwIy46JvKEI7UkH0nvnYo+JmIWOXDCHKY3Enh5gsMYaZVUNugKg/6m6ploq67zDUh7lNAPlEzpymy3Rk6956fjSh95K2KcZarbSbsZ0nWgF0woFundxNjkGjvow+8tFvlYrbVBPL4XCAryiB7KmSneWFYjosMvErS5kC9BnrlYrbRa5NzkZ6K4V0SMphevZRErhQGhsmGR89kyuuFimH0/7X6T+iuKD+0xyMVTl0mM91wlPmxw8qsVfPtlePVpEVWI/CrFET/IoEF4TkYr+OjvkquHJaTGTmqf6ZbZVCqqZKrhTxt+deyrVcqsuEsvImxqFt2Oi4vlpQqtJvDQyYqIT5VbpPJz44LJ5MbLgj4Vd9BxnoFyrHiEPlXKqFbWYXTx1Ik41m7HSoCqsFzBUD/K/1/SceURHBEIx2AVxD6UJ/yRRVqgYOImwFSuKEwnwc9s9wuZcxVyu/5TwpiSrxLhJ1wctAq0VSSqDJGXq1FAIvUMSpPFAWKEQgxYuaKKLW/8QAKBAAAgICAgEEAQUBAQAAAAAAAAERMRAhQVFhIHGBkaEwscHw8dHh/9oACAEBAAE/IY9EesOtgjLkl5X9OHwI4Y7lC+LFuKpacDeyxivQ8JJ9YuMyvLCFscnGHGipGzUiJYuNhp/TufY6Y7lC2d+SvOCxFbBHYk7Qk7R5EPrD6R0QsoYOGccVOWFQ88Y3AqEOBTFxscH6bsYfJYOhXnfkLMfm0REmt4Ei5QUl2hK40dEMg+SR/IM7N9jO2O5vFxnU5YoO8K8cexoJaEoKIpiw3si/ToZHGhthzI49DeUYrh/7gg3CE5D50hxknAjcCktXJbEy4uCPV4oWwsTXwIZsmbIa+CaP2CInSJAhvY5ef0ipqc8ry3lWBrU9Lkh9TLa32IggQLX8LEJO2QwkmkVHWC3hGpSJ6BT0PeuDeOxI0mtiTwEBpdYkb2RhTVkCE36pXY1cB2Uc/QnGN5Riqe2yCtaxFqQho6c5T+k2QqPbp4+pTCrwVSn0Tsp6Cb3gTE9C9Dgbwc4LtFuSKLC+4fcMjbyH2DychlYlWN5WIuWhC8TcfQy9NX0XS7XBL2gSzGskfmRq+d6AvwVSgrl2UHh4CBMIQhDw6G9iZImJiJwlkJtPGZLlkouUxtyyQn9h5OQaFUm/Eu6hwbH52I4fRkffSLCqPQXAqlRTLvAzjA0IMSELDw6Y3sWESJkkm2E2Nj5FYUzKDZRagiK90BNBFzCsMCW68ogdJXI9L4PGuC4zyQbaTFAcoiIgTol0eIclMTRQ0+iNCB+BhYph4dDCeEJ4nDm5I8B1bWxy0M3irEUKejjGrSb+BHQecTHtSY0qI9jQixumiRfATeMIe3KgWG1EQ8YlF5IhJG0vt+qWT4JJNdEdEeBek8OhvBWLC1CykFA1Tsb0qhtfA9j4xbXCuacK2L0197gcFoXL0JUPK1JGlao2In4fBLi0/gSlOW220REN5UNGiWofQoilkrMDwzIlIIxBGdmzZs3jgVYeHyPuK0CJKIDzkDHBJbhie+mLTGgoVzKdcIx8hdLHwBwH7YY5ItGcjYhqEgiVdnyXM8MU9vTlEh1FSqsN10isdvOuj49EYggjKRP0OiJyQITgQlsnWKdDMk9E5chIQTTcj7YVFShbDaJZnpWKOtmhBuGo8ECEn5A1Il2NPGC7PtmyPn0yST60iBcMY6L8XpJsSlhpaCrYsyEMcKEKIKDFZU1tqz6G4WBbxY2ZOCEnRI0BjZ1EnMQSe/hEkk/pSJifoMdMsE9k0sUCgGliSh8A+wrjgYiwTQqhnOKFcvbfY+KQIIIIoFgNpYqxsfaAlCSFuTUyzwHuHgxM+ER44k32J8P6InkQo7IwsEzjDp48TzYxtM2ByTTZE3sdmQJkcg+wbMxqKrHJqN29JGiENLE2JZG9DmxTyTqOix7pYSEPCZEPBJJOJxBGIwj0+hr6Tgkb1hwQQIfkUhoU/lR4mUkH4WQWLihshRYa2MdWXgSWzmUxMJxjWUdBJ9kYamQXsy7zrOzeV6ZJwvQdDG8rjTJC5H5aD4Do99RIfGYf9JGWZe47jvZLG3K4qMdvpHWdWxqEjvgm1ZutCYvwY1QIxRt4EIOJ6dtjrhCCPZwHgembJ8yIh/GOUC9D/AIrT+iGvVHoQh0MeQ4C3QfSQtaxws0bRPYkITXkStvPp0PUlx08WlMFQposPyN1G/Q0KdSsjQhG9lEeBbEhxh4i4Iw3blfeWnNEAi33EuWhYmJnHIlucEvp0yfvDfDxCJuH0eF9DZf0H+cNpPoj/wBQ/wDac4Qh0MZfiXYT+WF7ELn/AIwRogc0pH2OIX95DmmN5WDcVECYfh5mghEV4CXShDghjrY1nyP3GkJ1wY6hgwJrY0CHZY8kDVwIU+deR5yftCU7F72HUxrAlF+6KGhK59bweghCgbUYXYFMaEaE5QKqChyIn0Bxsmmbdm9ZkHDvZqDgdE18WK0ojfRocCRtX3g0aCHhcCRhal0ObWmPZk/+ABOqs5w2T3E9hnQxrjQzcTHb+4iSnDGORl6ITtbQ2DgKcSikEk52iHYxs1KJcCkO7Ed4JWH0IYVg0+pb2TGwxCXeza4wCKKWNJjONmzRAxFtESzk8RzG+CTyLjQfsl0DtrYpPTcYRbGyI7268CjyIAS2OCiOm9hCRMkkflDnbdCDUrCiFOBgbectN6XG5U01txdCOWVlODyEwEHP2Fm6OrEeCIkKSGiJwWSQra9cjFtmpnaCwuCkjWHDrT6Hn9iJkaYmMmRPqR011BvUQ6Irbk0F1ksfnwOVX0fAxRzXIQtsCF0JEYQISKe7gPBfZtog37DHnVkDeuvocmLgBnempk+lEeChu9WWloSNo90t2FV3wT5kKju2jEmfAxGh4CWjlfJSzdyiGkbwmSI5EfV8MsKZHZ495YzjCEIENE6eBlfkK6HwTejZItTEvkndqyCDXUU3GjJJFguKmTq3pkiYsFCSdFAK1R7FXsOiZXZHjakBGmk9qS9xUETDE2JjCTSQsxsBPrdDXwbiEpELeFl4KeRDKN0QtXAns4QlLQS6ESrC2yOHvgY2NjHg82LQa9xtpvkg/QmD76WiQl+Qk0n4cjAhp9CeIiIKaY+bZuehMkQhzGZtk6tihpgIRHh+xJ2JeGNeRyczTEmumJ+IEzcjpTbcdMVNSS1oQUEMZQ4FoXbDtfTWh8K8YV+RxpiKsGqoeQbGP0E8f3JEjXXMUidLryPvwnQh8jEAvUtMdOttTJESKIlmJ6PEUGIi4UzbQ7xAKajYQ1P0FDY8LZPNPLFJoSuGxZL0PQEi4gcqh9h/wASunwL2JGlvQi4xXEcz/DISE+glTaUoYbGwJk5ggjQiSm07ZdZFGAxGjJ0sY2DXkQtdMYt2g6J7YJQh39E8iF0PA2UZC4n5E8JwOXsSpvIJ0YIIC2f+V7Go9NPfghODk93FmYhieTFcD+DWoCjZnibe2Nxg27bwZZfoRTnEEYRpI27DQM6GkR00N+cIWtDuHBabEqdriNoTsuTtirEzeTrBvZCJD4GJ4fhk05Q/tg3YyfkIdBpEssV8QTTY35ZBhKs8m9G9ig6OB6xJhsbGNrTLUiXY0JbThEfhx2TllYZEOCSiWRkZoLDixNWM+5a9xMg9gwqdKxINY2Jne+D+WGatNENJPAbZRDiXPsf1NqeCZfgpj5GoQ0R1AvurCUr9iPFm8JC9iTRDXmSI7wnJI6I0iZw57IGNs7C8vxOz6DtPtJ4Q035GJQn0f9LHhMp9sU6cCVsV4KoYbBIjKFCA+8aboZFPRJExZnXuhTol7bPxe6K1IHI95pT0NHLIdJJr2AlYWe27ZLaPgtio3xtCirNEk2vHR4x6bw9lZaIZQySxez//2gAMAwEAAgADAAAAEEAlXCgAAAKeRNm/bC6ZKM8kkNA+/ikcFfwAAAKSkmo2C9PFw29nhrgs/kY5jYDCDCLwukh8zzTxQg29mF3yg9qtAGttvgoEEtR4nnan93Xzwg2OznEs8MXnXwgFNNZwE+YzZvEs7sNBABqi0+0rXqnI74ZtLk3WVRmbz+9TPJil8y3Tnsxq06aXxnR/JOZU08yvgn5606SouuHKwyditrqBHWD19x32gngFz9UWMDF7w6/CaQmSMZ2nLNBSfRsNIwuxwIyEozzgwZa5KtGpTfZcParkAZ5KpLQNJosQrDFPDCoRJ17h8VfopH9vtJL5PNVT9gdvUw8qezjjw31eZPqG0AESw7u5T8WyVpqlEcnncwhY/kDBZnI6TmjFIW2JZQHzmw0qgCmLUTUUKIYcrF4tycBMcx1UXmhrsv4PnQXXfHYfn343vwHXPHHgvvooA//EAB4RAQEBAAMBAAMBAAAAAAAAAAEAERAhMSAwQVFh/9oACAEDAQE/EPxePodfD+F5PrxPH74ftAJBtH48s/B4mOBrB/Ik/LeEs4y1Zl4mOPUMOGHUfZ8PDyPcoSG8THAyLMsT2cDbFmzZsfO8NsxNhPkxE9wdRJSz9R0ZdGPXy/b8Elnzgk94OPbI43j8OcvDyfJ846CAOiYbMcDz8bZZt/WT+rZbKJeOMlM62yzJujWODeG23jfpjrZPAMk8WMQDCXlOrtxZSdQpmHGtra2vyfeAssJgDGN7vzkyXeJ2QbdCZ9s5yPjxx1gnYkjq6mYnBMi0j+rR5C+TP0ag2YPFrOpDuQgRI6juSzOMnud27bRkv2y3Xh+FYCPlC/xH+zDnDLbDyJM8SfZxm3eFiyeEtyHbLLQgf2/VJn+LZKv1rCtWAbocEcPL7HkolPJMez9//8QAHREAAwEAAwEBAQAAAAAAAAAAAAERECAhMTBBUf/aAAgBAgEBPxAglj95F7yf1/NfIvRcIjZlJid+dLn5xQvRa8WEIfv7JlylKL0W+RsXAX0WMTMXYXoh53R6xqdHrgu3eMJiiii6TguyarBMXohjEoivF/R+0fY9XJSl+B9CcEL3GOnyeofyuLFjqilF7klRuvshBIf0vEUciFTGqQYvco5lKISrGJDTFsIQmPEPEUWKGJHiCjZusb4T7EP0bExPYTXpsZ3lGhyzVlB5liFi85wS13Q017nuXjHoZaKlxMXJuDZlIbbITIY0DZckh4i3UTEXFjyI3eVZd9ya8RRbCbOFa3yQ+hPIRlCbMC5RE1uSGIYkiLixc//EACgQAQACAgEDBAICAwEAAAAAAAEAESExQVFhcRCBkaGxwdHhIDDw8f/aAAgBAQABPxA6SHSfEAMBLsHMurEM6mC8Ryf7AYseoT8c+5BfptTln3fQ/FH8kWKkSg02wYmkIx16TiWlNvR5Tj5mM/S9HXpiBAblXCZQxbjMOrmDsME88IcQJgpRGN/1LRALRuqYqj96G36Szf0CqPwRfNFh/NlOrqdL+ZR/dP7NH+6gjR7yh+6Vc/NAEjXWDPx6H5Jon1PR16euHMDDAzEgS0ZTKCCV5wQlR5TMll2/1Mer14LnER0HeZP0+ZvPsRUfM/DPsTiZWqOUYIZgvAIkPjDAQ9438kXqgusBhxirJ1ToyRmT8xR/dGK033g+kdpx8zR5n0PR16eR9LhghMQOm98dARMWKrZn5PQYq9HrM7g4/wBLFc1us6RDo1LbnHEpYMejj6B15pn7JzOsO4aOeHiE5i6ozDPuXY4gBV3udRgHXxAUwPWEucKmu8HpNWC4yWJlDD5gwO8NHx/gaYINMGY6mjkfdCVmWoGQO0FCMw4gntAqF0Zi+grDfMMP9ShNKZqH6QZw1BUcXOMMF8ky9sUqnK7SqRTo4OrBaSpa5MWiohU3EE2CHJcUEC31riHr0lS1Vaxnfp4xvN2VlD5UHzTF8RI6ggYzaaGG4DN5YHeK+9tYTShZ0gGPggcgnFMujBUFXoCC+sOwIbIPQFy/W5Z1iWx8xLIe8XGLWan4opNeif4cGU10nUcX9E5asV9x5IQLeYSoDqNxZmymH+cNRyU8n8w02ncrvCWih09RyeubsMeU+1NHuQ4eJUYZE7TrMArxEorfB3legLhFiDiLUWLlMsQcMpKUobQuZDgFncYjlG8yP5/M3nyRHP5iK1uL6TdNCYeo8SYyzPiUTkStCECnVMVYBBYu5K2inQmXtCaqm86ikCax5jrwVevaUg0L4czZc5D7JomJN4KSG0+9PtQY+Ix9d3gYZYu0LD3mVFiaMWIo5ceczJmh6gcIWcYZk6SLGkHwlzkpmF+IpGCHB9A3NaavMyHiC04wwNliiHFwKQCMREqWUS4W60Mur3ViVKBN4JVlrL9qlwEVo+KiUK8o8RTFV1lZz78q+aavEY/4ZNph70CCNE4DIJymsHMUWOWT5izBi7wjvQ7p5QXpN4vMaL1jNHrNfaYiaE4MylZm+Yt3hAaxLyC7jpct8MzsqbNhigqZkm4LaLMSoyehz0gklIGLKm7X0cjG0i3T19LaHzrFuY1DVVrA6lAbcN5hQJxGZTn6VFoo9pe2lhYfiNXTrpB8KWHSCHPoG5p6PKPLzM0GLM6kH0CuoX1xGrF2yQ4cFVxWyr3NXxMfNHiaY9Jg5mThs9oTMDYmIKkS6EqdvVXxVMfCKIoU6QqKbZT/AAwaVCFz177qupv2aB1alImHzCQHKH6hZ4QSawRm2kOzAJ7mQ3K7w1BesF6wgQBUo/8AkpmQ+04Poj/TSoG5p6aRY8pm+YrYyCPeHTgdpMMMGLMQbGpW+7OIvFG5IAGXylSMNRb8SqWgzOdPSKKqUAbYRei1FnYEWgUHA1DPoKs5fEY8WKIBdse0tgRBcLEXDFpeyKr4YbJFhE43hJkjOMc68fEYKqs90tKEvR6M1x8Sg9G52gFlTd1foIqeUO6UjxMzsLgdERMcpXI9Ey9ImsYsR8hCQMXC4C5yQcQxGYOZaS5i24YfCwAiYZQ/UdoIpqpr7T7c1+itk0gaEx8w0RSSwMug5ipXpGpa2wTRyaGIMHsZTg9oceUB2Y/DDYASlP3xAGB2j5e3RgQ6dBp7VMMAAcNt5/ee/osScEt4gguMXB6kFEUQB0gHSUSkCuIdkYT0jA95Stwkr0dRm6Jg8wHEySsqF9sAMS+PMwEXls1N0pAcSwYwqF4MuekURaixF880+JlOyaQgq8vEdsFIrbCWB3OZbAMS9JUU0zMx5l2iFUazHR5nKsKP07zNnF6mHrFcMLk+c+80lEZ4NahWMQTpLOkEgJSUgkuGpVxKNxzzEXcOtYAd4amno3wxy/WC90obqb1cuYYYyQyHSV9+DOJwDNblWxjVvocMrzNfia+ibxm3WZzAhGHSIuWJFBqZhG0VilGk0HESBd9IWYhowiJSQS7LibTBB1Lgb7oIWcQggbg1xLGUShlEqpmK1CvEYZbFBxHUUUl8sqtAlgRS/cdXKWF8w27SzwJ9qAQaMJjyEqTmLBAWrNxfFMiGJ3HO4TAKd0/qBW5z5ZULN7mSjmCGXMAYiCJNsyLfB1jEpBxcWT1MONm2ANoCID5GZl4+GdKnvAcH3gevkQLSniVcPwsw/gzk+2XEmzjqr7jBn90SMCUgxRLz6CwsfxRC+GKOhcEFZUKzlUxskxNQ1cuBpuUqVRdz70qUo1xzF1LsmhPsSx4pxHbETLkh1SsoCUGJczH6QAjC/EzJaVVMwhh1uLnmoKwKGnpB4yqSZgeZfbIg6tS8vLLF0LgWGYJBAQTtDLiWegimty7zLvB8EU2nsn9NiG4RwYsMZGeIfc9BaC6zEEegPlxLMQ7I/mPzjaF9zHDwn2pyiEwzHMQeCOV7iP4oRUhzNjg+4H9zNXMVHCsw0J4wQpHSZY5louau8RFIqUFrCSBa03vt8S8HpAvqTAdBj3iaDbB7sp5IDUO6DAstiUg9YME7yzvPKW6xXrNvTaD6CmJj9FgCaLmAIAvD4Dn3lJwOAwfEvTotIzHh2Si0qc6eOXvKBdcIwxvRxHGTuZtxG54jxjx8xnsw1BAPLd7xtGoD7JelyPT3gcZcHgiVBgFp6Y8xKtcJpjbiF+OqYlnvAsrHgPwIMBQvhmCbRZk6TkuIGq/EUwHHZPaATeOYKGNeQv4g4qHTZmB2M7Fz/wBbEGF5UoXX1LqsSyssKXCT3ICsUc/Uz/xDcI/UOPDMYDD+LaGdo92GU3HvGYghauDvFS03wsHwjhb2CyWG/vX/ACRUyLbfgYRV4osYsPMr7MSoGWElBvK6SkBOgYP494gu+oS18YIR31yu4dEHOxlKKt0zY9YgHXMcnUmWZosepL86IAYagb6iFaDipsfSVpqpflKBcEDZlXgyyIaV0Z6dYbJB7onbbm3bs5/IQYrBUOT8ShyRTYPkiDKeRLP402LjPeeN97ZUpfhWD1TwoHX3eg1/llj44bnFzWOyq+oq5YeBa6o2sxxZY6Hp5glS43mXCHU2AyNf6j9+dP8AplbKaQ/M1TQrmG/BOozghKISrYfeAX48rXy7ZVT6RqHi0ZqcDiPQ6yuHtF4cCANVZ1e0Iv8AkIzcDFr0hR71zLtsG5gWYcghD2xfjmOsQmoXCcorqQowWRI0B53LGgjhMyJzC+ERz0mIBVr7eSCLWCxPQ9axExB7wVxfaGwim8Q2yyzAckFGV2sTe4A8qfzBOoI9iONiCyX1rEeTtFDMelqhsRcDdNj3hnAduZfKlNWalcR9ZVz/AM2P4gFoG0Z+JglrtHfxHyctrKxBwRWJaXWZ8+IIEiXBirB9wRsY1Aa6PsQhaxglqlzbbNoKJAYSoBmGOVQNlxApsl68NK4cn7iAm05GbglYMpolQQyNTcK2SCi4LiChFwyYYuarJxNF6xYz9S43fmC3v6EO+BssoZjlfaADTcATrBRr/wBZandlxmLZvnxAi1K7lyy8d5zkNA0ijfsspYTzMu5cmZgGZJM9YBt+7caNJXtLXEpGrUVoZ2RLXs+Y6sZa8oaCjJivcuJcsMYvNMY7A5ZiXDnd1f1AZr3CsXEajAXV5glrBCzq8iJwA31gWvHPEE0lvm9srE25xHz+xcw4g3mLDPUrziM6h1ITt51ceI2xT0Z+KKMYIcQTno7bGm8szWtxlmx9xLv3YqUeURCUN2+RDI22n8QgRViU0WggRPv2g5MrQxRsZn3LeYbzMWAxS7J+I7FJ1J2I7wmXT2Y7MBUunJHbZtXYQdIMRnwXKNs4EXsd4Egdf8NxRRQJw6wYLGStUc0wbgHXoAF2DmVYoNS75yo9BVu+Yo/WHvMQ4VFZAQuMTMorqTGrB1QKXseX6mRqx4YyQ6Qa8yxYkp0wiCXRuaieSIOmEcyBArfzTJ8Ww7Zi5MsOrekDul00wKSFvq8QYtwabGEMxiI4EeZnZ/yb9CHMXrO/LydiPbGyhBVSzCMFNXmAAes3BEeJToZNeF+jrMV0xCATHXeYmd6vvArBq3qo1GBXaUtQcsTJlnaiykcSXsOmM6VduWBYqxYnUh6YFGaCCBRHuYplVhFiUWlqgxDQ2m9JDFLjfWDAODqDv3gt7nMMgZdQEw3Rwd+8QpUPLOtPwxm0fcsULiqu/iZna61NeX3maXQfuW6XNMktZgnMuEcK8wzpxCFUrcRAQKkYYF7B16MHF9Jx3DTcYaWiKIeCYh1nxzorrEUi2rcS4VqC1dQcvgtIVVz5IBS3UfwlCsvZzjctVeI7UvzKXMRhqJaNfx+ZsylXtbVvTxBUSzwsMf8AeZlZKrl3DAsdCTA5qLczSLilWXfsek2JtPL2IBiPqxGagQ2y4BmCQ9h47zW3Ma90S7mLEdk1Zgt5MPzLmPkCaCvYMHZr5H3HLxHPyhcpicLsD8yuEFawfa4VN7RBYMVFMU4jIzLLQ/A/z6B6R+ULcywpyzLIdiDmgV228yiiJ9xGJvA7Q6AMzzkwCKCwjliW1HcI+HyFX7zPl9jObiMAyXBKuL+n8zWIOVzd2ylFxwtMBse9xYQjxGa6qRF6Jsgl6qIXa5j1dCNgAAwCqiwTdHUQZdTpvfiJya+4BUM8zPC3oOZczBOyDuFVXB41KwqdFZ8MAzqMH4ir4qtY8cS7pEHNujUMsCQUsY63GxAUjydIadT3Ds/qFtRJCeV+Zf2dI7cFdJQ8SnqMn6PELJoMJ6IsSgAHrGVScuOUpE2MZaf+Qso8QlXKqKKFT9jEFdiekEAB1ncJ7crlBylxssPPaKWSdXcxKX3UDJIc1qDSGcEPlZ78RALwTcauTcerD3v3ArM6antEACxjBLyrqFeGUjM+5TzM4txIxd1H3pgZir1UCtjxIbfbDBLGCRBUZEFIt9DruexLsnmWUEmUGYB0qRl2uiMJ08yomXcuhlYWUJAFwUI1BhSBgsBcwZ7JcZfR8FxKlG48ci/cuAJpXNnaDlF43ACnI9ZegDmzHYT9yqg1wdqLkF8qskUY1WyANgUN8xzFviibfqWMYAXgAgyGpVw7ekMG1mwMbbly0+WJrdzvTBuYoxdSw1eZqbhiYY9Mze0bE37c9oUU9Z0Smz8RltcTFLdoOLjt5KydYKBu4/zFBsYQVKDhIx7raFf3uYhbyBmcFAIVMwDYiN6ZXCrxL0usHDLSVDXRBacckRS0/KADLGRE61UdT3KhuE1sJTjWI4Fr2QOtpVp+oEiLqt565leCok0C1HSBeAl75meYGOh1idsdskxuVovebLmeoQbgORtBzBvK+0Q7RTYLpmGBriX4YW1CqVGarHLUDDxGrDLncyl8BFygbnAsQUoR3fqHHRLDDFJYxaHY1Lzi49BL4Yw9JbvDT+57ukw+YoEB5X6iD7gNhMyE6K4rFrqRh2LJau4Zg+VT5QoUnQH5LnxKsApiuWKlml4joHRXVxHoVK1W6WIo79mAhmX8Tfj1Z/bIHRPux7l+ZQv4UVmFaKCIcvvBTEPGyRO5zA8CwbgB7f3juV4BEMp9wi5YUEAirbUQBR024gjbnj/EezFoTmOhpdHLFaV8RHFvLMHCjtMUtuFdRriKt4gsGUMLwNVrYejFUKUz51HYO5QPGJsQBTLrYOapYbZyfohA9swTRN6pbDClx0jGh+Yoygm8QkahUffMpdSGlRY2dTrEq0uXadVjmsHSWoWWpAuV6rMC9XLV0bodq4iipguMkbWPaWcymAsFw3DYIQUyYhUlbhBfmOGsq4SAOJ//2Q==', 'https://icdn04.teenxy.com/12000/12302/preview_360p.mp4.jpg': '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', 'https://icdn04.teenxy.com/11000/11470/preview_360p.mp4.jpg': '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', 'https://icdn04.teenxy.com/11000/11506/preview_360p.mp4.jpg': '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', 'https://icdn04.teenxy.com/11000/11491/preview_360p.mp4.jpg': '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', 'https://icdn04.teenxy.com/8000/8430/preview_360p.mp4.jpg': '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', 'https://icdn04.teenxy.com/1000/1038/preview_360p.mp4.jpg': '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'}
    _bundle_bytes = {}
    _bundle_on = False
    _PRESET_B64 = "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"
    _preset_cache = None
    _preset_refreshed = {}
    def _preset(self):
        if Spider._preset_cache is None:
            try:
                import zlib as _z
                Spider._preset_cache = json.loads(_z.decompress(base64.b64decode(Spider._PRESET_B64)).decode())
            except Exception:
                Spider._preset_cache = {}
        return Spider._preset_cache
    @staticmethod
    def _dur_sec(rem):
        r = str(rem or "")
        m = re.search(r"(\d+)\s*sec\b", r, re.I)
        if m:
            return int(m.group(1))
        m = re.search(r"(\d+)\s*min\b", r, re.I)
        if m:
            return int(m.group(1)) * 60
        m = re.search(r"(\d+):(\d{2})(?::(\d{2}))?\s*$", r)
        if m:
            return int(m.group(1)) * 3600 + int(m.group(2)) * 60 + int(m.group(3))\
                if m.group(3) else int(m.group(1)) * 60 + int(m.group(2))
        return None
    @classmethod
    def _is_short(cls, v, tid=""):
        rem = v.get("vod_remarks") or ""
        if str(tid).startswith(("cb|", "sc|")) or "直播" in rem:
            return False
        sec = cls._dur_sec(rem)
        if sec is None:
            return False
        if sec <= 120:
            return True
        if not (478 <= sec <= 482):
            return False
        vid = str(v.get("vod_id") or "")
        return str(tid).startswith(("hclips|", "upornia|", "hdzog|", "empflix|", "pornzog|",
                                     "porndig|", "txxx|", "teenxy|", "nikia|", "sexvid|"))\
            or any(h in vid for h in ("hclips.com", "upornia.com", "hdzog.com", "empflix.com",
                                      "pornzog.com", "porndig.com", "txxx.com", "teenxy.com",
                                      "sexvid.xxx"))
    def _preset_items(self, items, wait=2.6, full=True):
        vids = [{"vod_id": i[0], "vod_name": i[1], "vod_pic": i[2],
                 "vod_remarks": "EliteBabes 预览4分钟" if "elitebabes.com" in str(i[0]) else i[3]} for i in (items or [])]
        vids = [v for v in vids if not self._is_short(v)]
        return self._shrink_list(vids, prio=0, wait=wait, full=full)
    def _preset_refresh(self, key, tid):
        import threading as _t
        now = time.time()
        if now - Spider._preset_refreshed.get(key, 0) < 120:
            return
        Spider._preset_refreshed[key] = now
        def run():
            try:
                import threading as _t2
                _t2.Event().wait(4.0)
                _r = self._cat_upstream(tid, 1, force=True)
                _lst = (_r or {}).get("list") or []
                if _lst:
                    self._shrink_list(_lst[:16], prio=2)
            except Exception:
                pass
        try:
            _t.Thread(target=run, daemon=True).start()
        except Exception:
            pass
    _title_cache = {}
    _groups_cache = None
    _prefetch_at = 0
    _prefetch_cancel = False
    _shrink_cache = {}
    def _shrink_pic(self, url):
        _hit = Spider._shrink_cache.get(url or "")
        if _hit is not None:
            return _hit
        _raw = Spider._shrink_pic_once(url)
        _out = _raw
        if _raw in Spider._HOME_PIC_B64 and _raw not in Spider._pic_bytes:
            try:
                Spider._pic_bytes[_raw] = [200, "image/jpeg", base64.b64decode(Spider._HOME_PIC_B64[_raw])]
            except Exception:
                pass
        if _raw not in Spider._pic_bytes and Spider._bundle_bytes:
            _bh = hashlib.md5(_raw.encode()).hexdigest()[:16]
            if _bh in Spider._bundle_bytes:
                Spider._pic_bytes[_raw] = [200, "image/jpeg", Spider._bundle_bytes[_bh]]
        if "type=img" in _raw:
            try:
                from urllib.parse import parse_qs as _pq, urlparse as _up
                _u = base64.b64decode(_pq(_up(_raw).query).get("url", [""])[0]).decode()
                if len(Spider._pic_raw) > 4000:
                    for _k in list(Spider._pic_raw)[:500]:
                        Spider._pic_raw.pop(_k, None)
                Spider._pic_raw[_raw] = "img:" + _u
            except Exception:
                pass
        if _raw.startswith("http") and "127.0.0.1" not in _raw\
                and "type=img" not in _raw and "type=pic" not in _raw:
            _proxy = self._proxy_base()
            _sep = "&" if "?" in _proxy else "?"
            _out = "%s%surl=%s&type=pic" % (_proxy, _sep, quote(base64.b64encode(_raw.encode()).decode()))
            if len(Spider._pic_raw) > 4000:
                for _k in list(Spider._pic_raw)[:500]:
                    Spider._pic_raw.pop(_k, None)
            Spider._pic_raw[_out] = _raw
        if len(Spider._shrink_cache) > 4000:
            for _k in list(Spider._shrink_cache)[:500]:
                Spider._shrink_cache.pop(_k, None)
        Spider._shrink_cache[url or ""] = _out
        return _out
    _pic_raw = {}
    _pic_bytes = {}
    _pic_inflight = {}
    _pic_sem = None
    def _load_poster_bundle(self):
        if Spider._bundle_on:
            return
        Spider._bundle_on = True
        def run():
            try:
                import threading as _t
                while time.time() < getattr(Spider, "_bg_pause_until", 0):
                    _t.Event().wait(1.0)
                _url = "https://gcore.jsdelivr.net/gh/shaoshuo2002/moreplay-agg@8a83189ae528aa94e8933108d2775bff66bd8bef/posters167.txt"
                _r = self._session().get(_url, headers={"User-Agent": self.UA}, timeout=(3, 20))
                if _r.status_code == 200:
                    for _line in _r.text.splitlines():
                        _p = _line.split(" ", 1)
                        if len(_p) == 2:
                            try:
                                Spider._bundle_bytes[_p[0]] = base64.b64decode(_p[1])
                            except Exception:
                                pass
            except Exception:
                pass
        try:
            import threading
            threading.Thread(target=run, daemon=True).start()
        except Exception:
            pass
    def _pic_referer(self, url):
        _map = (("pix-cdn77.", None), ("tn.txxx.tube", "https://txxx.com/"),
                ("tn.upornia.com", "https://upornia.com/"), ("tn.hdzog.com", "https://hdzog.com/"),
                ("hctn.nv7s.com", "https://hclips.com/"), ("pornzog.com", "https://pornzog.com/"),
                ("teenxy.com", "https://teenxy.com/"), ("elitebabes.com", "https://www.elitebabes.com/"),
                ("externulls.com", "https://beeg.com/"), ("aijiaox", "https://aijiaox.com/"),
                ("xvideos-cdn", "https://www.xvideos.com/"), ("xnxx-cdn", "https://www.xnxx.com/"),
                ("phncdn", "https://www.pornhub.com/"), ("xhcdn", "https://xhamster.com/"),
                ("porntrex", "https://www.porntrex.com/"), ("eporner", "https://www.eporner.com/"),
                ("pornone", "https://pornone.com/"), ("empflix", "https://www.empflix.com/"),
                ("sunporno", "https://www.sunporno.com/"), ("rule34", "https://rule34video.com/"),
                ("mmcdn", "https://chaturbate.com/"), ("doppiocdn", "https://stripchat.com/"),
                ("ypncdn", "https://www.youporn.com/"), ("rdtcdn", "https://www.redtube.com/"),
                ("t8cdn", "https://www.tube8.com/"), ("phncdn", "https://www.pornhub.com/"),
                ("cdntrex", "https://www.porntrex.com/"), ("nv7s.com", "https://hclips.com/"),
                ("pornzog", "https://pornzog.com/"), ("eporner", "https://www.eporner.com/"),
                ("pornone", "https://pornone.com/"), ("empflix", "https://www.empflix.com/"),
                ("sunporno", "https://www.sunporno.com/"), ("teenxy", "https://teenxy.com/"),
                ("elitebabes", "https://www.elitebabes.com/"), ("externulls", "https://beeg.com/"),
                ("xhcdn", "https://xhamster.com/"), ("xvideos-cdn", "https://www.xvideos.com/"),
                ("xnxx-cdn", "https://www.xnxx.com/"), ("strpst", "https://stripchat.com/"),
                ("rule34video", "https://rule34video.com/"), ("javtiful.com", "https://javtiful.com/"),
                ("123av.me", "https://123av.com/"), ("123av.com", "https://123av.com/"),
                ("sexvid.xxx", "https://www.sexvid.xxx/"), ("zbporn.com", "https://zbporn.com/"),
                ("koreanpornmovie.com", "https://koreanpornmovie.com/"),
                ("porndig.com", "https://www.porndig.com/"))
        for _h, _r in _map:
            if _h in url:
                if _r:
                    return _r
                return ("https://www.pornhub.com/" if "phncdn" in url else
                        "https://www.redtube.com/" if "rdtcdn" in url else
                        "https://www.tube8.com/" if "t8cdn" in url else
                        "https://www.youporn.com/")
        return None
    _pic_queue = None
    _pic_queued = {}
    _pic_seq = 0
    _pic_workers_on = False
    _bg_pause_until = 0
    def _pic_dispatcher(self):
        import threading, heapq
        if Spider._pic_queue is None:
            Spider._pic_queue = []
            Spider._pic_cond = threading.Condition()
        if not Spider._pic_workers_on:
            Spider._pic_workers_on = True
            for _i in range(24):
                threading.Thread(target=self._pic_worker, daemon=True).start()
        return Spider._pic_cond
    _pic_running = {0: 0, 1: 0, 2: 0}
    def _pic_worker(self):
        cond = Spider._pic_cond
        caps = {0: 24, 1: 12, 2: 1}
        while True:
            with cond:
                job = None; prio = 0
                while job is None:
                    if not Spider._pic_queue:
                        cond.wait(); continue
                    for idx, q in enumerate(Spider._pic_queue):
                        if Spider._pic_running[q[0]] < caps[q[0]]:
                            prio, _seq, job = Spider._pic_queue.pop(idx)
                            break
                    if job is None:
                        cond.wait(0.2)
                Spider._pic_queued.pop(job, None)
                Spider._pic_running[prio] += 1
            try:
                if job.startswith("img:"):
                    self._img_fetch(job[4:])
                else:
                    self._pic_fetch_now(job)
            except Exception:
                pass
            finally:
                with cond:
                    Spider._pic_running[prio] -= 1
                    cond.notify_all()
    def _pic_enqueue(self, jobs, prio=0):
        import heapq
        cond = self._pic_dispatcher()
        with cond:
            if prio == 0:
                Spider._pic_queue = [q for q in Spider._pic_queue if q[0] == 0]
                Spider._pic_queued = {q[2]: q[0] for q in Spider._pic_queue}
                heapq.heapify(Spider._pic_queue)
            for job in dict.fromkeys(jobs):
                if not job:
                    continue
                if job.startswith("img:"):
                    if job[4:] in getattr(Spider, "_img_cache", {}):
                        continue
                elif job in Spider._pic_bytes:
                    continue
                old = Spider._pic_queued.get(job)
                if old is not None and old <= prio:
                    continue
                if old is not None:
                    Spider._pic_queue = [q for q in Spider._pic_queue if q[2] != job]
                    heapq.heapify(Spider._pic_queue)
                Spider._pic_seq += 1
                heapq.heappush(Spider._pic_queue, (prio, Spider._pic_seq, job))
                Spider._pic_queued[job] = prio
            cond.notify_all()
    def _pic_wait(self, jobs, budget, full=False):
        deadline = time.time() + budget
        _t0 = time.time()
        want = [j for j in dict.fromkeys(jobs) if j]
        while time.time() < deadline:
            done = 0
            for j in want:
                if j.startswith("img:"):
                    if j[4:] in getattr(Spider, "_img_cache", {}):
                        done += 1
                elif j in Spider._pic_bytes:
                    done += 1
            if done >= len(want):
                break
            if not full and len(want) >= 8 and done >= len(want) - 1 and time.time() - _t0 > 0.9:
                break
            time.sleep(0.03)
    def _pic_fetch_now(self, url):
        import threading
        _hit = Spider._pic_bytes.get(url)
        if _hit:
            return _hit
        if url in Spider._HOME_PIC_B64:
            try:
                _out = [200, "image/jpeg", base64.b64decode(Spider._HOME_PIC_B64[url])]
                Spider._pic_bytes[url] = _out
                return _out
            except Exception:
                pass
        if Spider._bundle_bytes:
            _bh = hashlib.md5(url.encode()).hexdigest()[:16]
            if _bh in Spider._bundle_bytes:
                _out = [200, "image/jpeg", Spider._bundle_bytes[_bh]]
                Spider._pic_bytes[url] = _out
                return _out
        _ev = Spider._pic_inflight.get(url)
        if _ev is not None:
            _ev.wait(2.5)
            return Spider._pic_bytes.get(url) or [502, "text/plain", "pic timeout"]
        _ev = threading.Event()
        Spider._pic_inflight[url] = _ev
        try:
            _hdrs = {"User-Agent": self.UA, "Accept": "image/webp,image/jpeg,image/*,*/*"}
            _ref = self._pic_referer(url)
            if _ref:
                _hdrs["Referer"] = _ref
            _out = [502, "text/plain", "pic fail"]
            for _try in range(2):
                try:
                    _h = _hdrs if _try == 0 else {"User-Agent": self.DUA, "Accept": "image/*,*/*"}
                    _r = self._session().get(url, headers=_h,
                                             timeout=(2, 3.0) if _try == 0 else (1.5, 3.0))
                    _ct = _r.headers.get("content-type") or ""
                    if _r.status_code == 200 and _ct.startswith("image/") and len(_r.content) > 500:
                        _data = _r.content
                        if len(_data) > 55000:
                            try:
                                from PIL import Image as _Im
                                import io as _io
                                _im = _Im.open(_io.BytesIO(_data)).convert("RGB")
                                if _im.width > 480:
                                    _im = _im.resize((480, max(1, int(_im.height * 480 / _im.width))))
                                _buf = _io.BytesIO()
                                _im.save(_buf, "JPEG", quality=72)
                                if 500 < _buf.tell() < len(_data):
                                    _data = _buf.getvalue()
                            except Exception:
                                pass
                        _out = [200, "image/jpeg" if _data[:2] == b"\xff\xd8" else _ct.split(";")[0], _data]
                        break
                    if _r.status_code in (404, 410):
                        break
                except Exception:
                    pass
            if _out[0] == 200:
                if len(Spider._pic_bytes) > 2500:
                    for _k in list(Spider._pic_bytes)[:500]:
                        Spider._pic_bytes.pop(_k, None)
                Spider._pic_bytes[url] = _out
            return _out
        finally:
            Spider._pic_inflight.pop(url, None)
            _ev.set()
    def _img_fetch(self, url):
        import threading
        cache = getattr(Spider, "_img_cache", None)
        if cache is None:
            cache = Spider._img_cache = {}
        if url in cache:
            return cache[url]
        _ev = Spider._pic_inflight.get("img:" + url)
        if _ev is not None:
            _ev.wait(4)
            return cache.get(url) or [502, "text/plain", "img timeout"]
        _ev = threading.Event()
        Spider._pic_inflight["img:" + url] = _ev
        try:
            plain = b""
            for _try in range(2):
                try:
                    r = self._session().get(url, headers={"User-Agent": self.UA,
                                               "Referer": "https://aijiaox.com/"},
                                 timeout=(1.5, 3) if _try == 0 else (1, 2))
                    if r.status_code in (403, 404, 410):
                        break
                    plain = self._aes_cbc_decrypt(r.content)
                    if plain[:2] == b"\xff\xd8" or plain[:4] == b"RIFF":
                        break
                except Exception:
                    plain = b""
            if plain[:2] == b"\xff\xd8":
                out = [200, "image/jpeg", plain]
            elif plain[:4] == b"RIFF":
                out = [200, "image/webp", plain]
            else:
                return [502, "text/plain", "img decrypt fail"]
            if len(cache) > 200:
                for k in list(cache)[:80]:
                    cache.pop(k, None)
            cache[url] = out
            return out
        finally:
            Spider._pic_inflight.pop("img:" + url, None)
            _ev.set()
    def _pic_fetch(self, url):
        if url in Spider._pic_bytes:
            return Spider._pic_bytes[url]
        self._pic_enqueue([url], prio=0)
        self._pic_wait([url], 3.0)
        return Spider._pic_bytes.get(url) or self._pic_fetch_now(url)
    def _pic_prefetch(self, raws, prio=1):
        self._pic_enqueue(list(raws or []), prio=prio)
    @staticmethod
    def _shrink_pic_once(url):
        u = (url or "").strip()
        if u.startswith("//"):
            u = "https:" + u
        if "pornone.com" in u:
            return re.sub(r"/d(\d+\.jpg)(\?|$)", r"/b\1\2", u)
        if "@Referer=" in u:
            u = u.split("@Referer=")[0]
        if "externulls.com" in u:
            return re.sub(r"size=\d+x\d+", "size=640x360", u)
        if "empflix" in u:
            return re.sub(r"q\d+w\d+r", "q82w480r", u)
        if "eporner.com" in u and re.search(r"_\d+\.(jpg|webp)$", u):
            return re.sub(r"_\d+\.(jpg|webp)$", "_360.jpg", u)
        if "thumb.live.mmcdn.com/ri/" in u:
            return u.replace("/ri/", "/riw/")
        if "THUMBNUM" in u:
            u = u.replace("THUMBNUM", "1")
        if "-thumb-small" in u:
            return u.replace("-thumb-small", "-thumb-big")
        if "teenxy.com" in u and u.endswith("_1.webp"):
            return u[:-5] + ".jpg"
        if "elitebabes.com" in u:
            return u
        if "sexvid.xxx" in u or "zbporn.com" in u:
            return u
        m = re.match(r"(https?://([^/]+)/contents/videos_screenshots/\d+/\d+)/(?:preview|(\d{3,4})x\d{3,4}/\d+)\.jpg", u)
        if m:
            if m.group(3) and int(m.group(3)) >= 320:
                return u
            return m.group(1) + "/preview.jpg"
        return u
    def _shrink_list(self, vids, prio=0, wait=0, full=False):
        out = []
        for v in vids or []:
            pic = self._shrink_pic(v.get("vod_pic") or "")
            if v.get("vod_id") and pic:
                Spider._pic_cache[v["vod_id"]] = pic
            if v.get("vod_id") and v.get("vod_name"):
                Spider._title_cache[v["vod_id"]] = v["vod_name"][:80]
            out.append({
                "vod_id": v.get("vod_id", ""),
                "vod_name": (v.get("vod_name") or "")[:30],
                "vod_pic": pic,
                "vod_remarks": (v.get("vod_remarks") or "")[:24],
            })
        if len(Spider._pic_cache) > 1200:
            for k in list(Spider._pic_cache)[:300]:
                Spider._pic_cache.pop(k, None)
        if len(Spider._title_cache) > 1200:
            for k in list(Spider._title_cache)[:300]:
                Spider._title_cache.pop(k, None)
        _jobs = [Spider._pic_raw.get(v["vod_pic"], "") for v in out]
        self._pic_prefetch(_jobs, prio=prio)
        if wait:
            self._pic_wait(_jobs, wait, full=full)
            _miss = [j for j in dict.fromkeys(_jobs) if j and not (
                j[4:] in getattr(Spider, "_img_cache", {}) if j.startswith("img:")
                else j in Spider._pic_bytes)]
            if _miss:
                self._pic_enqueue(_miss, prio=0)
                self._pic_wait(_miss, 1.2 if full else 0.8, full=full)
        return out
    def _clean(self, s):
        return html_lib.unescape(re.sub(r"<[^>]+>", "", s or "")).strip()
    def _fetch_full(self, url, referer=None, ua=None, timeout=4, headers=None,
                    data=None, new_session=False):
        """返回 (text, final_url, status)。状态码不丢弃 body（EliteBabes翻页404带正文）。"""
        h = {"User-Agent": ua or self.UA,
             "Accept-Language": "en-US,en;q=0.9,zh-CN;q=0.8",
             "Accept": "text/html,application/xhtml+xml,application/json,*/*;q=0.8",
             "Accept-Encoding": "gzip, deflate"}
        if referer:
            h["Referer"] = referer
        if headers:
            h.update(headers)
        try:
            sess = self._session(new=new_session)
            if data is not None:
                r = sess.post(url, headers=h, data=data, timeout=(2, timeout))
            else:
                r = sess.get(url, headers=h, timeout=(2, timeout))
            return r.text or "", r.url or url, r.status_code
        except Exception:
            return "", url, 0
    def _fetch(self, url, referer=None, ua=None, timeout=4, headers=None, data=None,
               marker=None, minlen=0, tries=1):
        """抓页；marker/minlen 不满足视为年龄墙/空壳，换新session重试。"""
        _nocache = data is not None or ".m3u8" in url or "roomlist" in url or "get_edge" in url or "doppiocdn" in url
        _fk = "fetch|" + url
        _hit = None if _nocache else Spider._cache.get(_fk)
        if _hit and time.time() - _hit[0] < 600 and _hit[1]\
                and (not marker or marker in _hit[1]) and len(_hit[1]) >= minlen:
            return _hit[1]
        text = ""
        for i in range(max(1, tries)):
            text, _final, _st = self._fetch_full(
                url, referer=referer, ua=ua, timeout=timeout, headers=headers,
                data=data, new_session=(i > 0))
            if text and (not marker or marker in text) and len(text) >= minlen:
                _small_html = len(text) < 30000 and text.lstrip()[:15].lower().startswith(("<!doctype", "<html"))
                if not _nocache and len(text) > 2000 and not _small_html and (not marker or marker in text):
                    self._cache_put(_fk, text)
                return text
        return text
    def _fetch_race(self, url, referer=None, marker=None, minlen=0, ua=None, n=3, timeout=4):
        """并行竞速抓页：年龄墙随机版约1/3，串行重试慢；3路先出真页者胜。"""
        _fk = "fetch|" + url
        _hit = Spider._cache.get(_fk)
        if _hit and time.time() - _hit[0] < 600 and _hit[1] and (not marker or marker in _hit[1]) and len(_hit[1]) >= minlen:
            return _hit[1]
        best = [""]
        _race_t0 = time.time()
        try:
            from concurrent.futures import ThreadPoolExecutor, as_completed
            ex = ThreadPoolExecutor(max_workers=n)
            futs = [ex.submit(self._fetch_full, url, referer, ua, timeout, None, None, i > 0)
                    for i in range(n)]
            try:
                for f in as_completed(futs, timeout=timeout + 1):
                    try:
                        text = f.result()[0] or ""
                    except Exception:
                        text = ""
                    if len(text) > len(best[0]):
                        best[0] = text
                    if text and (not marker or marker in text) and len(text) >= minlen:
                        if "bl:40" in text:
                            continue
                        ex.shutdown(wait=False, cancel_futures=True)
                        if len(text) > 2000:
                            self._cache_put(_fk, text)
                        return text
            except Exception:
                pass
            ex.shutdown(wait=False, cancel_futures=True)
        except Exception:
            pass
        if best[0] and (not marker or marker in best[0]):
            return best[0]
        return self._fetch(url, referer, ua=ua, timeout=min(timeout, 1.5), marker=marker, minlen=minlen, tries=1) or best[0]
    def _fetch_text(self, url, referer=None):
        return self._fetch(url, referer or (self.HOST + "/"))
    _ASIAN_K = ("亚洲", "中国", "韩国", "日本", "泰国", "越南", "台湾", "香港", "菲律宾",
                "印尼", "马来西亚", "探花", "糖心", "天美", "蜜桃", "91制片厂", "麻豆",
                "饼干姐姐", "玩偶姐姐", "传媒", "按摩店")
    _BEAUTY_K = ("WOWGIRLS", "MetArt", "SexArt", "Hegre", "Femjoy", "Playboy", "Vixen",
                 "X-Art", "Joymii", "高画质", "美女", "精选", "女神", "粉", "馒头",
                 "大长腿", "身材", "白虎", "特写")
    def _groups(self):
        if Spider._groups_cache is not None:
            return Spider._groups_cache
        asian = [(t, n) for t, n in self.CATS if t != "nikia|recommend"
                 and "综艺" not in n and any(k in n for k in self._ASIAN_K)]
        beauty = [(t, n) for t, n in self.CATS if (t, n) not in asian
                  and t != "nikia|recommend" and "综艺" not in n
                  and any(k in n for k in self._BEAUTY_K)]
        sites, order = {}, []
        for t, n in self.CATS:
            pre = t.split("|")[0]
            if pre == "nikia":
                continue
            if pre not in sites:
                sites[pre] = []
                order.append(pre)
            sites[pre].append((t, n))
        def prio(c):
            t, n = c
            site_q = {"teenxy": 0, "elitebabes": 1, "beeg": 2, "porntrex": 3,
                      "xv": 4, "ph": 5, "xnxx": 6}.get(t.split("|")[0], 9)
            kw = 0 if any(k in n for k in ("WOWGIRLS", "MetArt", "SexArt", "Hegre",
                                           "Femjoy", "Playboy", "Vixen", "X-Art",
                                           "Joymii", "高画质", "粉", "馒头")) else\
                1 if any(k in n for k in ("美女", "精选", "女神", "身材", "大长腿",
                                          "白虎", "特写")) else 2
            return (kw, site_q)
        asian.sort(key=prio)
        beauty.sort(key=prio)
        _site_rank = {"aijiao": -1, "teenxy": 0, "elitebabes": 1, "beeg": 2, "porntrex": 3,
                      "xv": 4, "ph": 5, "xnxx": 6, "youporn": 7, "xhamster": 8,
                      "txxx": 9, "hclips": 10, "upornia": 11, "hdzog": 12,
                      "pornzog": 13, "redtube": 14, "tube8": 15, "thumbzilla": 16,
                      "eporner": 17, "pornone": 18, "empflix": 19, "sunporno": 20,
                      "rule34": 21, "cb": 22, "sc": 23, "javtiful": 24, "av123": 25,
                      "sexvid": 26, "zbporn": 27, "korean": 28, "porndig": 29}
        _asian_order = ['XVideos·亚洲大长腿', 'XVideos·亚洲特写搜索', 'XVideos·亚洲主播女神搜索', 'TEENXY·亚洲', 'TEENXY·日本', 'TEENXY·中国搜索', 'TEENXY·泰国搜索', 'TEENXY·韩国搜索', 'EliteBabes·亚洲搜索', 'EliteBabes·韩国搜索', 'EliteBabes·中国搜索', 'Beeg·亚洲', 'Beeg·日本', 'Beeg·韩国', 'Beeg·中国', 'Beeg·泰国', 'Porntrex·亚洲', 'Porntrex·日本', 'XVideos·中国网红搜索', 'XVideos·探花搜索', 'XVideos·糖心搜索', 'XVideos·天美免费搜索', 'XVideos·蜜桃搜索', 'XVideos·91制片厂搜索', 'XVideos·韩国', 'XVideos·日本', 'XVideos·泰国', 'XVideos·越南', 'XVideos·菲律宾', 'XVideos·印尼', 'XVideos·马来西亚', 'XVideos·台湾', 'XVideos·香港', 'XVideos·亚洲', 'Pornhub·亚洲', 'Pornhub·日本', 'Pornhub·韩国', 'Pornhub·中国', 'Pornhub·泰国', 'XNXX·亚洲', 'XNXX·日本', 'XNXX·韩国', 'XNXX·中国', 'XNXX·泰国', 'YouPorn·亚洲', 'RedTube·亚洲', 'Tube8·亚洲', 'Eporner·亚洲', 'PornOne·亚洲', 'xHamster·亚洲', 'TXXX·亚洲', 'SunPorno·亚洲', 'PornZog·亚洲', 'Rule34Video·亚洲', 'HClips·亚洲', 'Upornia·亚洲', 'HDZog·亚洲', 'YouPorn·日本', 'YouPorn·韩国', 'RedTube·日本', 'RedTube·韩国', 'Tube8·日本', 'Tube8·韩国', 'Eporner·日本', 'Eporner·韩国', 'PornOne·日本', 'PornOne·韩国', 'xHamster·日本', 'xHamster·韩国', 'TXXX·日本', 'TXXX·韩国', 'PornZog·日本', 'PornZog·韩国', 'Rule34Video·日本', 'Rule34Video·韩国', 'HClips·日本', 'HClips·韩国', 'Upornia·日本', 'Upornia·韩国', 'HDZog·日本', 'HDZog·韩国', 'Thumbzilla·亚洲', 'Thumbzilla·日本', 'Thumbzilla·韩国', 'SunPorno·日本', 'SunPorno·韩国', 'EmpFlix·亚洲', 'EmpFlix·日本', 'EmpFlix·韩国', 'Chaturbate·直播·亚洲', 'Chaturbate·直播·亚洲女', 'Chaturbate·直播·中国', 'Stripchat·直播·中国', 'Stripchat·直播·亚洲', 'YouPorn·泰国', 'RedTube·中国', 'RedTube·泰国', 'Tube8·中国', 'Tube8·泰国', 'Thumbzilla·中国', 'Thumbzilla·泰国', 'Eporner·中国', 'Eporner·泰国', 'Eporner·菲律宾', 'PornOne·中国', 'PornOne·泰国', 'xHamster·中国', 'SunPorno·中国', 'SunPorno·泰国', 'EmpFlix·中国', 'EmpFlix·泰国', 'PornZog·中国', 'PornZog·泰国', 'TXXX·中国', 'TXXX·泰国', 'HClips·中国', 'HClips·泰国', 'Upornia·中国', 'Upornia·泰国', 'HDZog·中国', 'HDZog·泰国']
        def _norm_name(n):
            return re.sub(r'[\U0001F1E6-\U0001F1FF]{2}|🌏|🌎|🌍|🌙', '', n)
        _ao = {_n: _i for _i, _n in enumerate(_asian_order)}
        asian.sort(key=lambda c: (_ao.get(_norm_name(c[1]), 1000),
                                  _site_rank.get(c[0].split("|")[0], 99), c[1]))
        beauty.sort(key=lambda c: (_site_rank.get(c[0].split("|")[0], 99), c[1]))
        def _type_rank(c):
            _t, n = c
            if any(k in n for k in ("最新", "热门", "全部", "精选", "推荐")):
                return 0
            if any(k in n for k in self._ASIAN_K):
                return 1
            if "模特" in n or "频道" in n or "直播" in n:
                return 3
            if n.endswith("搜索"):
                return 4
            return 2
        import re as _re
        _flag = _re.compile(r'[\U0001F1E6-\U0001F1FF]{2}|🌏|🌎|🌍|🌙')
        _major = ["teenxy|russian-porno", "teenxy|search/russian%20beautiful",
                  "teenxy|search/ukrainian", "teenxy|search/ukrainian%20beautiful",
                  "teenxy|czech-porn", "teenxy|search/czech%20beautiful",
                  "teenxy|japanese-porn", "teenxy|search/chinese%20beautiful",
                  "teenxy|search/korean", "teenxy|search/thai%20beautiful",
                  "teenxy|american-porn", "teenxy|british-porn"]
        _cat_order = {t: i for i, (t, _n) in enumerate(self.CATS)}
        def _teenxy_rank(c):
            if c[0] == "teenxy|asian-porn":
                return (0, 0)
            if _flag.search(c[1]):
                return (1, _major.index(c[0]) if c[0] in _major else 100 + _cat_order.get(c[0], 999))
            return (2, _type_rank(c) * 10000 + _cat_order.get(c[0], 999))
        for _pre in sites:
            if _pre == "teenxy":
                sites[_pre].sort(key=_teenxy_rank)
            elif _pre == "aijiao":
                sites[_pre].sort(key=lambda c: _cat_order.get(c[0], 999))
            else:
                sites[_pre].sort(key=lambda c: (_type_rank(c), c[1]))
        site_order = ["aijiao", "teenxy", "elitebabes", "beeg", "porntrex", "xv", "ph",
                      "xnxx", "youporn", "xhamster", "txxx", "hclips", "upornia",
                      "hdzog", "pornzog", "redtube", "tube8", "thumbzilla",
                      "eporner", "pornone", "empflix", "sunporno", "rule34",
                      "cb", "sc", "javtiful", "av123", "sexvid", "zbporn", "korean", "porndig"]
        order.sort(key=lambda pre: site_order.index(pre) if pre in site_order else 99)
        groups = [("nikia|recommend", "Nikia·推荐", None),
                  ("group|site:teenxy", sites["teenxy"][0][1].split("·")[0], sites["teenxy"]),
                  ("group|asian", "亚洲·分类", asian),
                  ("group|beauty", "颜值高·粉嫩身材好", beauty),
                  ("group|site:aijiao", sites["aijiao"][0][1].split("·")[0], sites["aijiao"])]
        for pre in order:
            if pre in ("teenxy", "aijiao"):
                continue
            label = sites[pre][0][1].split("·")[0]
            groups.append(("group|site:" + pre, label, sites[pre]))
        Spider._groups_cache = groups
        return groups
    _home_payload = None
    def homeContent(self, filter):
        if Spider._home_payload is not None:
            classes, filters = Spider._home_payload
            lst = self.homeVideoContent().get("list") or []
            return {"class": classes, "filters": filters, "list": lst}
        classes, filters = [], {}
        for gid, gname, cats in self._groups():
            classes.append({"type_id": gid, "type_name": gname})
            if cats:
                def _label(n, gid=gid, gname=gname):
                    if gid.startswith("group|site:") and n.startswith(gname + "·"):
                        return n[len(gname) + 1:]
                    return n
                filters[gid] = [{"key": "cat", "name": "分类",
                                 "value": [{"n": _label(n), "v": str(i)} for i, (t, n) in enumerate(cats)]}]
        Spider._home_payload = (classes, filters)
        lst = self.homeVideoContent().get("list") or []
        return {"class": classes, "filters": filters, "list": lst}
    _bg_warm_on = False
    def _prefetch_top(self):
        if Spider._bg_warm_on:
            return
        Spider._bg_warm_on = True
        def run():
            try:
                import threading as _t
                _t.Event().wait(10)
                tids = []
                for gid, _gname, cats in self._groups():
                    tid = cats[0][0] if cats else gid
                    if tid not in tids:
                        tids.append(tid)
                _slow = ("hclips|", "sunporno|", "eporner|", "porntrex|", "ph|")
                _front = tids[:4]
                tids = _front + sorted([x for x in tids[4:]],
                                       key=lambda x: (2 if x.startswith("cb|") else
                                                      0 if x.startswith(_slow) else 1))
                def _warm_chunk(_tids):
                    for tid in _tids:
                        while time.time() < getattr(Spider, "_bg_pause_until", 0):
                            _t.Event().wait(0.5)
                        try:
                            hit = Spider._cache.get("cat|%s|1" % tid)
                            if not hit or time.time() - hit[0] >= 1000:
                                r = self._cat_upstream(tid, 1)
                            else:
                                r = hit[1]
                            lst = (r or {}).get("list") or []
                            if lst:
                                _jobs = [Spider._pic_raw.get(v.get("vod_pic", ""), "")
                                         for v in self._shrink_list(lst[:8], prio=2)]
                                self._pic_wait(_jobs, 5)
                        except Exception:
                            pass
                        _t.Event().wait(0.15)
                _ths = [_t.Thread(target=_warm_chunk, args=(tids[i::1],), daemon=True)
                        for i in range(1)]
                for t in _ths:
                    t.start()
                for t in _ths:
                    t.join()
            except Exception:
                pass
            finally:
                Spider._bg_warm_on = False
        try:
            import threading
            threading.Thread(target=run, daemon=True).start()
        except Exception:
            Spider._bg_warm_on = False
    def homeVideoContent(self):
        _items = (self._preset().get("home") or [])
        if _items:
            try:
                import threading as _t
                def _later():
                    _t.Event().wait(6)
                    try:
                        self._home_list()
                    except Exception:
                        pass
                    try:
                        self._preparse_first([{"vod_id": i[0]} for i in _items[:4]])
                    except Exception:
                        pass
                    self._prefetch_top()
                _t.Thread(target=_later, daemon=True).start()
            except Exception:
                pass
            return {"list": self._preset_items(_items, wait=0)}
        return {"list": self._home_list()}
    def _home_list(self):
        def build():
            jobs = [
                lambda: [v for v in self._parse_teenxy(
                    self._fetch_text(self.HOST + "/search/Nikia/"))
                    if "nikia" in (v.get("vod_name") or "").lower()],
                lambda: [v for v in self._parse_xv(self._fetch(
                    "https://www.xvideos.com/?k=Nikia+WOWGIRLS&p=0",
                    "https://www.xvideos.com/"), "https://www.xvideos.com", "XVideos")
                    if "nikia" in (v.get("vod_name") or "").lower()],
                lambda: [v for v in self._parse_teenxy(
                    self._fetch_text(self.HOST + "/search/Nikia%20WOWGIRLS/"))
                    if "nikia" in (v.get("vod_name") or "").lower()],
                lambda: [v for v in self._parse_teenxy(
                    self._fetch_text(self.HOST + "/search/Nikia/new/"))
                    if "nikia" in (v.get("vod_name") or "").lower()],
                lambda: [v for v in self._parse_xv(self._fetch(
                    "https://www.xvideos.com/?k=Nikia&p=0",
                    "https://www.xvideos.com/"), "https://www.xvideos.com", "XVideos")
                    if "nikia" in (v.get("vod_name") or "").lower()],
                lambda: [v for v in self._parse_porntrex(self._fetch(
                    "https://www.porntrex.com/search/Nikia/",
                    "https://www.porntrex.com/", timeout=4))
                    if "nikia" in (v.get("vod_name") or "").lower()],
            ]
            out, seen, seen_pic = [], set(), set()
            try:
                from concurrent.futures import ThreadPoolExecutor, as_completed
                ex = ThreadPoolExecutor(max_workers=6)
                fut_map = {ex.submit(j): i for i, j in enumerate(jobs)}
                parts = [[] for _ in jobs]
                try:
                    for f in as_completed(fut_map, timeout=0.85):
                        try:
                            parts[fut_map[f]] = f.result() or []
                        except Exception:
                            pass
                        if sum(len(x) for x in parts) >= 16 and (parts[0] or parts[1]):
                            break
                except Exception:
                    pass
                if sum(len(x) for x in parts) < 16:
                    try:
                        for f in as_completed([f for f in fut_map if not f.done()], timeout=1.4):
                            try:
                                parts[fut_map[f]] = f.result() or []
                            except Exception:
                                pass
                            if sum(len(x) for x in parts) >= 16:
                                break
                    except Exception:
                        pass
                ex.shutdown(wait=False, cancel_futures=True)
            except Exception:
                parts = []
            def _home_ok(v):
                _name = (v.get("vod_name") or "").lower()
                _sec = self._dur_sec(v.get("vod_remarks"))
                return ("nikia" in _name and "promo" not in _name
                        and _sec is not None and _sec > 120 and not (478 <= _sec <= 482)
                        and "elitebabes" not in str(v.get("vod_id") or "").lower()
                        and "预览" not in (v.get("vod_remarks") or ""))
            if parts:
                _pool = [v for _part in parts for v in _part if _home_ok(v)]
                _pool.sort(key=lambda v: (
                    1 if "preview_360p" in (v.get("vod_pic") or "") else 0,
                    0 if "wowgirls" in (v.get("vod_name") or "").lower() else 1))
                for v in _pool:
                    if len(out) >= 10:
                        break
                    if v.get("vod_id") not in seen and v.get("vod_pic")\
                            and v["vod_pic"] not in seen_pic:
                        seen.add(v["vod_id"]); seen_pic.add(v["vod_pic"]); out.append(v)
            def _pw(v):
                pic = v.get("vod_pic") or ""
                return (3 if "preview_360p" in pic else
                        2 if "xvideos-cdn" in pic or "xnxx-cdn" in pic else
                        1 if "pix-cdn77" in pic else 0)
            if len(out) < 6:
                for _k in ("cat|nikia|recommend|1",):
                    _h = Spider._cache.get(_k)
                    if _h and _h[1].get("list"):
                        for v in _h[1]["list"]:
                            if v.get("vod_id") not in seen and v.get("vod_pic") and _home_ok(v):
                                seen.add(v["vod_id"]); out.append(v)
                            if len(out) >= 10:
                                break
                    if len(out) >= 10:
                        break
            return out[:4] + sorted(out[4:10], key=_pw)
        hit = Spider._cache.get("home")
        if not (hit and hit[1]):
            _ev = getattr(Spider, "_home_building", None)
            if _ev is not None:
                _ev.wait(1.0)
                hit = Spider._cache.get("home")
        if hit and hit[1]:
            if time.time() - hit[0] >= 600:
                try:
                    import threading
                    def _rb():
                        try:
                            v = build()
                            if v:
                                self._cache_put("home", v)
                        except Exception:
                            pass
                    threading.Thread(target=_rb, daemon=True).start()
                except Exception:
                    pass
            return self._shrink_list(hit[1], prio=0, wait=6, full=True)
        import threading as _th
        _ev = _th.Event(); Spider._home_building = _ev
        try:
            val = build()
        finally:
            Spider._home_building = None; _ev.set()
        if val:
            self._cache_put("home", val)
        return self._shrink_list(val, prio=0, wait=6, full=True)
    def _resolve_tid(self, tid, extend):
        if not (tid or "").startswith("group|"):
            return tid
        cats = None
        for gid, _gname, gcats in self._groups():
            if gid == tid:
                cats = gcats
                break
        if not cats:
            return "teenxy|asian-porn"
        want = ""
        if isinstance(extend, dict):
            want = extend.get("cat") or ""
        elif isinstance(extend, str) and extend:
            try:
                want = json.loads(extend).get("cat") or ""
            except Exception:
                want = extend
        if str(want).isdigit() and int(want) < len(cats):
            return cats[int(want)][0]
        valid = {t for t, _n in cats}
        return want if want in valid else cats[0][0]
    _inflight = {}
    _group_pick = {}
    _pool_locks = {}
    def _cat_upstream(self, tid, upstream, force=False):
        live = (tid or "").split("|")[0] in ("cb", "sc")
        ttl = 90 if live else 1200
        key = "cat|%s|%s" % (tid, upstream)
        hit = Spider._cache.get(key)
        now = time.time()
        if hit and now - hit[0] < ttl and (hit[1].get("list") or not force):
            return hit[1]
        if hit and now - hit[0] < ttl + 1800 and hit[1].get("list"):
            self._bg_refresh(key, tid, upstream)
            return hit[1]
        _ev = Spider._inflight.get(key)
        if _ev is not None:
            _ev.wait(3.5)
            hit = Spider._cache.get(key)
            if hit and hit[1].get("list"):
                return hit[1]
        import threading as _th
        _ev = _th.Event(); Spider._inflight[key] = _ev
        t0 = time.time()
        try:
            r = self._category_once(tid, upstream)
        finally:
            Spider._inflight.pop(key, None); _ev.set()
        if not r.get("list") and not live and time.time() - t0 < 1.2:
            r = self._category_once(tid, upstream)
        if r.get("list"):
            self._cache_put(key, r)
        else:
            Spider._cache[key] = (now - ttl + 8, r)
        return r
    def categoryContent(self, tid, pg, filter, extend):
        Spider._bg_pause_until = time.time() + 20
        if (tid or "").startswith("group|"):
            want = ""
            if isinstance(extend, dict):
                want = str(extend.get("cat") or "")
            elif isinstance(extend, str) and extend:
                try:
                    want = str(json.loads(extend).get("cat") or "")
                except Exception:
                    want = extend
            if want in ("", "0"):
                cats = []
                for gid, _n, gcats in self._groups():
                    if gid == tid:
                        cats = gcats or []
                        break
                _try = cats[:2] if tid in ("group|site:cb", "group|site:sc") else cats[:4]
                if tid == "group|asian":
                    _try = [c for c in cats if c[0] == "teenxy|asian-porn"] + _try
                _pick = Spider._group_pick.get(tid)
                if _pick:
                    _try = [c for c in _try if c[0] == _pick] + [c for c in _try if c[0] != _pick]
                    if int(pg or 1) > 1:
                        _try = _try[:1]
                try:
                    _page = max(1, int(pg))
                except Exception:
                    _page = 1
                _deadline = time.time() + (14 if _page > 1 else 12)
                if _page == 1:
                    _pitems = ((self._preset().get("groups") or {}).get(tid) or [])
                    if _pitems:
                        _rtid = _pitems[0][4] if len(_pitems[0]) > 4 else (cats[0][0] if cats else tid)
                        Spider._group_pick[tid] = _rtid
                        self._preset_refresh(tid, _rtid)
                        _lst = self._preset_items(_pitems)
                        self._preparse_first(_lst)
                        self._prefetch_next(_rtid, 1)
                        return {"list": _lst, "page": 1,
                                "pagecount": 999, "limit": 8, "total": 999999}
                for _ct, _cn in _try:
                    if time.time() > _deadline:
                        break
                    try:
                        r = self._category_page(_ct, pg, filter, {})
                    except Exception:
                        r = {"list": []}
                    if r.get("list"):
                        Spider._group_pick[tid] = _ct
                        return r
                return {"list": [], "page": _page,
                        "pagecount": max(1, _page - 1) if _page > 1 else 1,
                        "limit": 8, "total": 0}
        try:
            if int(pg) == 1:
                for _gid, _items in (self._preset().get("groups") or {}).items():
                    if _items and len(_items[0]) > 4 and _items[0][4] == tid:
                        self._preset_refresh(_gid, tid)
                        _lst = self._preset_items(_items)
                        self._preparse_first(_lst)
                        self._prefetch_next(tid, 1)
                        return {"list": _lst, "page": 1,
                                "pagecount": 999, "limit": 8, "total": 999999}
        except Exception:
            pass
        return self._category_page(tid, pg, filter, extend)
    _next_prefetching = set()
    def _prefetch_next(self, tid, pg):
        try:
            pg = int(pg)
        except Exception:
            return
        if not tid or tid.startswith(("cb|", "sc|", "group|")):
            return
        key = "%s|%s" % (tid, pg + 1)
        if key in Spider._next_prefetching:
            return
        Spider._next_prefetching.add(key)
        if len(Spider._next_prefetching) > 200:
            Spider._next_prefetching = set(list(Spider._next_prefetching)[-80:])
        def run():
            try:
                import threading as _th2
                _th2.current_thread()._bg_prefetch = True
                self._category_page(tid, pg + 1, True, {})
            except Exception:
                pass
            finally:
                Spider._next_prefetching.discard(key)
        try:
            import threading
            threading.Thread(target=run, daemon=True).start()
        except Exception:
            Spider._next_prefetching.discard(key)
    def _category_page(self, tid, pg, filter, extend):
        import threading as _th
        _tid = self._resolve_tid(tid, extend)
        _lock = Spider._pool_locks.get(_tid)
        if _lock is None:
            _lock = Spider._pool_locks[_tid] = _th.Lock()
        with _lock:
            return self._category_page_locked(_tid, pg, filter, extend)
    def _category_page_locked(self, tid, pg, filter, extend):
        tid = self._resolve_tid(tid, extend)
        try:
            page = max(1, int(pg))
        except Exception:
            page = 1
        PAGE = 8
        start = (page - 1) * PAGE
        _live = tid.startswith(("cb|", "sc|"))
        _pc = getattr(Spider, "_pool_cache", None)
        if _pc is None:
            _pc = Spider._pool_cache = {}
        _st = None if _live else _pc.get(tid)
        if _st and _st[1] and time.time() - _st[0] < 600:
            pool, seen, upstream, exhausted = _st[1], _st[2], _st[3], _st[4]
        else:
            pool, seen, upstream, exhausted = [], set(), 1, False
        def _short(v):
            return self._is_short(v, tid)
        _t_start = time.time()
        _empty_streak = 0
        _did_force = False
        while not exhausted and len(pool) <= start + PAGE and upstream <= 80:
            _ups = [upstream]
            try:
                from concurrent.futures import ThreadPoolExecutor as _TPE2
                with _TPE2(max_workers=3) as _ex2:
                    _rs = list(_ex2.map(lambda _u: self._cat_upstream(tid, _u), _ups))
            except Exception:
                _rs = [self._cat_upstream(tid, upstream)]
            _merged, _seen_ids = [], set()
            for _r in _rs:
                for _v in (_r.get("list") or []):
                    if _v.get("vod_id") not in _seen_ids:
                        _seen_ids.add(_v.get("vod_id")); _merged.append(_v)
            r = {"list": _merged, "pagecount": max([(_r.get("pagecount") or 999) for _r in _rs] or [999]),
                 "_end": all(_r.get("_end") for _r in _rs) if _rs else False}
            upstream += len(_rs) - 1
            lst = r.get("list") or []
            if not lst and not _did_force and time.time() - _t_start < 5\
                    and (not r.get("_end") or (not pool and page == 1)):
                _did_force = True
                r = self._cat_upstream(tid, upstream, force=True)
                lst = r.get("list") or []
            _added = 0
            for v in lst:
                if v.get("vod_id") not in seen and not _short(v):
                    seen.add(v.get("vod_id"))
                    pool.append(v)
                    _added += 1
            pc = r.get("pagecount") or 999
            upstream += 1
            if r.get("_end") or (lst and pc < 999 and upstream - 1 >= pc):
                exhausted = True
                break
            if not lst:
                _empty_streak += 1
                if _empty_streak >= 3:
                    break
            elif _added == 0:
                _empty_streak += 1
                if _empty_streak >= 4:
                    break
            else:
                _empty_streak = 0
            if len(pool) > start + PAGE:
                break
            if time.time() - _t_start > 4 and len(pool) > start:
                break
            if time.time() - _t_start > 8 and pool and not tid.startswith("nikia|"):
                break
        if not _live and pool:
            if len(_pc) > 90:
                for _k in list(_pc)[:30]:
                    _pc.pop(_k, None)
            _pc[tid] = [time.time(), pool, seen, upstream, exhausted]
        pool = list(pool)
        if any("preview_360p" in (v.get("vod_pic") or "") for v in pool):
            kept, deferred = [], []
            for v in pool:
                if "preview_360p" in (v.get("vod_pic") or ""):
                    _pg = kept[start:] if len(kept) > start else []
                    if sum(1 for x in _pg if "preview_360p" in (x.get("vod_pic") or "")) >= 1 and len(_pg) < PAGE:
                        deferred.append(v)
                        continue
                kept.append(v)
            pool = kept + deferred
        sub = self._shrink_list(pool[start:start + PAGE], prio=0, wait=2.6, full=True)
        if len(pool) > start + PAGE:
            self._shrink_list(pool[start + PAGE:start + PAGE * 4], prio=1)
        if not exhausted and len(pool) - (start + PAGE) < PAGE * 12:
            for _du in range(3):
                self._bg_refresh("cat|%s|%s" % (tid, upstream + _du), tid, upstream + _du)
        pagecount = max(1, (len(pool) + PAGE - 1) // PAGE) if exhausted else 999
        if page == 1:
            self._preparse_first(sub)
        import threading as _th3
        if not getattr(_th3.current_thread(), "_bg_prefetch", False):
            self._prefetch_next(tid, page)
        return {"list": sub, "page": page, "pagecount": pagecount,
                "limit": PAGE, "total": len(pool) if exhausted else (999999 if pool else 0)}
    _preparsed = set()
    def _preparse_first(self, vids):
        targets = []
        for v in (vids or [])[:4]:
            vid = v.get("vod_id") or ""
            if vid and vid not in Spider._preparsed and not vid.startswith(("cb|", "sc|")):
                Spider._preparsed.add(vid)
                targets.append(vid)
        if not targets:
            return
        if len(Spider._preparsed) > 300:
            Spider._preparsed = set(list(Spider._preparsed)[-100:])
        def run():
            try:
                import threading as _t
                _t.Event().wait(0.4)
                from concurrent.futures import ThreadPoolExecutor as _TPE
                _ex = _TPE(max_workers=2)
                list(_ex.map(lambda vid: self.detailContent([vid]), targets))
                _ex.shutdown(wait=False)
            except Exception:
                pass
        try:
            import threading
            threading.Thread(target=run, daemon=True).start()
        except Exception:
            pass
    def _bg_refresh(self, key, tid, upstream):
        if getattr(Spider, "_refreshing", None) is None:
            Spider._refreshing = set()
        if key in Spider._refreshing or len(Spider._refreshing) >= 6:
            return
        Spider._refreshing.add(key)
        def run():
            try:
                import threading as _t
                pass
                r = self._cat_upstream(tid, upstream)
                if r.get("list"):
                    self._shrink_list(r["list"][:16], prio=1)
            except Exception:
                pass
            finally:
                Spider._refreshing.discard(key)
        try:
            import threading
            threading.Thread(target=run, daemon=True).start()
        except Exception:
            Spider._refreshing.discard(key)
    MADOU_TIDS = {"xv|麻豆", "xnxx|madou", "txxx|麻豆", "upornia|麻豆",
                  "hdzog|麻豆", "eporner|madou"}
    KEEP_MADOU = re.compile(
        r"madou|model\s?media|麻豆|\bMD[-WP]|\bMDCM\b|\bMDX[- ]|\bMDSR\b|\bMKY[- ]|\bMDHT\b|\bMAD[- ]\d|\bBLX[- ]\d",
        re.I)
    BRAND_KEEP = {
        "xv|Jelly Media": re.compile(r"jelly\s?media|天美", re.I),
        "xnxx|Jelly Media": re.compile(r"jelly\s?media|天美", re.I),
        "eporner|糖心": re.compile(r"糖心", re.I),
        "eporner|玩偶姐姐": re.compile(r"玩偶姐姐|hong\s?kong\s?doll", re.I),
    }
    def _apply_filters(self, tid, site, path, vids):
        if tid in self.MADOU_TIDS or tid in self.BRAND_KEEP:
            _keep = self.KEEP_MADOU if tid in self.MADOU_TIDS else self.BRAND_KEEP[tid]
            def _dur_ok(v):
                r = v.get("vod_remarks") or ""
                mm = re.search(r"(\d+)\s*min", r)
                if mm:
                    return int(mm.group(1)) >= 4
                mm = re.search(r"(\d+):(\d{2})(?::(\d{2}))?\s*$", r)
                if mm:
                    sec = int(mm.group(1)) * 3600 + int(mm.group(2)) * 60 + int(mm.group(3))\
                        if mm.group(3) else int(mm.group(1)) * 60 + int(mm.group(2))
                    return sec >= 240
                return True
            return [v for v in vids if _keep.search(v["vod_name"])
                    and "trailer" not in v["vod_name"].lower()
                    and "预告" not in v["vod_name"] and _dur_ok(v)]
        if tid in self.CN_TIDS:
            kept = [v for v in vids if self.KEEP_CN.search(v["vod_name"])
                    and not self.DROP_NONCN.search(v["vod_name"])]
            return kept if len(kept) >= 5 else vids
        if tid in self.TEENXY_COUNTRY_FILTER:
            pat = re.compile(self.TEENXY_COUNTRY_FILTER[tid], re.I)
            return [v for v in vids if pat.search(v["vod_name"])]
        if site == "xv" and path in self.XV_COUNTRY_FILTER:
            pat = re.compile(self.XV_COUNTRY_FILTER[path], re.I)
            kept = [v for v in vids if pat.search(v["vod_name"])]
            return kept if len(kept) >= 8 else vids
        if "masturbation" in tid or tid == "teenxy|fingering":
            pat = re.compile(r"masturbat|fingering|dildo|vibrator|clit|solo|joi|"
                             r"rub(bing)? (her|my|pussy|clit)|touch(ing)? (her|my)self|"
                             r"pussy play|手淫|自慰|扣逼", re.I)
            drop = re.compile(r"\bfuck|\bcock\b|sex with|blowjob|\bbj\b", re.I)
            strong = re.compile(r"masturbat|fingering|手淫|自慰|扣逼", re.I)
            return [v for v in vids if pat.search(v["vod_name"])
                    and (strong.search(v["vod_name"]) or not drop.search(v["vod_name"]))]
        if tid == "xv|black stockings":
            return [v for v in vids if "blacked" not in v["vod_name"].lower()]
        return vids
    def _aijiao_list(self, page, path):
        if (path or "").startswith("tag:"):
            base = "https://aijiaox.com/tag/%s/" % quote(path[4:])
        else:
            base = "https://aijiaox.com/category/%s/" % quote(path or "madouchuanmei")
        url = base if page <= 1 else base + "%d/" % page
        text = self._fetch_race(url, "https://aijiaox.com/", marker="VideoObject", minlen=5000, n=2, timeout=5)
        pics = re.findall(r'[xz]-image-loader-url="(https://[^"]+)"', text or "") or\
            re.findall(r'data-fallback-src="(https://pic\.[^"]+)"', text or "")
        out = []
        for i, (name, wurl, pic, dh, dm, ds) in enumerate(re.findall(
                r'"@type":\s*"VideoObject".*?"name":\s*"([^"]+)".*?"url":\s*"(https://aijiaox\.com/watch/[^"]+)".*?"thumbnailUrl":\s*"([^"]+)".*?"duration":\s*"PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?"',
                text or "", re.S)):
            sec = int(dh or 0) * 3600 + int(dm or 0) * 60 + int(ds or 0)
            raw_pic = (pics[i] if i < len(pics) else pic).replace("&amp;", "&")
            out.append({"vod_id": wurl, "vod_name": self._clean(name),
                        "vod_pic": self._aijiao_pic(raw_pic),
                        "vod_remarks": "爱交 %d:%02d" % (sec // 60, sec % 60) if sec else "爱交"})
        return out
    def _proxy_base(self):
        proxy = ""
        if hasattr(self, "getProxyUrl"):
            try:
                proxy = self.getProxyUrl() or ""
            except Exception:
                proxy = ""
        if not proxy:
            proxy = "http://127.0.0.1:9978/proxy?do=py"
        if "siteKey=" not in proxy:
            proxy += ("&" if "?" in proxy else "?") + "siteKey=baoyu"
        return proxy
    def _aijiao_pic(self, url):
        proxy = self._proxy_base()
        sep = "&" if "?" in proxy else "?"
        return "%s%surl=%s&type=img" % (
            proxy, sep, quote(base64.b64encode(url.encode()).decode()))
    _aes_tables = None
    @staticmethod
    def _aes_cbc_decrypt(data, key=b"f5d965df75336270", iv=b"97b60394abc2fbe1"):
        try:
            from Crypto.Cipher import AES
            return AES.new(key, AES.MODE_CBC, iv).decrypt(data[:len(data) // 16 * 16])
        except Exception:
            pass
        sbox = list(bytes.fromhex(
            "637c777bf26b6fc53001672bfed7ab76ca82c97dfa5947f0add4a2af9ca472c0"
            "b7fd9326363ff7cc34a5e5f171d8311504c723c31896059a071280e2eb27b275"
            "09832c1a1b6e5aa0523bd6b329e32f8453d100ed20fcb15b6acbbe394a4c58cf"
            "d0efaafb434d338545f9027f503c9fa851a3408f929d38f5bcb6da2110fff3d2"
            "cd0c13ec5f974417c4a77e3d645d197360814fdc222a908846eeb814de5e0bdb"
            "e0323a0a4906245cc2d3ac629195e479e7c8376d8dd54ea96c56f4ea657aae08"
            "ba78252e1ca6b4c6e8dd741f4bbd8b8a703eb5664803f60e613557b986c11d9e"
            "e1f8981169d98e949b1e87e9ce5528df8ca1890dbfe6426841992d0fb054bb16"))
        inv = [0] * 256
        for i, v in enumerate(sbox):
            inv[v] = i
        w = list(key)
        rcon = 1
        while len(w) < 176:
            t = w[-4:]
            if len(w) % 16 == 0:
                t = [sbox[t[1]] ^ rcon, sbox[t[2]], sbox[t[3]], sbox[t[0]]]
                rcon = ((rcon << 1) ^ (0x1B if rcon & 0x80 else 0)) & 0xFF
            for b in t:
                w.append(w[-16] ^ b)
        def _mul_table(b):
            tab = []
            for a in range(256):
                r, x, y = 0, a, b
                while y:
                    if y & 1:
                        r ^= x
                    x = ((x << 1) ^ (0x1B if x & 0x80 else 0)) & 0xFF
                    y >>= 1
                tab.append(r)
            return tab
        m9, m11, m13, m14 = (_mul_table(b) for b in (9, 11, 13, 14))
        out = bytearray()
        prev = list(iv)
        for off in range(0, len(data) - 15, 16):
            st = list(data[off:off + 16])
            for rnd in range(10, 0, -1):
                rk = w[rnd * 16:rnd * 16 + 16]
                st = [st[i] ^ rk[i] for i in range(16)]
                if rnd < 10:
                    for c in range(4):
                        a0, a1, a2, a3 = st[c * 4:c * 4 + 4]
                        st[c * 4:c * 4 + 4] = [
                            m14[a0] ^ m11[a1] ^ m13[a2] ^ m9[a3],
                            m9[a0] ^ m14[a1] ^ m11[a2] ^ m13[a3],
                            m13[a0] ^ m9[a1] ^ m14[a2] ^ m11[a3],
                            m11[a0] ^ m13[a1] ^ m9[a2] ^ m14[a3]]
                st = [st[((i // 4 - i % 4) % 4) * 4 + i % 4] for i in range(16)]
                st = [inv[b] for b in st]
            st = [st[i] ^ w[i] ^ prev[i] for i in range(16)]
            out += bytes(st)
            prev = list(data[off:off + 16])
        return bytes(out)
    def _aijiao_play(self, page):
        slug = page.rstrip("/").split("/")[-1]
        text = self._fetch("https://aijiaox.com/embed/%s/" % slug,
                           "https://aijiaox.com/", timeout=8, minlen=500)
        mm = re.search(r'data-video_id="(\d+)"', text or "")
        if not mm:
            text = self._fetch(page, "https://aijiaox.com/", timeout=8, minlen=5000)
            mm = re.search(r'data-video_id="(\d+)"', text or "")
        if not mm:
            return ""
        def _post():
            sess = self._session(new=True)
            r = sess.post("https://aijiaox.com/videos/%s/playback" % mm.group(1),
                          headers={"User-Agent": self.UA, "Referer": page,
                                   "Content-Type": "application/json",
                                   "Accept": "application/json",
                                   "Origin": "https://aijiaox.com"},
                          data="{}", timeout=(3, 10))
            data = (r.json() or {}).get("data") or {}
            return (data.get("streams") or {}).get("main") or ""
        try:
            from concurrent.futures import ThreadPoolExecutor, as_completed
            ex = ThreadPoolExecutor(max_workers=3)
            futs = [ex.submit(_post) for _ in range(3)]
            try:
                for f in as_completed(futs, timeout=11):
                    try:
                        url = f.result()
                    except Exception:
                        url = ""
                    if url:
                        ex.shutdown(wait=False, cancel_futures=True)
                        return url
            except Exception:
                pass
            ex.shutdown(wait=False, cancel_futures=True)
        except Exception:
            pass
        return ""
    def _category_once(self, tid, page):
        tid = tid or "teenxy|search/Nikia"
        site, _, path = tid.partition("|")
        vids = []
        _end = False
        try:
            if site == "nikia":
                def _light_tube(st, pg, key):
                    _name, _host = self.TUBE[st]
                    if st == "eporner":
                        _txt = self._fetch("https://www.eporner.com/search/%s/%d/" % (quote(key), pg),
                                           _host + "/", timeout=4)
                    else:
                        _txt = self._fetch(self._tube_url(st, pg, key), _host + "/", timeout=4,
                                           ua=self.DUA if st == "xhamster" else self.UA)
                    return self._parse_tube(_txt, st)
                jobs = [
                    lambda: self._parse_teenxy(self._fetch(
                        self.HOST + "/search/Nikia/", self.HOST + "/", timeout=4)),
                    lambda: self._parse_teenxy(self._fetch(
                        self.HOST + "/search/Nikia%20WOWGIRLS/", self.HOST + "/", timeout=4)),
                    lambda: self._parse_teenxy(self._fetch(
                        self.HOST + "/search/Nikia/new/", self.HOST + "/", timeout=4)),
                    lambda: self._parse_porntrex(self._fetch(
                        "https://www.porntrex.com/search/Nikia/",
                        "https://www.porntrex.com/", timeout=4)),
                    lambda: self._parse_xv(self._fetch(
                        "https://www.xvideos.com/?k=Nikia+WOWGIRLS&p=0",
                        "https://www.xvideos.com/", timeout=4),
                        "https://www.xvideos.com", "XVideos"),
                    lambda: self._parse_xv(self._fetch(
                        "https://www.xvideos.com/?k=Nikia&p=0",
                        "https://www.xvideos.com/", timeout=4),
                        "https://www.xvideos.com", "XVideos"),
                    lambda: self._parse_xv(self._fetch(
                        "https://www.xvideos.com/?k=Nikia&p=1",
                        "https://www.xvideos.com/", timeout=4),
                        "https://www.xvideos.com", "XVideos"),
                    lambda: self._parse_xv(self._fetch(
                        "https://www.xnxx.com/search/Nikia/0",
                        "https://www.xnxx.com/", timeout=4),
                        "https://www.xnxx.com", "XNXX"),
                    lambda: self._parse_xv(self._fetch(
                        "https://www.xnxx.com/search/Nikia+WOWGIRLS/0",
                        "https://www.xnxx.com/", timeout=4),
                        "https://www.xnxx.com", "XNXX"),
                    lambda: self._parse_ph(self._fetch(
                        "https://www.pornhub.com/video/search?search=Nikia&page=1",
                        "https://www.pornhub.com/", ua=self.DUA, timeout=4)),
                    lambda: self._beeg_list(1, "nikia"),
                ] + [(lambda st=st: _light_tube(st, 1, "Nikia")) for st in self.TUBE] + [
                    lambda: _light_tube("xhamster", 2, "Nikia"),
                    lambda: _light_tube("youporn", 1, "Nikia Moore"),
                    lambda: _light_tube("eporner", 2, "Nikia"),
                ] + [(lambda h=h, l=l: self._txxx_list(1, key="Nikia", host=h, label=l))
                     for h, l in (("txxx.com", "TXXX"), ("hclips.com", "HClips"),
                                  ("upornia.com", "Upornia"), ("hdzog.com", "HDZog"))] + [
                    lambda: self._txxx_list(2, key="Nikia", host="upornia.com", label="Upornia"),
                ]
                pool = []
                try:
                    from concurrent.futures import ThreadPoolExecutor, as_completed
                    ex = ThreadPoolExecutor(max_workers=8)
                    futs = [ex.submit(j) for j in jobs]
                    _t0 = time.time()
                    try:
                        for f in as_completed(futs, timeout=6):
                            try:
                                pool += f.result() or []
                            except Exception:
                                pass
                            if time.time() - _t0 > 3.2 and len(pool) > 350:
                                break
                            if time.time() - _t0 > 4.5 and len(pool) >= 40:
                                break
                    except Exception:
                        pass
                    ex.shutdown(wait=False, cancel_futures=True)
                except Exception:
                    pass
                def _nikia_ok(v):
                    name = v.get("vod_name") or ""
                    low = name.lower()
                    m = re.search(r"\bnikia\b", low)
                    return bool(m and v.get("vod_pic") and len(name) <= 95 and m.start() <= 70)
                pool = [v for v in pool if _nikia_ok(v)]
                def _norm(name):
                    s = re.sub(r"[^a-z0-9 ]", " ", (name or "").lower())
                    s = re.sub(r"\b(wowgirls|promo|hottest|goldie|baby|full|hd|18|the|a|an)\b", " ", s)
                    return re.sub(r"\s+", " ", s).strip()
                def _rank(v):
                    low = v["vod_name"].lower()
                    return (0 if "wowgirls" in low else
                            1 if any(w in low for w in ("metart", "sexart", "hegre", "femjoy", "rylsky")) else 2)
                pool.sort(key=_rank)
                _seen_name, _dedup = set(), []
                for v in pool:
                    _k = _norm(v["vod_name"])
                    if _k and _k in _seen_name:
                        continue
                    _seen_name.add(_k)
                    _dedup.append(v)
                vids = _dedup
                _end = True
            elif site == "xv":
                if path == "home":
                    url = "https://www.xvideos.com/" if page <= 1 else\
                        "https://www.xvideos.com/new/%d" % (page - 1)
                else:
                    url = "https://www.xvideos.com/?k=%s&p=%d" % (quote(path), page - 1)
                vids = self._parse_xv(self._fetch_race(url, "https://www.xvideos.com/", marker="thumb-block"),
                                      "https://www.xvideos.com", "XVideos")
            elif site == "xnxx":
                if path == "all":
                    url = "https://www.xnxx.com/search/a/%d" % (page - 1)
                elif path == "home":
                    url = "https://www.xnxx.com/best/2026-12" if page <= 1 else\
                        "https://www.xnxx.com/search/asian/%d" % (page - 1)
                else:
                    url = "https://www.xnxx.com/search/%s/%d" % (quote(path), page - 1)
                vids = self._parse_xv(self._fetch_race(url, "https://www.xnxx.com/", marker="thumb-block"),
                                      "https://www.xnxx.com", "XNXX")
            elif site == "porntrex":
                base = "https://www.porntrex.com/" + path.strip("/") + "/"
                url = base if page <= 1 else base + "%d/" % page
                vids = self._parse_porntrex(self._fetch_race(url, "https://www.porntrex.com/", marker="video-item"))
            elif site == "ph":
                if path == "new":
                    url = "https://www.pornhub.com/video?o=cm&page=%d" % page
                elif path == "asian":
                    url = "https://www.pornhub.com/video?c=1&page=%d" % page
                elif path.startswith("search/"):
                    url = "https://www.pornhub.com/video/search?search=%s&page=%d" % (
                        quote(path[7:]), page)
                elif path.startswith("channel/"):
                    url = "https://www.pornhub.com/channels/%s?page=%d" % (path[8:], page)
                else:
                    url = "https://www.pornhub.com/video?o=mv&page=%d" % page
                vids = self._parse_ph(self._fetch_race(url, "https://www.pornhub.com/", marker="pcVideoListItem", ua=self.DUA))
            elif site in ("txxx", "hclips", "upornia", "hdzog"):
                hosts = {"txxx": ("txxx.com", "TXXX"), "hclips": ("hclips.com", "HClips"),
                         "upornia": ("upornia.com", "Upornia"), "hdzog": ("hdzog.com", "HDZog")}
                h, label = hosts[site]
                if path == "new":
                    vids = self._txxx_list(page, host=h, label=label)
                elif path == "asian":
                    vids = self._txxx_list(page, asian=True, host=h, label=label)
                else:
                    vids = self._txxx_list(page, key=path, host=h, label=label)
            elif site == "aijiao":
                vids = self._aijiao_list(page, path)
            elif site == "beeg":
                vids = self._beeg_list(page, path or "index")
            elif site == "cb":
                vids = self._cb_list(page, path or "all")
            elif site == "sc":
                vids = self._sc_list(page, path or "all")
            elif site in self.TUBE:
                if path == "new":
                    vids = self._tube_list(site, page)
                else:
                    vids = self._tube_list(site, page, key=path)
            elif site == "javtiful":
                vids = self._javtiful_list(page, path)
            elif site == "av123":
                vids = self._av123_list(page, path)
            elif site == "sexvid":
                vids = self._sexvid_list(page, path)
            elif site == "zbporn":
                vids = self._zbporn_list(page, path)
            elif site == "korean":
                vids = self._korean_list(page, path)
            elif site == "porndig":
                vids = self._porndig_list(page, path)
            elif tid in self.TEENXY_COLD_MERGE:
                _term, _pat = self.TEENXY_COLD_MERGE[tid]
                _end = True
                if page > 1:
                    vids = []
                else:
                    def _light(st, pg):
                        _n, _h = self.TUBE[st]
                        if st == "eporner":
                            _txt = self._fetch("https://www.eporner.com/search/%s/%d/" % (quote(_term), pg),
                                               _h + "/", timeout=5)
                        else:
                            _txt = self._fetch(self._tube_url(st, pg, _term), _h + "/", timeout=5,
                                               ua=self.DUA if st == "xhamster" else self.UA)
                        return self._parse_tube(_txt, st)
                    def _teenxy_q(q):
                        txt, fin, st = self._fetch_full(
                            "%s/search/%s/" % (self.HOST, quote(q)), self.HOST + "/", timeout=5)
                        if fin.rstrip("/").endswith("/404") or "404 Not Found" in txt:
                            return []
                        return self._parse_teenxy(txt)
                    _jobs = [lambda: _teenxy_q(q) for q in self.TEENXY_MERGE.get(tid, [_term])] + [
                        lambda: self._parse_xv(self._fetch(
                            "https://www.xvideos.com/?k=%s&p=0" % quote(_term),
                            "https://www.xvideos.com/", timeout=5), "https://www.xvideos.com", "XVideos"),
                        lambda: self._parse_xv(self._fetch(
                            "https://www.xvideos.com/?k=%s&p=1" % quote(_term),
                            "https://www.xvideos.com/", timeout=5), "https://www.xvideos.com", "XVideos"),
                        lambda: self._parse_xv(self._fetch(
                            "https://www.xnxx.com/search/%s/0" % quote(_term),
                            "https://www.xnxx.com/", timeout=5), "https://www.xnxx.com", "XNXX"),
                        lambda: self._parse_ph(self._fetch(
                            "https://www.pornhub.com/video/search?search=%s&page=1" % quote(_term),
                            "https://www.pornhub.com/", ua=self.DUA, timeout=5)),
                        lambda: self._beeg_list(1, _term.replace(" ", "-")),
                        lambda: self._txxx_list(1, key=_term, host="txxx.com", label="TXXX"),
                    ] + [(lambda st=st, pg=pg: _light(st, pg))
                         for st, pg in (("eporner", 1), ("eporner", 2), ("pornone", 1),
                                        ("youporn", 1), ("redtube", 1), ("tube8", 1),
                                        ("thumbzilla", 1))]
                    _parts = [[] for _ in _jobs]
                    try:
                        from concurrent.futures import ThreadPoolExecutor, as_completed
                        ex = ThreadPoolExecutor(max_workers=6)
                        fut_map = {ex.submit(j): i for i, j in enumerate(_jobs)}
                        _t0 = time.time()
                        try:
                            for f in as_completed(fut_map, timeout=8):
                                try:
                                    _parts[fut_map[f]] = f.result() or []
                                except Exception:
                                    pass
                                if time.time() - _t0 > 3.5 and sum(len(x) for x in _parts) > 170:
                                    break
                        except Exception:
                            pass
                        ex.shutdown(wait=False, cancel_futures=True)
                    except Exception:
                        pass
                    _pat_re = re.compile(_pat, re.I)
                    _seen_name = set()
                    for part in _parts:
                        for v in part:
                            name = v.get("vod_name") or ""
                            if not _pat_re.search(name):
                                continue
                            _k = re.sub(r"[^a-z0-9 ]", " ", name.lower())
                            _k = re.sub(r"\s+", " ", _k).strip()
                            if _k and _k in _seen_name:
                                continue
                            _seen_name.add(_k)
                            vids.append(v)
            elif tid in self.TEENXY_MERGE:
                _end = True
                if page > 1:
                    vids = []
                else:
                    def _q(q):
                        txt, fin, st = self._fetch_full(
                            "%s/search/%s/" % (self.HOST, quote(q)), self.HOST + "/")
                        if fin.rstrip("/").endswith("/404") or "404 Not Found" in txt:
                            return []
                        return self._parse_teenxy(txt)
                    try:
                        from concurrent.futures import ThreadPoolExecutor, as_completed
                        ex = ThreadPoolExecutor(max_workers=8)
                        futs = [ex.submit(_q, q) for q in self.TEENXY_MERGE[tid]]
                        try:
                            for f in as_completed(futs, timeout=6):
                                try:
                                    vids += f.result() or []
                                except Exception:
                                    pass
                        except Exception:
                            pass
                        ex.shutdown(wait=False, cancel_futures=True)
                    except Exception:
                        for q in self.TEENXY_MERGE[tid]:
                            vids += _q(q)
            else:
                path = (path or "search/Nikia").strip("/")
                url = "%s/%s/" % (self.HOST, path) if page <= 1 else\
                    "%s/%s/%d/" % (self.HOST, path, page)
                text, final, status = self._fetch_full(url, self.HOST + "/")
                if status == 404 or final.rstrip("/").endswith("/404")\
                        or "404 Not Found" in text or "Best teens of the week" in text:
                    vids = []
                    _end = True
                elif page > 1 and not final.rstrip("/").endswith("/%s/%d" % (path, page)):
                    vids = []
                    _end = True
                else:
                    vids = self._parse_teenxy(text)
        except Exception:
            vids = []
        seen, seen_pic, uniq = set(), set(), []
        for v in vids:
            if v.get("vod_id") in seen:
                continue
            seen.add(v.get("vod_id"))
            pic = v.get("vod_pic") or ""
            if pic and pic in seen_pic:
                continue
            if pic:
                seen_pic.add(pic)
            uniq.append(v)
        vids = self._apply_filters(tid, site, path, uniq)
        pagecount = 999
        if site == "nikia" or tid in self.TEENXY_MERGE or tid in self.TEENXY_COLD_MERGE or tid == "cb|chinese":
            pagecount = 1
        if tid == "cb|chinese":
            _end = True
        if not vids:
            pagecount = 999 if not _end else max(1, page - 1)
        elif page > 1:
            prev = Spider._cache.get("cat|%s|%s" % (tid, page - 1))
            if prev and prev[1].get("list"):
                prev_ids = {v["vod_id"] for v in prev[1]["list"]}
                if all(v["vod_id"] in prev_ids for v in vids):
                    vids, pagecount, _end = [], page - 1, True
        return {"list": vids, "page": page, "pagecount": pagecount, "_end": _end,
                "limit": 60, "total": 999999 if vids else 0}
    def _quality_lines(self, page, text=""):
        p = page or ""
        if p.startswith(("cb|", "sc|")):
            return [("720P", "720"), ("1080P", "1080"), ("480P", "480")]
        if "sunporno.com" in p:
            return [("480P", "480")]
        if any(h in p for h in ("xvideos.com", "xnxx.com")):
            return [("480P", "480"), ("360P省流", "360")]
        if any(h in p for h in ("txxx.com", "hclips.com", "upornia.com", "hdzog.com", "pornzog.com")):
            return [("720P", "720")]
        if "aijiaox.com" in p:
            return [("正片单档", "720")]
        if "teenxy.com" in p:
            return [("正片单档", "720")]
        if "elitebabes.com" in p:
            return [("720P预览4分钟", "720"), ("360P预览", "360")]
        if "javtiful.com" in p or "123av.com" in p:
            return [("720P", "720")]
        if "sexvid.xxx" in p:
            return [("720P", "720"), ("480P", "480")]
        if "zbporn.com" in p:
            return [("720P", "720"), ("360P省流", "360")]
        if "koreanpornmovie.com" in p:
            return [("正片单档", "720")]
        if "porndig.com" in p:
            return [("720P", "720"), ("1080P", "1080"), ("540P省流", "540")]
        if "eporner.com" in p:
            return [("720P", "720"), ("480P", "480")]
        if "porntrex.com" in p:
            return [("720P", "720"), ("1080P", "1080")]
        if "pornone.com" in p:
            return [("720P官网档", "720"), ("1080P有才真", "1080")]
        if "empflix.com" in p:
            return [("官网单档", "720")]
        if "xhamster.com" in p:
            return [("720P", "720"), ("1080P有才真", "1080"), ("480P", "480")]
        return [("720P", "720"), ("1080P", "1080"), ("480P", "480")]
    def _detail_pic(self, page, pic):
        cached = Spider._pic_cache.get(page) or ""
        u = cached or self._shrink_pic(pic)
        if "pornone.com" in (page or "") and u:
            return re.sub(r"/d(\d+\.jpg)", r"/b\1", u)
        if str(page).startswith("sc|") and "-thumb-big" in u:
            return u.replace("-thumb-big", "")
        return u
    def detailContent(self, ids):
        Spider._bg_pause_until = time.time() + 20
        page = ids[0] if ids else self.HOST + "/search/Nikia/"
        _dk = "detail|" + str(page)
        _hit = Spider._cache.get(_dk)
        if _hit and time.time() - _hit[0] < 1200:
            if not str(page).startswith(("cb|", "sc|")):
                try:
                    import threading as _th
                    _pp = _hit[1]["list"][0]["vod_play_url"].split("$$$")[0]
                    _ff = _hit[1]["list"][0]["vod_play_from"].split("$$$")[0]
                    _th.Thread(target=lambda: self.playerContent(_ff, _pp.split("$", 1)[1], []),
                               daemon=True).start()
                except Exception:
                    pass
            return _hit[1]
        title, pic, page_text = "", "", ""
        if page.startswith("beeg|"):
            title = "Beeg视频 " + page[5:]
        elif page.startswith("cb|"):
            title = page[3:] + " 直播间"
        elif page.startswith("sc|"):
            title = page[3:] + " 直播间"
        elif page in Spider._pic_cache:
            title = Spider._title_cache.get(page) or\
                page.rstrip("/").split("/")[-1].replace("-", " ").replace("_", " ").strip() or "视频"
            pic = Spider._pic_cache.get(page) or ""
        else:
            title = page.rstrip("/").split("/")[-1].replace("-", " ").replace("_", " ").strip() or "视频"
            try:
                ua = self.DUA if any(h in page for h in ("pornhub.com", "xhamster.com")) else self.UA
                if any(h in page for h in ("xvideos.com", "xnxx.com")):
                    text = self._fetch(page, page, ua=ua, tries=2, marker="setVideoHLS", timeout=3)
                else:
                    text = self._fetch(page, page, ua=ua, tries=1, minlen=2000, timeout=3)
                page_text = text or ""
                t = re.search(r'property="og:title" content="([^"]+)"', text or "")
                if t and not any(w in t.group(1).lower() for w in self.BLOCK_WORDS):
                    title = self._clean(t.group(1))
                pm = re.search(r'property="og:image" content="([^"]+)"', text or "")
                if pm and ".svg" not in pm.group(1):
                    pic = pm.group(1).replace("&amp;", "&")
            except Exception:
                pass
        lines = self._quality_lines(page, page_text)
        _site = ""
        for _h, _n in (("aijiaox.com", "爱交"), ("teenxy.com", "TEENXY"), ("xvideos.com", "XVideos"),
                       ("xnxx.com", "XNXX"), ("pornhub.com", "Pornhub"),
                       ("porntrex.com", "Porntrex"), ("youporn.com", "YouPorn"),
                       ("redtube.com", "RedTube"), ("tube8.com", "Tube8"),
                       ("thumbzilla.com", "Thumbzilla"), ("xhamster.com", "xHamster"),
                       ("elitebabes.com", "EliteBabes"), ("eporner.com", "Eporner"),
                       ("empflix.com", "EmpFlix"), ("pornone.com", "PornOne"),
                       ("sunporno.com", "SunPorno"), ("pornzog.com", "PornZog"),
                       ("rule34video.com", "Rule34"), ("txxx.com", "TXXX"),
                       ("hclips.com", "HClips"), ("upornia.com", "Upornia"),
                       ("hdzog.com", "HDZog"), ("javtiful.com", "Javtiful"),
                       ("123av.com", "123AV"), ("sexvid.xxx", "Sexvid"),
                       ("zbporn.com", "ZBPorn"), ("koreanpornmovie.com", "韩国粉嫩"),
                       ("porndig.com", "PornDig")):
            if _h in page:
                _site = _n
                break
        if page.startswith("beeg|"):
            _site = "Beeg"
        _line_names = "/".join(n for n, _q in lines)
        _res = {"list": [{
            "vod_id": page, "vod_name": title[:80],
            "vod_pic": self._detail_pic(page, pic),
            "vod_remarks": (_site + " " if _site else "") + _line_names + "可选",
            "vod_actor": "",
            "vod_content": "画质线路：" + _line_names + "（默认第一条720P/最高档，点上方线路切换画质；官网有哪档给哪档）",
            "vod_play_from": "$$$".join(n for n, _q in lines),
            "vod_play_url": "$$$".join("%s$%s|%s" % (n, page, q) for n, q in lines),
        }]}
        self._cache_put(_dk, _res)
        if not str(page).startswith(("cb|", "sc|")):
            try:
                import threading
                _part = _res["list"][0]["vod_play_url"].split("$$$")[0]
                _flag = _res["list"][0]["vod_play_from"].split("$$$")[0]
                _all_parts = _res["list"][0]["vod_play_url"].split("$$$")
                _all_flags = _res["list"][0]["vod_play_from"].split("$$$")
                def _preparse(parts=_all_parts, flags=_all_flags):
                    for _i, part in enumerate(parts[:2]):
                        try:
                            _f, _r = part.split("$", 1)
                            self.playerContent(flags[_i] if _i < len(flags) else flags[0], _r, [])
                        except Exception:
                            pass
                threading.Thread(target=_preparse, daemon=True).start()
            except Exception:
                pass
        return _res
    def searchContent(self, key, quick, pg="1"):
        key = (key or "").strip()
        if not key:
            return {"list": [], "page": 1, "pagecount": 1, "limit": 60, "total": 0}
        try:
            spage = max(1, int(pg))
        except Exception:
            spage = 1
        if spage > 1:
            _hit = Spider._cache.get("search|%s" % key.lower())
            if _hit and time.time() - _hit[0] < 300:
                _all = _hit[1]
                return {"list": _all[(spage - 1) * 10:spage * 10], "page": spage,
                        "pagecount": max(spage, (len(_all) + 9) // 10),
                        "limit": 10, "total": len(_all)}
            spage = 1
        _en_map = {"中国": "chinese", "亚洲": "asian", "日本": "japanese", "韩国": "korean",
                   "泰国": "thai", "麻豆": "madou", "天美": "tianmei", "糖心": "tangxin",
                   "探花": "chinese", "自慰": "masturbation", "女同": "lesbian",
                   "人妖": "shemale", "双人": "couple", "孕妇": "pregnant", "丝袜": "stockings",
                   "按摩": "massage", "自拍": "amateur", "黑人": "ebony", "俄罗斯": "russian"}
        ekey = _en_map.get(key, key)
        _aijiao_map = {"麻豆": "madouchuanmei", "麻豆传媒": "madouchuanmei",
                       "天美": "tianmeichuanmei", "糖心": "tangxin", "糖心Vlog": "tangxin",
                       "饼干姐姐": "bingganjiejie", "玩偶姐姐": "hongkongdoll",
                       "中国": "tag:中国", "亚洲": "tag:亚洲"}
        aijiao_path = _aijiao_map.get(key, "tag:" + key)
        def job_teenxy():
            url = "%s/search/%s/" % (self.HOST, quote(ekey))
            text, final, status = self._fetch_full(url, self.HOST + "/", timeout=5)
            if status == 404 or final.rstrip("/").endswith("/404")\
                    or "404 Not Found" in text or "Best teens of the week" in text:
                return []
            return self._parse_teenxy(text)
        def job_tube(site):
            _name, host = self.TUBE[site]
            url = self._tube_url(site, 1, ekey)
            text = self._fetch(url, host + "/", timeout=5,
                               ua=self.DUA if site == "xhamster" else self.UA)
            items = self._parse_tube(text, site)
            if not items and site == "eporner":
                text = self._fetch("https://www.eporner.com/search/%s/1/" % quote(ekey),
                                   host + "/", timeout=5)
                items = self._parse_tube(text, site)
            return items
        def job_txxx(host, label):
            url = ("https://%s/api/videos2.php?params=86400/str/relevance/60/search..1.all..&s=%s"
                   % (host, quote(key)))
            raw = self._fetch(url, "https://%s/" % host, timeout=5)
            try:
                data = json.loads(raw)
            except Exception:
                return []
            items = []
            for v in data.get("videos") or []:
                title = self._clean(v.get("title") or "")
                if (v.get("duration") or "") in ("07:59", "08:00"):
                    continue
                if title and not any(w in title.lower() for w in self.BLOCK_WORDS):
                    items.append({"vod_id": "https://%s/videos/%s/%s/" % (host, v.get("video_id"), v.get("dir") or ""),
                                  "vod_name": title, "vod_pic": v.get("scr") or "",
                                  "vod_remarks": (label + " " + (v.get("duration") or "")).strip()})
            return items
        jobs = [
            lambda: self._aijiao_list(1, aijiao_path) or self._aijiao_list(1, aijiao_path),
            job_teenxy,
            lambda: self._parse_xv(self._fetch(
                "https://www.xvideos.com/?k=%s&p=0" % quote(key),
                "https://www.xvideos.com/", timeout=5), "https://www.xvideos.com", "XVideos"),
            lambda: self._parse_xv(self._fetch(
                "https://www.xnxx.com/search/%s/0" % quote(key),
                "https://www.xnxx.com/", timeout=5), "https://www.xnxx.com", "XNXX"),
            lambda: self._parse_porntrex(self._fetch(
                "https://www.porntrex.com/search/%s/" % quote(ekey),
                "https://www.porntrex.com/", timeout=5)),
            lambda: self._parse_ph(self._fetch(
                "https://www.pornhub.com/video/search?search=%s&page=1" % quote(key),
                "https://www.pornhub.com/", ua=self.DUA, timeout=5)),
            lambda: self._beeg_list(1, re.sub(r"\s+", "-", ekey.lower())),
            lambda: self._cb_list(1, "search:" + ekey),
            lambda: self._sc_list(1, "search:" + ekey),
            lambda: self._javtiful_list(1, "search?q=" + quote(ekey)),
            lambda: self._av123_list(1, "search?keyword=" + quote(ekey)),
            lambda: self._sexvid_list(1, "s/" + quote(ekey)),
            lambda: self._zbporn_list(1, "search/" + quote(ekey)),
            lambda: self._korean_search(ekey),
            lambda: self._porndig_list(1, "videos/s=" + quote(ekey)),
        ] + [(lambda s=site: job_tube(s)) for site in self.TUBE]\
            + [(lambda h=h, l=l: job_txxx(h, l))
               for h, l in (("txxx.com", "TXXX"), ("hclips.com", "HClips"),
                            ("upornia.com", "Upornia"), ("hdzog.com", "HDZog"))]
        results = [[] for _ in jobs]
        try:
            from concurrent.futures import ThreadPoolExecutor, as_completed
            ex = ThreadPoolExecutor(max_workers=25)
            fut_map = {ex.submit(j): i for i, j in enumerate(jobs)}
            _done, _t0 = 0, time.time()
            try:
                for f in as_completed(fut_map, timeout=8):
                    try:
                        results[fut_map[f]] = (f.result() or [])[:12]
                    except Exception:
                        results[fut_map[f]] = []
                    _done += 1
                    if _done >= 27 or (_done >= 24 and time.time() - _t0 >= 6):
                        break
            except Exception:
                pass
            ex.shutdown(wait=False, cancel_futures=True)
        except Exception:
            for i, j in enumerate(jobs):
                try:
                    results[i] = j() or []
                except Exception:
                    results[i] = []
        vids, seen, seen_pic = [], set(), set()
        for idx in range(12):
            for part in results:
                if idx >= len(part):
                    continue
                v = part[idx]
                if v.get("vod_id") in seen or self._is_short(v):
                    continue
                pic = v.get("vod_pic") or ""
                if pic and pic in seen_pic:
                    continue
                seen.add(v.get("vod_id"))
                if pic:
                    seen_pic.add(pic)
                vids.append(v)
        vids = self._shrink_list(vids, prio=0)
        self._pic_wait([Spider._pic_raw.get(v["vod_pic"], "") for v in vids[:10]], 0.6)
        self._cache_put("search|%s" % key.lower(), vids)
        return {"list": vids[:10], "page": 1,
                "pagecount": max(1, (len(vids) + 9) // 10),
                "limit": 10, "total": len(vids)}
    def _direct_url(self, page_url, quality="720"):
        if self.isVideoFormat(page_url):
            return page_url
        text = self._fetch_race(page_url, page_url, minlen=2000, n=2)
        text = (text or "").replace("\\/", "/").replace("&amp;", "&")
        found = []
        for pat in [r'''(?:file|src|url|video_url|source)\s*[:=]\s*["']([^"']+\.(?:mp4|m3u8)[^"']*)["']''',
                    r'''["'](https?://[^"']+\.(?:mp4|m3u8)[^"']*)["']''']:
            for m in re.findall(pat, text, re.I):
                m = m.split(" ")[0].strip("\"'").replace("&#038;", "&")
                low = m.lower()
                if ".mp4/" in low and ".mp4/?" not in low and "get_file" not in low:
                    continue
                if any(w in low for w in ("preview", "trailer", "thumb", "_fb.mp4",
                                          "gallery", "plain/rs:fit", ".mp4.jpg")):
                    continue
                if low.split("?")[0].endswith((".jpg", ".png", ".webp")):
                    continue
                if m not in found:
                    found.append(m)
        if not found:
            return ""
        def score(u):
            s = 0
            if ".m3u8" in u.lower():
                s -= 10
            if quality in u:
                s -= 5
            return (s, -len(u))
        found.sort(key=score)
        return found[0]
    @staticmethod
    def _want_order(quality):
        try:
            q = int(quality)
        except Exception:
            q = 720
        tiers = [1080, 720, 540, 480, 360, 240]
        return [str(x) for x in [q] + [x for x in tiers if x < q] + [x for x in reversed(tiers) if x > q]]
    def _pick_variant(self, master_url, master_text, quality):
        """解析 master，选目标档 variant；没有该档取最接近的真实档。"""
        variants = []
        lines = (master_text or "").splitlines()
        for i, line in enumerate(lines):
            if line.startswith("#EXT-X-STREAM-INF"):
                res = re.search(r"RESOLUTION=(\d+)x(\d+)", line)
                name = re.search(r'NAME="?([^",]+)', line)
                height = min(int(res.group(1)), int(res.group(2))) if res else 0
                if not height and name:
                    nm = re.search(r"(\d+)", name.group(1))
                    height = int(nm.group(1)) if nm else 0
                for j in range(i + 1, min(i + 3, len(lines))):
                    u = lines[j].strip()
                    if u and not u.startswith("#"):
                        if "h265" not in u.lower() and "hevc" not in u.lower():
                            u = re.sub(r"\.av1\.", ".h264.", u, flags=re.I)
                            variants.append((height, urljoin(master_url, u)))
                        break
        if not variants:
            return master_url
        try:
            want = int(quality)
        except Exception:
            want = 720
        exact = [u for h, u in variants if h == want]
        if exact:
            return exact[0]
        below = [(h, u) for h, u in variants if 0 < h < want]
        if below:
            return max(below)[1]
        above = [(h, u) for h, u in variants if h > want]
        if above:
            return min(above)[1]
        return variants[-1][1]
    _play_locks = {}
    def playerContent(self, flag, id, vipFlags):
        Spider._bg_pause_until = time.time() + 30
        _pk = "play|%s|%s" % (flag, id)
        live = str(id).startswith(("cb|", "sc|"))
        if not live:
            _hit = Spider._cache.get(_pk)
            if _hit and time.time() - _hit[0] < 420:
                return _hit[1]
            _ev = Spider._play_locks.get(_pk)
            if _ev is not None:
                _ev.wait(5)
                _hit = Spider._cache.get(_pk)
                if _hit and time.time() - _hit[0] < 420:
                    return _hit[1]
            import threading
            _ev = threading.Event()
            Spider._play_locks[_pk] = _ev
        try:
            _res = self._player_once(flag, id, vipFlags)
        finally:
            if not live:
                Spider._play_locks.pop(_pk, None)
                _ev.set()
        if _res.get("url") and not live and _res.get("parse") != 1:
            self._cache_put(_pk, _res)
        return _res
    def _player_once(self, flag, id, vipFlags):
        page = id or self.HOST
        quality = "720"
        if "|" in page and not page.startswith(("beeg|", "cb|", "sc|")):
            page, quality = page.rsplit("|", 1)
        elif page.startswith(("beeg|", "cb|", "sc|")) and page.count("|") >= 2:
            page, quality = page.rsplit("|", 1)
        if quality not in ("1080", "720", "540", "480", "360"):
            quality = "720"
        headers = {"User-Agent": self.UA, "Referer": page if page.startswith("http") else self.HOST + "/"}
        def ok(url, hdr=None):
            if url and (".m3u8" in url or "_TPL_" in url or "media=hls" in url) and not page.startswith(("cb|", "sc|")):
                try:
                    _mk = "master|" + url
                    _hit = Spider._cache.get(_mk)
                    if _hit and time.time() - _hit[0] < 420:
                        _mt = _hit[1]
                    else:
                        _mt = self._fetch(url, page if page.startswith("http") else
                                          ("https://beeg.com/" if page.startswith("beeg|") else self.HOST + "/"),
                                          ua=self.DUA, tries=2, timeout=3) or ""
                        if "#EXT-X-STREAM-INF" in _mt:
                            self._cache_put(_mk, _mt)
                    if "#EXT-X-STREAM-INF" in _mt:
                        url = self._pick_variant(url, _mt, quality)
                except Exception:
                    pass
            return {"parse": 0, "jx": 0, "playUrl": "", "url": url, "header": hdr or headers}
        try:
            if page.startswith("beeg|"):
                u = self._beeg_play(page[5:], quality)
                if u:
                    return ok(u, {"User-Agent": self.UA, "Referer": "https://beeg.com/"})
            elif page.startswith("cb|"):
                u = self._cb_play(page[3:], quality)
                if u:
                    return ok(u, {"User-Agent": self.UA, "Referer": "https://chaturbate.com/"})
            elif page.startswith("sc|"):
                u = self._sc_play(page[3:], quality)
                if u:
                    return ok(u, {"User-Agent": self.UA, "Referer": "https://stripchat.com/"})
            elif "xvideos.com" in page or "xnxx.com" in page:
                u = self._xv_play(page, quality)
                if u:
                    return ok(u)
            elif "pornhub.com" in page:
                u = self._ph_play(page, quality)
                if u:
                    return ok(u, {"User-Agent": self.DUA, "Referer": page})
            elif any(h in page for h in ("redtube.com", "youporn.com", "tube8.com", "thumbzilla.com")):
                u = self._mg_play(page, quality)
                if u:
                    return ok(u)
            elif "xhamster.com" in page:
                u = self._xhamster_play(page, quality)
                if u:
                    return ok(u, {"User-Agent": self.DUA, "Referer": page})
            elif "rule34video.com" in page:
                u = self._rule34_play(page, quality)
                if u:
                    return ok(u)
            elif "elitebabes.com" in page:
                u = self._elite_play(page, quality)
                if u:
                    return ok(u)
            elif "eporner.com" in page:
                u = self._eporner_play(page, quality)
                if u:
                    return ok(u)
            elif "empflix.com" in page:
                u = self._empflix_play(page, quality)
                if u:
                    return ok(u, {"User-Agent": self.UA})
            elif "pornone.com" in page:
                u = self._pornone_play(page, quality)
                if u:
                    return ok(u, {"User-Agent": self.UA})
            elif "sunporno.com" in page:
                u = self._sunporno_play(page)
                if u:
                    return ok(u)
            elif "pornzog.com" in page:
                u = self._pornzog_play(page)
                if u:
                    return ok(u, {"User-Agent": self.UA})
            elif "porntrex.com" in page:
                u = self._porntrex_play(page, quality)
                if u:
                    return ok(u)
            elif any(h in page for h in ("txxx.com", "hclips.com", "upornia.com", "hdzog.com",
                                         "videotxxx.com")):
                u = self._txxx_direct(page)
                if u:
                    return ok(u, {"User-Agent": self.UA})
            elif "javtiful.com" in page:
                u = self._javtiful_play(page)
                if u:
                    return ok(u, {"User-Agent": self.DUA, "Referer": "https://javtiful.com/"})
            elif "123av.com" in page:
                u, _ref = self._av123_play(page)
                if u:
                    return ok(u, {"User-Agent": self.DUA, "Referer": _ref})
            elif "sexvid.xxx" in page:
                u = self._kvs_play(page, quality, "https://www.sexvid.xxx/")
                if u:
                    return ok(u, {"User-Agent": self.DUA, "Referer": page})
            elif "zbporn.com" in page:
                u = self._kvs_play(page, quality, "https://zbporn.com/")
                if u:
                    return ok(u, {"User-Agent": self.DUA, "Referer": page})
            elif "koreanpornmovie.com" in page:
                u = self._korean_play(page)
                if u:
                    return ok(u, {"User-Agent": self.DUA, "Referer": page})
            elif "porndig.com" in page:
                u = self._porndig_play(page, quality)
                if u:
                    return ok(u, {"User-Agent": self.DUA, "Referer": page})
            elif "teenxy.com" in page:
                u = self._teenxy_play(page, quality)
                if u:
                    return ok(u)
            elif "aijiaox.com" in page:
                u = self._aijiao_play(page)
                if u:
                    return ok(u, {"User-Agent": self.UA, "Referer": "https://aijiaox.com/"})
        except Exception:
            pass
        if page.startswith(("beeg|", "cb|", "sc|")):
            return {"parse": 1, "jx": 0, "playUrl": "", "url": "", "header": headers}
        direct = self._direct_url(page, quality)
        if direct and direct.startswith("http"):
            return ok(direct)
        return {"parse": 1, "jx": 0, "playUrl": "", "url": page, "header": headers}
    def _xv_play(self, page, quality):
        text = self._fetch_race(page, page, marker="setVideoHLS")
        text = (text or "").replace("\\/", "/")
        m = re.search(r"setVideoHLS\('([^']+)'\)", text)
        if not m:
            m = re.search(r'(https?://[^\s"\'<>]+\.m3u8[^\s"\'<>]*)', text)
            if not m:
                return ""
            master = m.group(1)
        else:
            master = m.group(1)
        return master
    def _ph_play(self, page, quality):
        text = self._fetch_race(page, page, marker=".m3u8", ua=self.DUA)
        text = (text or "").replace("\\/", "/").replace("&amp;", "&")
        urls = sorted(set(re.findall(r'https?://[^\s"\'<>]+\.m3u8[^\s"\'<>]*', text)))
        urls = [u for u in urls if "preview" not in u.lower()]
        if not urls:
            return ""
        master = ""
        for want in self._want_order(quality):
            pick = [u for u in urls if want + "P" in u.upper()]
            if pick:
                master = pick[0]
                break
        master = master or urls[0]
        return master
    def _mg_play(self, page, quality):
        """RedTube/YouPorn/Tube8/Thumbzilla：mediaDefinitions 差一跳取真HLS。
        tv140:令牌绑页面session cookie,同session抓页+跳链;
        tv144:3个新session并行竞速破年龄墙随机版(串行重试最慢12秒),先通先播。"""
        def _one():
            try:
                sess = self._session(new=True)
                r = sess.get(page, headers={"User-Agent": self.UA, "Referer": page}, timeout=(2, 4))
                text = (r.text or "").replace("\\/", "/").replace("&amp;", "&")
                m = re.search(r'mediaDefinitions?"?\s*:\s*(\[.*?\])\s*[,}]', text, re.S)
                if not m:
                    return ""
                defs = json.loads(m.group(1))
                hop = ""
                for d in defs:
                    if d.get("format") == "hls" and d.get("videoUrl"):
                        hop = d["videoUrl"]
                        break
                if not hop:
                    for d in defs:
                        if d.get("videoUrl"):
                            hop = d["videoUrl"]
                            break
                if not hop:
                    return ""
                hop = urljoin(page, hop)
                rr = sess.get(hop, headers={"User-Agent": self.UA, "Referer": page}, timeout=(2, 4))
                raw = (rr.text or "").replace("\\/", "/")
                arr = json.loads(raw)
                if isinstance(arr, dict):
                    arr = [arr]
                cands = [(str(d.get("quality") or d.get("height") or ""), d.get("videoUrl") or "")
                         for d in arr if isinstance(d, dict) and d.get("videoUrl")]
                if not cands:
                    return ""
                master = ""
                for want in self._want_order(quality):
                    for q, u in cands:
                        if q == want:
                            master = urljoin(page, u)
                            break
                    if master:
                        break
                master = master or urljoin(page, cands[0][1])
                return master
            except Exception:
                return ""
        try:
            from concurrent.futures import ThreadPoolExecutor, as_completed
            ex = ThreadPoolExecutor(max_workers=3)
            futs = [ex.submit(_one) for _ in range(3)]
            try:
                for f in as_completed(futs, timeout=9):
                    try:
                        u = f.result()
                    except Exception:
                        u = ""
                    if u:
                        ex.shutdown(wait=False, cancel_futures=True)
                        return u
            except Exception:
                pass
            ex.shutdown(wait=False, cancel_futures=True)
        except Exception:
            u = _one()
            if u:
                return u
        text = self._fetch_race(page, page, marker="mediaDefinition")
        text = (text or "").replace("\\/", "/").replace("&amp;", "&")
        m = re.search(r'mediaDefinitions?"?\s*:\s*(\[.*?\])\s*[,}]', text, re.S)
        if not m:
            return ""
        try:
            defs = json.loads(m.group(1))
        except Exception:
            return ""
        hop = ""
        for d in defs:
            if d.get("format") == "hls" and d.get("videoUrl"):
                hop = d["videoUrl"]
                break
        if not hop:
            for d in defs:
                if d.get("videoUrl"):
                    hop = d["videoUrl"]
                    break
        if not hop:
            return ""
        hop = urljoin(page, hop)
        raw = self._fetch(hop, page, tries=2)
        try:
            arr = json.loads(raw)
        except Exception:
            return hop if ".m3u8" in hop else ""
        if isinstance(arr, dict):
            arr = [arr]
        cands = [(str(d.get("quality") or ""), d.get("videoUrl") or "")
                 for d in arr if isinstance(d, dict) and d.get("videoUrl")]
        if not cands:
            return ""
        master = ""
        for want in self._want_order(quality):
            for q, u in cands:
                if q == want:
                    master = urljoin(page, u)
                    break
            if master:
                break
        master = master or urljoin(page, cands[0][1])
        return master
    def _xhamster_play(self, page, quality):
        text = self._fetch_race(page, page, marker=".m3u8", ua=self.DUA)
        text = (text or "").replace("\\/", "/")
        masters = re.findall(r"https://video-nss[a-z-]*\.xhcdn\.com/[^\"']+\.m3u8[^\"']*", text)
        masters = [u.split(" ")[0].strip("\"'") for u in masters]
        if masters:
            return masters[0]
        mp4 = re.findall(r"https://video[^\"']*\.xhcdn\.com/[^\"']+\.mp4[^\"']*", text)
        mp4 = [u for u in mp4 if "trailer" not in u.lower() and "thumb" not in u.lower()]
        if not mp4:
            return ""
        def _h(u):
            mm = re.search(r"(\d+)p\.h264\.mp4|/(\d+)p\.mp4", u)
            return int(mm.group(1) or mm.group(2)) if mm else 0
        mp4 = sorted(set(mp4), key=_h, reverse=True)
        try:
            want = int(quality)
        except Exception:
            want = 1080
        for u in mp4:
            if _h(u) <= want:
                return u
        return mp4[-1]
    def _resolve_getfile(self, page, extract):
        """令牌绑session的get_file：复用detail缓存页+共享session取链，跟跳转拿CDN终址。"""
        for _try in range(2):
            sess = self._session()
            try:
                if _try == 0:
                    text = self._fetch_race(page, page, marker="get_file")
                else:
                    r = sess.get(page, headers={"User-Agent": self.UA, "Referer": page}, timeout=4)
                    text = r.text or ""
                text = (text or "").replace("\\/", "/").replace("&amp;", "&")
                url = extract(text)
                if not url:
                    continue
                rr = sess.get(url, headers={"User-Agent": self.UA, "Referer": page},
                              timeout=4, stream=True, allow_redirects=False)
                loc, status = rr.headers.get("Location") or "", rr.status_code
                rr.close()
                if loc:
                    return loc
                if status in (200, 206):
                    return url
            except Exception:
                continue
        return ""
    def _rule34_play(self, page, quality):
        def extract(text):
            urls = re.findall(r"https://rule34video\.com/get_file/[^\"']+?\.mp4/\?v-acctoken=[^\"']+", text)
            urls = [u for u in urls if "_preview" not in u and "download=true" not in u]
            for want in self._want_order(quality):
                pick = [u for u in urls if "_%sp" % want in u]
                if pick:
                    return pick[0]
            return urls[0] if urls else ""
        last = [""]
        def _one():
            u = self._resolve_getfile(page, extract)
            if not u:
                return ""
            last[0] = u
            try:
                import requests
                r = requests.get(u, headers={"User-Agent": self.UA, "Referer": page,
                                              "Range": "bytes=0-32767"},
                                 timeout=3, stream=True)
                ok = r.status_code in (200, 206)
                r.close()
                return u if ok else ""
            except Exception:
                return ""
        try:
            from concurrent.futures import ThreadPoolExecutor, as_completed
            ex = ThreadPoolExecutor(max_workers=3)
            futs = [ex.submit(_one) for _ in range(3)]
            try:
                for f in as_completed(futs, timeout=12):
                    try:
                        u = f.result()
                    except Exception:
                        u = ""
                    if u:
                        ex.shutdown(wait=False, cancel_futures=True)
                        return u
            except Exception:
                pass
            ex.shutdown(wait=False, cancel_futures=True)
        except Exception:
            u = _one()
            if u:
                return u
        return last[0]
    def _elite_play(self, page, quality="720"):
        text = self._fetch_race(page, page, marker="media.elitebabes.com")
        if "media.elitebabes.com" not in (text or ""):
            text = self._fetch(page, page, tries=2, timeout=5, marker="media.elitebabes.com") or text
        pairs = [(int(m.group(2)), m.group(1)) for m in re.finditer(
            r"(https://media\.elitebabes\.com/videos/[^\"']+\.mp4\?ri=(\d+)k[^\"']*)", text or "")]
        if not pairs:
            return ""
        want_ri = 2000 if quality in ("1080", "720") else 500 if quality in ("480", "360") else 250
        exact = [u for ri, u in pairs if ri == want_ri]
        pick = exact[0] if exact else (max(pairs)[1] if want_ri >= 2000 else min(pairs, key=lambda x: abs(x[0]-want_ri))[1])
        return pick.replace("&amp;", "&").replace("&#038;", "&").replace("&#38;", "&")
    def _eporner_play(self, page, quality):
        text = self._fetch_race(page, page, marker="EP.video.player", minlen=50000)
        vid_m = re.search(r"EP\.video\.player\.vid\s*=\s*'(\w+)'", text or "")
        hash_m = re.search(r"EP\.video\.player\.hash\s*=\s*'([0-9a-f]{32})'", text or "")
        if not vid_m or not hash_m:
            return ""
        h = hash_m.group(1)
        def b36(n):
            digs = "0123456789abcdefghijklmnopqrstuvwxyz"
            out = ""
            while n:
                n, r = divmod(n, 36)
                out = digs[r] + out
            return out or "0"
        hash36 = "".join(b36(int(h[i:i + 8], 16)) for i in (0, 8, 16, 24))
        api = ("https://www.eporner.com/xhr/video/%s?hash=%s&domain=www.eporner.com"
               "&pixelRatio=1&playerWidth=1280&playerHeight=720&fallback=false&embed=false"
               "&supportedFormats=hls,mp4&_=%d" % (vid_m.group(1), hash36, int(time.time() * 1000)))
        raw = self._fetch(api, page, headers={"X-Requested-With": "XMLHttpRequest"}, tries=2)
        try:
            data = json.loads(raw)
        except Exception:
            return ""
        sources = (data.get("sources") or {})
        mp4 = sources.get("mp4") or {}
        best = ""
        for want in self._want_order(quality):
            for _k, v in mp4.items():
                if isinstance(v, dict) and str(v.get("labelShort") or "").startswith(want):
                    return v.get("src") or ""
        for _k, v in mp4.items():
            if isinstance(v, dict) and v.get("src"):
                best = v["src"]
        if best:
            return best
        hls = sources.get("hls") or {}
        auto = hls.get("auto") or {}
        return auto.get("src") or ""
    def _empflix_play(self, page, quality):
        text = self._fetch_race(page, page, marker=".mp4")
        text = (text or "").replace("\\/", "/").replace("&amp;", "&")
        pairs = []
        for m in re.finditer(r"(https://[^\"']*empflix\.com/[^\"']*?-(\d+)p\.mp4\?[^\"']+)", text):
            url = m.group(1).split(" ")[0].strip("\"'")
            if "trailer" not in url.lower():
                pairs.append((int(m.group(2)), url))
        if not pairs:
            return ""
        try:
            want = int(quality)
        except Exception:
            want = 720
        exact = [u for h, u in pairs if h == want]
        if exact:
            return exact[0]
        below = [(h, u) for h, u in pairs if h < want]
        if below:
            return max(below)[1]
        return min(pairs)[1]
    def _pornone_play(self, page, quality):
        text = self._fetch_race(page, page, marker="vid2")
        text = (text or "").replace("\\/", "/").replace("&amp;", "&")
        urls = re.findall(r"https://s\d+\.pornone\.com/vid2/[^\"']+?\.mp4[^\"']*", text)
        urls = [u.split(" ")[0].strip("\"'") for u in urls]
        if not urls:
            return ""
        for want in (("1920x1080" if quality == "1080" else "720x"), "1920x1080", "720x"):
            pick = [u for u in urls if want in u]
            if pick:
                return pick[0]
        return urls[0]
    def _sunporno_play(self, page):
        def extract(text):
            m = re.search(r"video_url\s*:\s*'(https://www\.sunporno\.com/get_file/[^']+)'", text)
            if m:
                return m.group(1)
            urls = re.findall(r"https://www\.sunporno\.com/get_file/[^\"']+", text)
            urls = [u for u in urls if "_preview" not in u and "login" not in u]
            return urls[0] if urls else ""
        return self._resolve_getfile(page, extract)
    def _pornzog_play(self, page):
        text = self._fetch_race(page, page, marker="/embed/")
        m = re.search(r"https://([a-z0-9.-]+)//?embed/(\d+)", text or "")
        if not m:
            return ""
        host, vid = m.group(1), m.group(2)
        return self._embed_direct(host, vid)
    def _embed_direct(self, host, vid):
        raw = self._fetch_race("https://%s/api/videofile.php?video_id=%s&lifetime=8640000" % (host, vid),
                               "https://%s/" % host, marker="video_url", n=2)
        try:
            data = json.loads(raw)
        except Exception:
            return ""
        look = {"Ѕ": "S", "І": "I", "Ј": "J", "А": "A", "В": "B", "Е": "E", "К": "K",
                "М": "M", "Н": "H", "О": "O", "Р": "P", "С": "C", "Т": "T", "Х": "X",
                "а": "a", "е": "e", "о": "o", "р": "p", "с": "c", "у": "y", "х": "x",
                "~": "=", ",": "+"}
        for f in data or []:
            enc = f.get("video_url") or ""
            if not enc:
                continue
            try:
                dec = base64.b64decode("".join(look.get(ch, ch) for ch in enc)).decode("utf-8", "ignore")
            except Exception:
                continue
            dec = dec.replace(".mp4/>", ".mp4/?")
            if dec.startswith("/get_file/"):
                url = "https://" + host + dec
                try:
                    sess = self._session()
                    rr = sess.get(url, headers={"User-Agent": self.UA,
                                                "Referer": "https://" + host + "/"},
                                  timeout=3, stream=True, allow_redirects=False)
                    loc, status = rr.headers.get("Location") or "", rr.status_code
                    rr.close()
                    if loc.startswith("http"):
                        return loc
                    if status in (200, 206):
                        return url
                except Exception:
                    pass
                return url
        return ""
    def _txxx_direct(self, page):
        m = re.search(r"/videos/(\d+)/", page)
        if not m:
            return ""
        host_m = re.search(r"https?://([^/]+)/", page)
        if not host_m:
            return ""
        return self._embed_direct(host_m.group(1), m.group(1))
    def _porntrex_play(self, page, quality):
        for _try in range(2):
            sess = self._session()
            try:
                if _try == 0:
                    text = self._fetch_race(page, "https://www.porntrex.com/", marker="get_file", minlen=2000, n=2)
                else:
                    r = sess.get(page, headers={"User-Agent": self.UA,
                                                "Referer": "https://www.porntrex.com/"}, timeout=4)
                    text = r.text or ""
                text = (text or "").replace("\\/", "/").replace("&amp;", "&")
                mp4 = [u.split(" ")[0].strip("\"'") for u in
                       re.findall(r"https?://[^\s\"'<>]+\.mp4[^\s\"'<>]*", text)
                       if "preview" not in u.lower() and "get_file" in u]
                if not mp4:
                    continue
                pick = ""
                for want in self._want_order(quality):
                    cands = [u for u in mp4 if "_%sp" % want in u]
                    if cands:
                        pick = cands[0]
                        break
                if not pick:
                    pick = mp4[-1]
                rr = sess.get(pick, headers={"User-Agent": self.UA, "Referer": page,
                                             "Range": "bytes=0-1023"}, timeout=4, stream=True)
                final, status = rr.url, rr.status_code
                rr.close()
                if status in (200, 206) and final.startswith("http"):
                    return final
            except Exception:
                continue
        return ""
    def _teenxy_play(self, page, quality):
        headers = {"User-Agent": self.UA, "Referer": page,
                   "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8"}
        for _ in range(2):
            sess = self._session()
            try:
                text = self._fetch_race(page, page, marker="get_file", timeout=3)
                text = (text or "").replace("\\/", "/").replace("&amp;", "&")
                cands = [urljoin(self.HOST + "/", u)
                         for u in re.findall(r'["\']([^"\']*get_file[^"\']*)["\']', text)
                         if "preview" not in u.lower()]
                if not cands:
                    continue
                mr = sess.get(cands[0], headers=headers, timeout=3)
                master_url, master_text = mr.url, mr.text or ""
                if "#EXTM3U" in master_text:
                    if "#EXT-X-STREAM-INF" in master_text:
                        self._cache_put("master|" + master_url, master_text)
                    return master_url
                if ".mp4" in master_url:
                    return master_url
            except Exception:
                continue
        return ""
    def _beeg_list(self, page, slug):
        slug = (slug or "index").strip().lower()
        url = "https://store.externulls.com/tag/videos/%s?limit=32&offset=%d" % (
            quote(slug), (max(1, page) - 1) * 32)
        raw = self._fetch(url, "https://beeg.com/", tries=2,
                          headers={"Origin": "https://beeg.com"})
        try:
            data = json.loads(raw)
        except Exception:
            return []
        if not isinstance(data, list):
            return []
        items = []
        for f in data:
            if not isinstance(f, dict):
                continue
            file_obj = f.get("file") or {}
            fid = file_obj.get("id") or f.get("id")
            if not fid:
                continue
            title = ""
            for d in (file_obj.get("data") or []):
                if isinstance(d, dict) and d.get("cd_column") == "sf_name":
                    title = self._clean(d.get("cd_value") or "")
                    break
            if not title:
                title = "Beeg视频 %s" % fid
            if any(w in title.lower() for w in self.BLOCK_WORDS):
                continue
            offset = 0
            try:
                thumbs = ((f.get("fc_facts") or [{}])[0].get("fc_thumbs") or [0])
                offset = thumbs[len(thumbs) // 2]
            except Exception:
                offset = 0
            dur = file_obj.get("fl_duration") or f.get("fl_duration") or 0
            items.append({
                "vod_id": "beeg|%s" % fid, "vod_name": title,
                "vod_pic": "https://thumbs.externulls.com/videos/%s/%s.webp?size=640x360" % (fid, offset),
                "vod_remarks": ("Beeg %d:%02d" % (dur // 60, dur % 60)) if dur else "Beeg",
            })
        return items
    def _beeg_play(self, fid, quality):
        raw = self._fetch_race("https://store.externulls.com/video/play_url/%s" % fid,
                               "https://beeg.com/", marker=".m3u8", n=2)
        path = (raw or "").strip().strip("\"'")
        if not path or (".m3u8" not in path and "media=hls" not in path):
            raw = self._fetch("https://store.externulls.com/video/play_url/%s" % fid,
                              "https://beeg.com/", tries=2, timeout=5)
            path = (raw or "").strip().strip("\"'")
        if not path or (".m3u8" not in path and "media=hls" not in path):
            return ""
        master = path if path.startswith("http") else "https://video.beeg.com/" + path.lstrip("/")
        return master
    def _cb_list(self, page, kind):
        def _rooms(params):
            for _host in ("zh.chaturbate.com", "chaturbate.global", "cb.xxx", "chaturbate.com"):
                raw = self._fetch("https://%s/api/ts/roomlist/room-list/?" % _host + params,
                                  "https://%s/" % _host, tries=1, timeout=4, headers={
                                      "Accept": "application/json",
                                      "X-Requested-With": "XMLHttpRequest"})
                try:
                    _r = json.loads(raw).get("rooms") or []
                except Exception:
                    _r = []
                if _r:
                    return _r
            return []
        if kind == "chinese" and page > 1:
            return []
        if kind == "chinese":
            room_list, seen_u = [], set()
            _params = ("limit=90&offset=0&keywords=chinese",
                       "limit=90&offset=0&keywords=chinese%20girl",
                       "limit=90&offset=0&regions=AS",
                       "limit=90&offset=90&regions=AS",
                       "limit=90&offset=180&regions=AS")
            try:
                from concurrent.futures import ThreadPoolExecutor
                with ThreadPoolExecutor(max_workers=5) as _ex:
                    _all = list(_ex.map(_rooms, _params))
            except Exception:
                _all = [_rooms(x) for x in _params]
            for _rooms_list in _all:
                for room in _rooms_list:
                    u = room.get("username") or ""
                    if u and u not in seen_u:
                        seen_u.add(u)
                        room_list.append(room)
        else:
            params = "limit=90&offset=%d" % ((max(1, page) - 1) * 90)
            if kind == "asia":
                params += "&regions=AS"
            elif kind == "asia_female":
                params += "&regions=AS&genders=f"
            elif kind == "female":
                params += "&genders=f"
            elif kind == "couple":
                params += "&genders=c"
            elif kind == "trans":
                params += "&genders=t"
            elif kind.startswith("search:"):
                params += "&keywords=" + quote(kind[7:])
            room_list = _rooms(params)
        items = []
        for room in room_list:
            if room.get("current_show") != "public" or room.get("has_password"):
                continue
            if kind == "chinese":
                tags = " ".join(str(x) for x in (room.get("tags") or [])).lower()
                if not ("chinese" in tags or "china" in tags
                        or (room.get("country") or "").upper() in ("CN", "TW", "HK")
                        or "china" in (room.get("username") or "").lower()):
                    continue
            user = room.get("username") or ""
            if not user:
                continue
            subject = self._clean(room.get("room_subject") or "")
            title = user + (" · " + subject if subject else "")
            items.append({"vod_id": "cb|%s" % user, "vod_name": title,
                          "vod_pic": room.get("img") or "",
                          "vod_remarks": "Chaturbate直播 %s人" % (room.get("num_users") or 0)})
            if len(items) >= 60:
                break
        return items
    def _cb_play(self, user, quality="540"):
        raw = self._fetch("https://chaturbate.com/get_edge_hls_url_ajax/",
                          "https://chaturbate.com/%s/" % user, tries=2,
                          data={"room_slug": user},
                          headers={"X-Requested-With": "XMLHttpRequest"})
        try:
            data = json.loads(raw)
        except Exception:
            data = {}
        if not data.get("url"):
            raw = self._fetch("https://chaturbate.global/get_edge_hls_url_ajax/",
                              "https://chaturbate.global/%s/" % user, tries=1, timeout=8,
                              data={"room_slug": user},
                              headers={"X-Requested-With": "XMLHttpRequest"})
            try:
                data = json.loads(raw)
            except Exception:
                return ""
        master = data.get("url") or ""
        if master and ".m3u8" in master:
            proxy = self._proxy_base()
            sep = "&" if "?" in proxy else "?"
            return "%s%surl=%s&type=cb&quality=%s" % (
                proxy, sep, quote(base64.b64encode(master.encode()).decode()),
                quality if quality in ("1080", "720", "480") else "720")
        return master
    def _cb_filter_master(self, master_url, text, quality):
        lines = (text or "").splitlines()
        variants = []
        for i, line in enumerate(lines):
            if line.startswith("#EXT-X-STREAM-INF"):
                res = re.search(r"RESOLUTION=(\d+)x(\d+)", line)
                height = min(int(res.group(1)), int(res.group(2))) if res else 0
                for j in range(i + 1, min(i + 3, len(lines))):
                    u = lines[j].strip()
                    if u and not u.startswith("#"):
                        variants.append((height, line, urljoin(master_url, u)))
                        break
        if not variants:
            return text
        try:
            want = int(quality)
        except Exception:
            want = 720
        exact = [v for v in variants if v[0] == want]
        below = [v for v in variants if 0 < v[0] < want]
        above = [v for v in variants if v[0] > want]
        pick = exact[0] if exact else (max(below) if below else (min(above) if above else variants[-1]))
        out = ["#EXTM3U", "#EXT-X-VERSION:6", "#EXT-X-INDEPENDENT-SEGMENTS"]
        for line in lines:
            if line.startswith("#EXT-X-MEDIA") and "TYPE=AUDIO" in line:
                out.append(re.sub(r'URI="([^"]+)"',
                                  lambda mm: 'URI="%s"' % urljoin(master_url, mm.group(1)), line))
        out.append(pick[1])
        out.append(pick[2])
        return "\n".join(out) + "\n"
    def _sc_models(self, offset, primary="girls"):
        uniq = "".join(random.choices(string.ascii_lowercase + string.digits, k=16))
        def one(mirror):
            url = ("%s/api/front/models?uniq=%s&limit=60&offset=%d&primaryTag=%s"
                   "&sortBy=trending&parentTag=%s" % (mirror, uniq, offset, primary, primary))
            raw = self._fetch(url, mirror + "/", timeout=3)
            try:
                return json.loads(raw).get("models") or []
            except Exception:
                return []
        try:
            from concurrent.futures import ThreadPoolExecutor, as_completed
            ex = ThreadPoolExecutor(max_workers=3)
            futs = [ex.submit(one, m) for m in self.SC_MIRRORS[:3]]
            try:
                for f in as_completed(futs, timeout=4):
                    models = f.result() or []
                    if models:
                        ex.shutdown(wait=False, cancel_futures=True)
                        return models
            except Exception:
                pass
            ex.shutdown(wait=False, cancel_futures=True)
        except Exception:
            pass
        for mirror in self.SC_MIRRORS[3:]:
            models = one(mirror)
            if models:
                return models
        return []
    def _sc_list(self, page, kind):
        page = max(1, page)
        if kind in ("all", "female"):
            models = self._sc_models((page - 1) * 60, "girls")
            return [self._sc_item(m) for m in models if self._sc_item(m)][:60]
        if kind == "couple":
            models = self._sc_models((page - 1) * 60, "couples")
            return [self._sc_item(m) for m in models if self._sc_item(m)][:60]
        if kind == "trans":
            models = self._sc_models((page - 1) * 60, "trans")
            return [self._sc_item(m) for m in models if self._sc_item(m)][:60]
        want_countries = {"chinese": ("cn", "tw"), "asia": ("cn", "tw", "jp", "kr", "vn", "th", "ph", "id", "my")}.get(kind)
        keyword = kind[7:].lower() if kind.startswith("search:") else ""
        out, seen = [], set()
        start_offset = (page - 1) * 240
        batches = []
        try:
            from concurrent.futures import ThreadPoolExecutor
            ex = ThreadPoolExecutor(max_workers=3)
            futs = [ex.submit(self._sc_models, start_offset + i * 60, "girls")
                    for i in range(6)]
            for f in futs:
                try:
                    batches.append(f.result(timeout=5) or [])
                except Exception:
                    batches.append([])
                if sum(1 for b in batches for m in b
                       if not want_countries or (m.get("country") or "").lower() in want_countries) >= 18:
                    break
            ex.shutdown(wait=False, cancel_futures=True)
        except Exception:
            batches = [self._sc_models(start_offset, "girls")]
        for models in batches:
            if not models:
                continue
            for m in models:
                item = self._sc_item(m)
                if not item or item["vod_id"] in seen:
                    continue
                if want_countries and (m.get("country") or "").lower() not in want_countries:
                    continue
                if keyword:
                    hay = ((m.get("username") or "") + " " +
                           " ".join(str(t) for t in (m.get("tags") or []))).lower()
                    if keyword not in hay:
                        continue
                seen.add(item["vod_id"])
                out.append(item)
                if len(out) >= 18:
                    break
            if len(out) >= 18:
                break
        return out[:60]
    def _sc_item(self, m):
        if not isinstance(m, dict):
            return None
        if m.get("status") not in (None, "public"):
            return None
        uid = m.get("id") or m.get("streamName") or ""
        user = m.get("username") or str(uid)
        if not uid:
            return None
        pic = m.get("previewUrlThumbSmall") or m.get("previewUrlThumbBig") or ""
        return {"vod_id": "sc|%s" % uid, "vod_name": user,
                "vod_pic": pic,
                "vod_remarks": "Stripchat直播 %s" % (m.get("country") or "")}
    def _sc_variant(self, uid, quality):
        """返回 (variant_url, pkey)。ADVERT时换pkey重试。"""
        for suffix in ("com", "org", "net", "media"):
            master = "https://edge-hls.doppiocdn.%s/hls/%s/master/%s_auto.m3u8" % (suffix, uid, uid)
            mtext = self._fetch(master, "https://stripchat.com/", timeout=4)
            psch = re.findall(r"#EXT-X-MOUFLON:PSCH:v2:([^\s]+)", mtext or "")
            usable = [p for p in psch if p in self.SC_KEY_MAP]
            for pkey in usable:
                mt2 = self._fetch(master + "?psch=v2&pkey=" + pkey,
                                  "https://stripchat.com/", timeout=4)
                variants = []
                lines = (mt2 or "").splitlines()
                for i, line in enumerate(lines):
                    if line.startswith("#EXT-X-STREAM-INF"):
                        for j in range(i + 1, min(i + 3, len(lines))):
                            u = lines[j].strip()
                            if u and not u.startswith("#"):
                                variants.append((line, urljoin(master, u)))
                                break
                if not variants:
                    variants = [("", l.strip()) for l in lines if l.strip().startswith("http")]
                if not variants:
                    continue
                pick = ""
                if quality in ("1080", "720", "480", "240"):
                    pick = next((u for _l, u in variants if "_%sp" % quality in u), "")
                if not pick:
                    def height(pair):
                        mm = re.search(r"RESOLUTION=(\d+)x(\d+)", pair[0])
                        return min(int(mm.group(1)), int(mm.group(2))) if mm else 0
                    _hs = [(height(pr), pr[1]) for pr in variants if height(pr)]
                    if _hs and quality in ("1080", "720", "480", "240"):
                        _want = int(quality)
                        _below = [(h, u) for h, u in _hs if h <= _want]
                        pick = max(_below)[1] if _below else min(_hs)[1]
                    elif _hs:
                        pick = max(_hs)[1] if quality == "source" else variants[0][1]
                    else:
                        pick = variants[0][1]
                vtext = self._fetch(pick, "https://stripchat.com/", timeout=4)
                if "ADVERT" in vtext or "MOUFLON:URI" not in vtext:
                    continue
                return pick, pkey
        return "", ""
    def _sc_play(self, uid, quality):
        variant, pkey = self._sc_variant(uid, quality)
        if not variant:
            return ""
        proxy = self._proxy_base()
        sep = "&" if "?" in proxy else "?"
        return "%s%surl=%s&pkey=%s&type=m3u8" % (
            proxy, sep, quote(base64.b64encode(variant.encode()).decode()), pkey)
    @staticmethod
    def _sc_decrypt_token(token, pdkey):
        rev = token[::-1]
        rev += "=" * ((4 - len(rev) % 4) % 4)
        data = base64.b64decode(rev)
        kh = hashlib.sha256(pdkey.encode()).digest()
        return bytes(b ^ kh[i % 32] for i, b in enumerate(data)).decode()
    def _sc_rewrite(self, text, pdkey):
        out = []
        for line in (text or "").splitlines():
            if line.startswith("#EXT-X-MOUFLON:URI:"):
                uri = line[len("#EXT-X-MOUFLON:URI:"):]
                m = re.search(r"_(\d+)_([^_]+)_(\d+)", uri)
                if m:
                    try:
                        plain = self._sc_decrypt_token(m.group(2), pdkey)
                        uri = uri.replace("_" + m.group(2) + "_", "_" + plain + "_")
                    except Exception:
                        pass
                out.append(uri)
            elif line.startswith("#EXT-X-MOUFLON") or line.strip().endswith("/media.mp4"):
                continue
            else:
                out.append(line)
        return "\n".join(out) + "\n"
    def localProxy(self, param):
        try:
            if isinstance(param, str):
                from urllib.parse import parse_qs
                param = {k: v[0] for k, v in parse_qs(param).items()}
            param = param or {}
            url = base64.b64decode(param.get("url") or "").decode()
            if param.get("type") == "pic":
                return self._pic_fetch(url)
            if param.get("type") == "img":
                if url in getattr(Spider, "_img_cache", {}):
                    return Spider._img_cache[url]
                self._pic_enqueue(["img:" + url], prio=0)
                self._pic_wait(["img:" + url], 2.0)
                return getattr(Spider, "_img_cache", {}).get(url) or self._img_fetch(url)
            if param.get("type") == "cb":
                if not url:
                    return [502, "text/plain", "bad param"]
                text = self._fetch(url, "https://chaturbate.com/", timeout=4)
                if "#EXT-X-STREAM-INF" not in (text or ""):
                    return [502, "text/plain", "cb offline"]
                return [200, "application/vnd.apple.mpegurl",
                        self._cb_filter_master(url, text, param.get("quality") or "720")]
            pkey = param.get("pkey") or ""
            pdkey = self.SC_KEY_MAP.get(pkey)
            if not url or not pdkey:
                return [502, "text/plain", "bad param"]
            text = self._fetch(url, "https://stripchat.com/", timeout=4)
            if "ADVERT" in text or "MOUFLON:URI" not in text:
                return [502, "text/plain", "advert/offline"]
            return [200, "application/vnd.apple.mpegurl", self._sc_rewrite(text, pdkey)]
        except Exception:
            return [502, "text/plain", "proxy error"]
    TUBE = {
        "youporn": ("YouPorn", "https://www.youporn.com"),
        "redtube": ("RedTube", "https://www.redtube.com"),
        "tube8": ("Tube8", "https://www.tube8.com"),
        "thumbzilla": ("Thumbzilla", "https://www.thumbzilla.com"),
        "eporner": ("Eporner", "https://www.eporner.com"),
        "pornone": ("PornOne", "https://pornone.com"),
        "xhamster": ("xHamster", "https://xhamster.com"),
        "sunporno": ("SunPorno", "https://www.sunporno.com"),
        "empflix": ("EmpFlix", "https://www.empflix.com"),
        "pornzog": ("PornZog", "https://pornzog.com"),
        "rule34": ("Rule34Video", "https://rule34video.com"),
        "elitebabes": ("EliteBabes", "https://www.elitebabes.com"),
    }
    def _tube_url(self, site, page, key):
        q = quote(key or "")
        if site == "youporn":
            if key is None:
                return "https://www.youporn.com/?page=%d" % page
            if key.startswith("model/"):
                return "https://www.youporn.com/pornstar/%s/?page=%d" % (key[6:], page)
            if key.startswith("channel/"):
                return "https://www.youporn.com/channel/%s/?page=%d" % (key[8:], page)
            return "https://www.youporn.com/search/?query=%s&page=%d" % (q, page)
        if site == "redtube":
            if key is None:
                return "https://www.redtube.com/newest?page=%d" % page
            if key.startswith("model/"):
                return "https://www.redtube.com/pornstar/%s?page=%d" % (key[6:], page)
            if key.startswith("channel/"):
                return "https://www.redtube.com/channel/%s?page=%d" % (key[8:], page)
            return "https://www.redtube.com/?search=%s&page=%d" % (q, page)
        if site == "tube8":
            if key is None:
                return "https://www.tube8.com/newest/page/%d/" % page
            if key.startswith("model/"):
                return "https://www.tube8.com/pornstar/%s/?page=%d" % (key[6:], page)
            return "https://www.tube8.com/searches.html?q=%s&page=%d" % (q, page)
        if site == "thumbzilla":
            if key is None:
                return "https://www.thumbzilla.com/?page=%d" % page
            if key.startswith("model/"):
                return "https://www.thumbzilla.com/pornstar/%s/?page=%d" % (key[6:], page)
            if key.startswith("channel/"):
                return "https://www.thumbzilla.com/channel/%s/?page=%d" % (key[8:], page)
            return "https://www.thumbzilla.com/search/?query=%s&page=%d" % (q, page)
        if site == "eporner":
            if key is None:
                return "https://www.eporner.com/%d/" % page
            if key.startswith("cat:"):
                return "https://www.eporner.com/cat/%s/%d/" % (quote(key[4:]), page)
            if key.startswith("tag:"):
                return "https://www.eporner.com/tag/%s/%d/" % (quote(key[4:]), page)
            return "https://www.eporner.com/tag/%s/%d/" % (quote(re.sub(r"\s+", "-", key.lower())), page)
        if site == "pornone":
            if key is None:
                return "https://pornone.com/%d/" % page
            return "https://pornone.com/search/?q=%s&page=%d" % (q, page)
        if site == "xhamster":
            if key is None:
                return "https://xhamster.com/newest/%d" % page
            return "https://xhamster.com/search/%s?page=%d" % (q, page)
        if site == "sunporno":
            if key is None:
                return "https://www.sunporno.com/trending/%d/" % page
            if key.startswith("model/"):
                base = "https://www.sunporno.com/pornstars/%s/" % key[6:]
                return base if page <= 1 else base + "%d/" % page
            return "https://www.sunporno.com/tags/%s/%d/" % (quote(key), page)
        if site == "empflix":
            if key is None:
                return "https://www.empflix.com/featured/%d" % page
            return "https://www.empflix.com/search?what=%s&page=%d" % (q, page)
        if site == "pornzog":
            if key is None:
                return "https://pornzog.com/search/?o=recent&page=%d" % page
            if key.startswith("model/"):
                base = "https://pornzog.com/pornstar/%s/" % key[6:]
                return base if page <= 1 else base + "?page=%d" % page
            return "https://pornzog.com/%s/%d/" % (quote(key), page)
        if site == "rule34":
            if key is None:
                return "https://rule34video.com/latest-updates/%d/" % page
            if key.startswith("model/"):
                return "https://rule34video.com/models/%s/%d/" % (key[6:], page)
            return "https://rule34video.com/search/%s/%d/" % (q, page)
        if site == "elitebabes":
            if key is None:
                return "https://www.elitebabes.com/sort/videos/" if page <= 1 else\
                    "https://www.elitebabes.com/sort/videos/page/%d/" % page
            if key.startswith("model/"):
                base = "https://www.elitebabes.com/model/%s/" % key[6:]
                return base if page <= 1 else base + "mpage/%d/" % page
            base = "https://www.elitebabes.com/search/vid/%s/" % quote(key)
            return base if page <= 1 else base + "mpage/%d/" % page
        return ""
    def _tube_list(self, site, page, key=None):
        name, host = self.TUBE[site]
        url = self._tube_url(site, page, key)
        ua = self.DUA if site == "xhamster" else self.UA
        if site == "eporner":
            text = self._fetch_race(url, host + "/", ua=self.UA, marker='class="mb"', minlen=3000)
            items = self._parse_tube(text, site)
            if not items:
                kw = (key or "new").split(":", 1)[-1]
                text = self._fetch_race("https://www.eporner.com/search/%s/%d/" % (quote(kw), page),
                                        host + "/", ua=self.UA, marker='class="mb"', minlen=3000)
                items = self._parse_tube(text, site)
            return items
        marker = {"xhamster": "pageURL", "sunporno": 'class="item',
                  "youporn": 'data-testid="video-box', "tube8": 'data-testid="video-box',
                  "thumbzilla": 'data-testid="video-box', "redtube": 'data-testid="video-box',
                  "empflix": "data-vid=", "pornzog": "thumb-video",
                  "rule34": "item thumb video_", "pornone": "videocard",
                  "elitebabes": "_masonry_"}.get(site)
        _tt0 = time.time()
        text = self._fetch_race(url, host + "/", ua=ua, minlen=5000, marker=marker)
        items = self._parse_tube(text, site)
        if not items and time.time() - _tt0 < 4:
            text = self._fetch_race(url, host + "/", ua=ua, minlen=5000, marker=marker, timeout=2)
            items = self._parse_tube(text, site)
        return items
    def _card_pic(self, card):
        """卡内封面：thumb图优先，拒绝svg/logo/广告/占位。"""
        cands = []
        for ss in re.findall(r'(?:data-srcset|srcset)=["\']([^"\']+)', card):
            _parts = re.findall(r"(https?://[^\s,]+)\s*(\d+(?:\.\d+)?[xw])?", ss)
            if _parts:
                cands.append(max(_parts, key=lambda x: float(re.sub(r"[^0-9.]", "", x[1] or "1") or 1))[0])
        for attr in ("data-original", "data-src", "data-poster", "data-lazy-src", "src"):
            for u in re.findall(attr + r'=["\'](https?://[^"\']+)', card):
                cands.append(u)
        bad = (".svg", "logo", "avatar", "placeholder", "smartpop", "addto", "hd.svg",
               "/ads/", "banner")
        good = [u.replace("&amp;", "&") for u in cands
                if not any(b in u.lower() for b in bad)
                and not u.lower().split("?")[0].endswith((".mp4", ".webm"))]
        if not good:
            return ""
        for u in good:
            if any(k in u.lower() for k in ("thumb", "screenshots", "/t/", "masonry",
                                            "externulls", "xhcdn", "ypncdn", "rdtcdn",
                                            "t8cdn", "eporner", "sunporno", "empflix",
                                            "pornzog", "rule34", "elitebabes")):
                return u
        return good[0]
    def _parse_tube(self, page_html, site):
        name, host = self.TUBE[site]
        text = (page_html or "").replace("\\/", "/")
        items, seen, seen_pic = [], set(), set()
        def add(url, title, pic, remarks=None):
            if not url or url in seen:
                return
            seen.add(url)
            title = self._clean(title or "")
            if not title or any(w in title.lower() for w in self.BLOCK_WORDS):
                return
            if len(title) <= 10 and title.replace(" ", "").isalpha():
                id_m = re.search(r"(\d{4,})", url)
                if id_m:
                    title = title + " " + id_m.group(1)
            pic = (pic or "").replace("&amp;", "&")
            if pic and pic in seen_pic:
                pic = ""
            if pic:
                seen_pic.add(pic)
            items.append({"vod_id": url, "vod_name": title, "vod_pic": pic,
                          "vod_remarks": remarks or name})
        if site == "xhamster":
            for m in re.finditer(
                    r'"title"\s*:\s*"([^"]+)"[^}]{0,600}?"pageURL"\s*:\s*"(https://xhamster\.com/videos/[A-Za-z0-9-]+)"[^}]{0,900}?"imageURL"\s*:\s*"([^"]+)"',
                    text):
                add(m.group(2), m.group(1), m.group(3))
            if items:
                return items
            for m in re.finditer(
                    r'"title"\s*:\s*"([^"]+)"[^}]{0,600}?"pageURL"\s*:\s*"(https://xhamster\.com/videos/[A-Za-z0-9-]+)"[^}]{0,400}?"thumbURL"\s*:\s*"([^"]+)"',
                    text):
                add(m.group(2), m.group(1), m.group(3))
                if len(items) >= 60:
                    break
            if items:
                return items
        if site == "elitebabes":
            for m in re.finditer(
                    r'src="(https://cdn\.elitebabes\.com/content/[^"]+_masonry_400\.jpg)"[^>]*>'
                    r'.*?<div class="img-overlay">\s*<p><a href="(https://www\.elitebabes\.com/[^"]+/)">([^<]+)</a>',
                    text, re.S):
                add(m.group(2), m.group(3), m.group(1), "EliteBabes 预览4分钟")
                if len(items) >= 60:
                    break
            return items
        if site == "pornone":
            anchors = list(re.finditer(
                r'<a href="(https://pornone\.com/[^/"]+/[^/"]+/\d+/)" class="[^"]*videocard', text))
            for i, am in enumerate(anchors):
                end = anchors[i + 1].start() if i + 1 < len(anchors) else am.start() + 6000
                card = text[am.start():end]
                url = am.group(1)
                tm = re.search(r'class="titlecont">\s*<div[^>]*>\s*([^<]+)', card) or\
                    re.search(r'<img[^>]*class="[^"]*thumbimg"[^>]*alt="([^"]+)"', card) or\
                    re.search(r'alt="([^"]{4,200})"', card)
                title = self._clean(tm.group(1)) if tm else ""
                if len(title) < 4:
                    parts = [x for x in url.rstrip("/").split("/") if x and not x.isdigit() and "." not in x]
                    title = (parts[-1].replace("-", " ").title() if parts else "PornOne视频")
                pic_m = re.search(r'<img[^>]*class="[^"]*thumbimg"[^>]*src="(https?://[^"]+)"', card) or\
                    re.search(r'src="(https://th-[^"]+/t/\d+/\d+/[^"]+\.jpg)"', card)
                pic = pic_m.group(1) if pic_m else ""
                vid_m = re.search(r"/(\d+)/?$", url)
                if pic and vid_m and ("/%s/" % vid_m.group(1)) not in pic:
                    pic = ""
                dur = re.search(r'class="durlabel">\s*(?:<[^>]+>\s*)*([\d:]+)', card)
                add(url, title, pic, ("PornOne " + self._clean(dur.group(1))).strip() if dur else "PornOne")
                if len(items) >= 60:
                    break
            return items
        markers = {
            "youporn": 'data-testid="video-box', "tube8": 'data-testid="video-box',
            "thumbzilla": 'data-testid="video-box', "redtube": 'data-testid="video-box',
            "eporner": '<div class="mb" data-id=', "pornone": "videocard",
            "sunporno": 'class="item', "empflix": "data-vid=",
            "pornzog": "thumb-video lol2", "rule34": "item thumb video_",
            "xhamster": "itemContent-",
        }
        link_pats = {
            "youporn": r'href="(/watch/\d+/[^"]*)"',
            "tube8": r'href="(/porn-video/\d+/)"',
            "thumbzilla": r'href="(/watch/\d+/[^"]*)"',
            "redtube": r'href="(/\d+)"',
            "eporner": r'href="(/video-[A-Za-z0-9]+/[^"]+/)"',
            "pornone": r'href="(https://pornone\.com/[^/"]+/[^/"]+/\d+/)"',
            "sunporno": r'href="(https://www\.sunporno\.com/v/\d+/[^"]+/)"',
            "empflix": r'href="(https://www\.empflix\.com/[^"]+/video\d+)"',
            "pornzog": r'href="((?:https://pornzog\.com)?/video/\d+/[^"]+/)"',
            "rule34": r'href="(https://rule34video\.com/video/\d+/[^"]+/)"',
            "xhamster": r'(https://xhamster\.com/videos/[A-Za-z0-9-]+)',
        }
        marker = markers.get(site, "")
        cards = text.split(marker)[1:] if marker and marker in text else [text]
        for card in cards:
            card = card[:6000]
            lm = re.search(link_pats[site], card)
            if not lm:
                if site == "pornzog":
                    pm = re.search(r'id="preview-(\d+)-', card)
                    tm = re.search(r'class="title" href="[^"]+/video/\d+/([^/"]+)/', card)
                    if pm and tm:
                        url = "https://pornzog.com/video/%s/%s/" % (pm.group(1), tm.group(1))
                        alt = re.search(r'<img class="thumb"[^>]*alt="([^"]+)"', card)
                        add(url, alt.group(1) if alt else tm.group(1).replace("-", " "),
                            self._card_pic(card))
                    continue
                continue
            path = lm.group(1)
            url = path if path.startswith("http") else host + path
            title = ""
            for pat in [r'class="video-title-text[^"]*"[^>]*title="([^"]+)"',
                        r'class="video-title[^"]*"[^>]*>\s*([^<]+)',
                        r'class="mbtit"><a[^>]*>([^<]+)</a>',
                        r'class="thumb_title">([^<]+)</div>',
                        r'class="title"[^>]*>([^<]+)</a>',
                        r'aria-label="([^"]{8,200})"',
                        r'<a[^>]*class="th"[^>]*title="([^"]+)"',
                        r'<img[^>]*class="[^"]*thumb[^"]*"[^>]*alt="([^"]+)"',
                        r'alt="([^"]{8,200})"']:
                tm = re.search(pat, card)
                if tm:
                    cand = self._clean(tm.group(1))
                    if cand and cand.lower() not in ("quality", "duration", "watch",
                                                     "porn video", "pagination navigation"):
                        title = cand
                        break
            if len(title) < 4:
                parts = [x for x in url.rstrip("/").split("/")
                         if x and not x.isdigit() and "." not in x
                         and x not in ("watch", "porn-video", "video", "v")]
                slug = parts[-1] if parts else ""
                if slug and not re.fullmatch(r"video-[A-Za-z0-9]+", slug):
                    title = slug.replace("-", " ").replace("_", " ").strip().title()
            if not title:
                title = name + "视频"
            pic = self._card_pic(card)
            if site == "pornone" and pic:
                vid_m = re.search(r"/(\d+)/?$", url)
                if vid_m and ("/%s/" % vid_m.group(1)) not in pic:
                    pic = ""
            if site == "pornzog" and pic:
                vid_m = re.search(r"/video/(\d+)/", url)
                tmb = re.search(r"tmb/(\d+)/(\d+)/(\d+)/", pic)
                if vid_m and tmb:
                    joined = (tmb.group(1) + tmb.group(2) + tmb.group(3)).lstrip("0")
                    if joined != vid_m.group(1).lstrip("0"):
                        pic = ""
            dur = re.search(r'class="[^"]*duration[^"]*">\s*(?:<[^>]+>\s*)*([\d:]+)', card) or\
                re.search(r'class="mbtim"[^>]*>([^<]+)<', card) or\
                re.search(r'class="time">([^<]+)<', card)
            remarks = (name + " " + self._clean(dur.group(1))).strip() if dur else name
            add(url, title, pic, remarks)
            if len(items) >= 60:
                break
        return items
    def _javtiful_list(self, page, path):
        path = (path or "videos").strip("/")
        url = "https://javtiful.com/" + path
        if page > 1:
            url += ("&" if "?" in url else "?") + "page=%d" % page
        text = self._fetch(url, "https://javtiful.com/", ua=self.DUA, timeout=5,
                           marker="video-card", tries=2)
        return self._parse_javtiful(text)
    def _parse_javtiful(self, page_html):
        items, seen = [], set()
        for block in re.findall(r'<article class="video-card".*?</article>',
                                page_html or "", re.S):
            m = re.search(r'href="(/video/\d+/[^"]+)"', block)
            if not m or m.group(1) in seen:
                continue
            seen.add(m.group(1))
            alt = re.search(r'alt="Thumbnail for ([^"]+)"', block) or\
                re.search(r'class="video-card__title" title="([^"]+)"', block)
            title = self._clean(alt.group(1)) if alt else\
                m.group(1).rstrip("/").split("/")[-1].replace("-", " ")
            if any(w in title.lower() for w in self.BLOCK_WORDS):
                continue
            pic_m = re.search(r'data-front-lazy-src="([^"]+)"', block)
            pic = pic_m.group(1) if pic_m else ""
            if pic.startswith("/"):
                pic = "https://javtiful.com" + pic
            dur = re.search(r'video-card__details"><strong>[^<]*</strong>\s*([\d:]+)', block)
            items.append({"vod_id": "https://javtiful.com" + m.group(1),
                          "vod_name": title, "vod_pic": pic,
                          "vod_remarks": ("Javtiful " + (dur.group(1) if dur else "")).strip()})
            if len(items) >= 60:
                break
        return items
    def _javtiful_play(self, page):
        m = re.search(r"/video/(\d+)/", page or "")
        if not m:
            return ""
        vid = m.group(1)
        text = self._fetch(page, "https://javtiful.com/", ua=self.DUA, timeout=5,
                           marker="ticket", tries=2)
        tm = re.search(r'"playback":\{"ticket":"([^"]+)"', text or "")
        if not tm:
            return ""
        raw = self._fetch("https://javtiful.com/video/%s/playback" % vid, page,
                          ua=self.DUA, timeout=5, data={"ticket": tm.group(1)},
                          headers={"X-Requested-With": "XMLHttpRequest",
                                   "Accept": "application/json"})
        try:
            src = (json.loads(raw).get("sources") or [{}])[0].get("src") or ""
        except Exception:
            return ""
        if not src:
            return ""
        url = src if src.startswith("http") else "https://javtiful.com" + src
        try:
            r = self._session().head(url, headers={"User-Agent": self.DUA,
                                     "Referer": page}, timeout=(2, 4),
                                     allow_redirects=False)
            loc = r.headers.get("Location") or ""
            if loc.startswith("http"):
                return loc
        except Exception:
            pass
        return url
    def _av123_list(self, page, path):
        path = (path or "all").strip("/")
        url = "https://123av.com/en/" + path
        if page > 1:
            url += ("&" if "?" in url else "?") + "page=%d" % page
        text = self._fetch(url, "https://123av.com/en", ua=self.DUA, timeout=5,
                           marker="card__", tries=2)
        return self._parse_av123(text)
    def _parse_av123(self, page_html):
        items, seen = [], set()
        for block in re.split(r'<div class="card"', page_html or "")[1:]:
            block = block[:5000]
            m = re.search(r'href="(/en/v/[^"]+)"', block)
            if not m or m.group(1) in seen:
                continue
            seen.add(m.group(1))
            tm = re.search(r'card__link" href="[^"]+">(.*?)</a>', block, re.S)
            title = self._clean(tm.group(1)) if tm else\
                m.group(1).rstrip("/").split("/")[-1].upper()
            if any(w in title.lower() for w in self.BLOCK_WORDS):
                continue
            pic_m = re.search(r'(https://icdn\.123av\.me/img2/s\d+/[^"]+\.jpg[^"]*)', block)
            pic = pic_m.group(1).replace("&amp;", "&") if pic_m else ""
            pic = re.sub(r"/img2/s\d+/", "/img2/s720/", pic)
            dur = re.search(r'card__dur">\s*([\d:]+)', block)
            items.append({"vod_id": "https://123av.com" + m.group(1),
                          "vod_name": title, "vod_pic": pic,
                          "vod_remarks": ("123AV " + (dur.group(1) if dur else "")).strip()})
            if len(items) >= 60:
                break
        return items
    def _av123_play(self, page):
        text = self._fetch(page, "https://123av.com/en", ua=self.DUA, timeout=5,
                           marker="episodes", tries=2)
        text = (text or "").replace("\\\\/", "/").replace("\\/", "/").replace("\\u0022", '"')
        m = re.search(r'"url":"(https://[^"]+/e/[A-Za-z0-9_]+)[^"]*"', text)
        if not m:
            return "", "https://123av.com/"
        embed = m.group(1)
        origin = re.match(r"(https://[^/]+)", embed).group(1)
        code = embed.rstrip("/").split("/")[-1]
        raw = self._fetch("%s/stream?id=%s" % (origin, code), embed,
                          ua=self.DUA, timeout=5)
        try:
            stream = (json.loads(raw).get("media") or {}).get("stream") or ""
        except Exception:
            stream = ""
        return stream, embed
    def _parse_kvs(self, page_html, site):
        items, seen = [], set()
        if site == "sexvid":
            pat = r'<a href="(https://www\.sexvid\.xxx/[^"]+\.html)" title="([^"]+)" class="thumb'
            label = "Sexvid"
        else:
            pat = r'<a class="th-image-link" href="(https://zbporn\.com/videos/\d+/[^"]+)" title="([^"]+)"'
            label = "ZBPorn"
        matches = list(re.finditer(pat, page_html or ""))
        for i, m in enumerate(matches):
            url, title = m.group(1), self._clean(m.group(2))
            if url in seen or any(w in title.lower() for w in self.BLOCK_WORDS):
                continue
            seen.add(url)
            end = matches[i + 1].start() if i + 1 < len(matches) else m.start() + 3000
            block = (page_html or "")[m.start():min(end, m.start() + 3000)]
            pics = re.findall(r'(https://[^" ]+/contents/videos_screenshots/[^" ]+\.jpg)', block)
            pic = ""
            if pics:
                def _w(u):
                    mm = re.search(r'/(\d+)x\d+/', u)
                    return int(mm.group(1)) if mm else 0
                pic = max(pics, key=_w)
            dur = re.search(r'class="time"><i[^>]*></i><span>([\d:]+)</span>', block) or\
                re.search(r'class="th-duration">([\d:]+)<', block)
            items.append({"vod_id": url, "vod_name": title, "vod_pic": pic,
                          "vod_remarks": (label + " " + (dur.group(1) if dur else "")).strip()})
            if len(items) >= 60:
                break
        return items
    def _sexvid_list(self, page, path):
        path = (path or "home").strip("/")
        if path == "home":
            url = "https://www.sexvid.xxx/" if page <= 1 else "https://www.sexvid.xxx/%d/" % page
        else:
            url = "https://www.sexvid.xxx/%s/" % path
            if page > 1:
                url += "%d/" % page
        text = self._fetch_race(url, "https://www.sexvid.xxx/", marker="thumb th",
                                ua=self.DUA, n=2, timeout=4)
        return self._parse_kvs(text, "sexvid")
    def _zbporn_list(self, page, path):
        path = (path or "latest-updates").strip("/")
        url = "https://zbporn.com/%s/" % path
        if page > 1:
            url += "%d/" % page
        text = self._fetch_race(url, "https://zbporn.com/", marker="th-image-link",
                                ua=self.DUA, n=2, timeout=4)
        return self._parse_kvs(text, "zbporn")
    def _kvs_play(self, page, quality, home):
        text = self._fetch_race(page, home, marker="get_file", ua=self.DUA, n=2, timeout=4)
        text = (text or "").replace("\\/", "/").replace("&amp;", "&")
        files = sorted(set(re.findall(
            r'https?://[^"\']+/get_file/[^"\']+\.mp4/\?v-acctoken=[^"\']+', text)))
        if not files:
            files = sorted(set(re.findall(
                r'https?://[^"\']+/get_file/[^"\']+\.mp4/[^"\']*', text)))
        if not files:
            return ""
        pick = ""
        cand = [u for u in files if "_%sp.mp4" % quality in u]
        if cand:
            pick = cand[0]
        if not pick and quality in ("720", "1080"):
            cand = [u for u in files if not re.search(r'_\d+p\.mp4', u)]
            pick = cand[0] if cand else ""
        if not pick:
            for want in self._want_order(quality):
                cand = [u for u in files if "_%sp.mp4" % want in u]
                if cand:
                    pick = cand[0]
                    break
        pick = pick or files[0]
        try:
            r = self._session().get(pick, headers={"User-Agent": self.DUA,
                                    "Referer": page}, timeout=(2, 4),
                                    allow_redirects=False)
            loc = r.headers.get("Location") or ""
            if loc.startswith("http"):
                return loc
        except Exception:
            pass
        return pick
    def _parse_korean(self, page_html):
        items, seen = [], set()
        for block in re.findall(r'<article[^>]*>.*?</article>', page_html or "", re.S):
            m = re.search(r'href="(https://koreanpornmovie\.com/(?!(?:tag|category|actors|page)/)[^"]+/)" title="([^"]+)"', block)
            if not m or m.group(1) in seen:
                continue
            title = self._clean(m.group(2))
            if any(w in title.lower() for w in self.BLOCK_WORDS):
                continue
            seen.add(m.group(1))
            pic_m = re.search(r'data-main-thumb="([^"]+)"', block) or\
                re.search(r'<img[^>]+src="(https://koreanpornmovie\.com/wp-content/uploads/[^"]+)"', block)
            pic = (pic_m.group(1).strip() if pic_m else "").replace("&amp;", "&")
            dur = re.search(r'class="duration">.*?</i>\s*([\d:]+)', block, re.S)
            items.append({"vod_id": m.group(1), "vod_name": title, "vod_pic": pic,
                          "vod_remarks": ("韩国粉嫩 " + (dur.group(1) if dur else "")).strip()})
            if len(items) >= 80:
                break
        return items
    def _korean_list(self, page, path):
        path = (path or "home").strip("/")
        if path == "home":
            url = "https://koreanpornmovie.com/" if page <= 1 else\
                "https://koreanpornmovie.com/page/%d/" % page
        else:
            url = "https://koreanpornmovie.com/%s/" % path
            if page > 1:
                url += "page/%d/" % page
        text = self._fetch(url, "https://koreanpornmovie.com/", ua=self.DUA,
                           timeout=5, marker="thumb-block", tries=2)
        return self._parse_korean(text)
    def _korean_search(self, key):
        slug = re.sub(r"[^a-z0-9]+", "-", (key or "").lower()).strip("-")
        _map = {"korean": "korean-erotic", "asian": "asian-erotic", "wife": "wife",
                "sister": "sister", "mother": "mother", "milf": "milf",
                "lesbian": "lesbian", "massage": "massage", "amateur": "amateur",
                "young": "young", "actress": "actress", "romance": "romance",
                "drama": "drama", "nurse": "nurse", "office": "office",
                "uniform": "uniform", "solo": "solo", "masturbation": "masturbation"}
        items = self._korean_list(1, "tag/" + _map.get(slug, slug))
        if items:
            return items
        pool = self._korean_list(1, "home") + self._korean_list(1, "category/korean")
        kw = (key or "").lower()
        hit = [v for v in pool if kw and kw in (v.get("vod_name") or "").lower()]
        return hit or pool[:12]
    def _korean_play(self, page):
        for _try in range(2):
            text = self._fetch(page, "https://koreanpornmovie.com/", ua=self.DUA,
                               timeout=5, marker="koreanporn.stream", tries=2)
            text = (text or "").replace("\\/", "/").replace("&amp;", "&").replace("&quot;", '"')
            cand = [u for u in re.findall(r'https?://koreanporn\.stream/[^"\'<> ]+\.mp4', text)]
            if cand:
                return cand[0]
            cand = [u for u in re.findall(r'https?://[^"\'<> ]+\.mp4', text)
                    if "videopreview" not in u and "preview" not in u.lower()]
            if cand:
                return cand[0]
        return ""
    def _parse_porndig(self, page_html):
        items, seen = [], set()
        text = page_html or ""
        for block in re.split(r'<section id="[^"]*_videos?_', text)[1:] +\
                re.split(r'<section id="search_posts_', text)[1:]:
            block = block[:6000]
            m = re.search(r'href="(/videos/\d+/[^"]+\.html)"[^>]*>([^<]{3,})</a>', block) or\
                re.search(r'href="(/videos/\d+/[^"]+\.html)"[^>]*alt="([^"]+)"', block)
            if not m:
                continue
            url = "https://www.porndig.com" + m.group(1)
            if url in seen:
                continue
            title = self._clean(m.group(2))
            if any(w in title.lower() for w in self.BLOCK_WORDS):
                continue
            seen.add(url)
            pics = re.findall(r'(https://image-cdn\.porndig\.com/thumbs/[^" ]+/\d+x\d+/[^" ]+\.jpg)', block)
            pic = re.sub(r"/\d+x\d+/", "/640x360/", pics[0]) if pics else ""
            dur = re.search(r'bubble_duration"><span>([\d:]+)</span>', block)
            if not dur:
                ds = re.search(r'data-post_duration="(\d+)"', block)
                if ds:
                    sec = int(ds.group(1))
                    dur_txt = "%d:%02d:%02d" % (sec // 3600, sec % 3600 // 60, sec % 60) if sec >= 3600 else "%d:%02d" % (sec // 60, sec % 60)
                else:
                    dur_txt = ""
            else:
                dur_txt = dur.group(1)
            items.append({"vod_id": url, "vod_name": title, "vod_pic": pic,
                          "vod_remarks": ("PornDig " + dur_txt).strip()})
            if len(items) >= 60:
                break
        return items
    def _porndig_list(self, page, path):
        path = (path or "home").strip("/")
        if path == "home":
            url = "https://www.porndig.com/" if page <= 1 else\
                "https://www.porndig.com/page/%d" % page
        else:
            url = "https://www.porndig.com/" + path
            if page > 1:
                url += "/page/%d" % page
        text = self._fetch_race(url, "https://www.porndig.com/",
                                marker="video_item", ua=self.DUA, n=2, timeout=5)
        return self._parse_porndig(text)
    def _porndig_play(self, page, quality):
        text = self._fetch_race(page, "https://www.porndig.com/",
                                marker="videos.porndig.com/player", ua=self.DUA, n=2, timeout=5)
        m = re.search(r'(https://videos\.porndig\.com/player/index/[^"\' ]+)', text or "")
        if not m:
            return ""
        player = m.group(1).replace("&amp;", "&")
        raw = self._fetch(player, page, ua=self.DUA, timeout=5, tries=2)
        raw = (raw or "").replace("\\/", "/").replace("&amp;", "&")
        pairs = re.findall(r'"src":"(https://video-cdn\.porndig\.com/[^"]+\.mp4[^"]*)"[^}]*?"label":"(\d+)p"', raw)
        if not pairs:
            pairs = [(u, q) for q, u in re.findall(r'"label":"(\d+)p"[^}]*?"src":"(https://video-cdn\.porndig\.com/[^"]+\.mp4[^"]*)"', raw)]
        cand = {}
        for u, q in pairs:
            if "av1" in u.lower():
                continue
            cand.setdefault(q, u)
        if not cand:
            return ""
        for want in self._want_order(quality):
            if want in cand:
                return cand[want]
        return cand[sorted(cand, key=lambda x: int(x))[-1]]
    def _parse_teenxy(self, page_html):
        items, seen, seen_pic = [], set(), set()
        text = page_html or ""
        if "404 Not Found" in text or "Best teens of the week" in text:
            return []
        for block in re.findall(r'<p class="item[^"]*">(.*?)</p>', text, re.S):
            m = re.search(r'href="(?:https://teenxy\.com)?(/videos/\d+/[^"]+/)"', block)
            if not m:
                continue
            path = m.group(1)
            if path in seen:
                continue
            seen.add(path)
            title_m = re.search(r'class="title">\s*(.*?)\s*</span>', block, re.S)
            alt_m = re.search(r'alt="([^"]+)"', block)
            title = self._clean(title_m.group(1) if title_m else (alt_m.group(1) if alt_m else ""))
            if not title:
                title = path.strip("/").split("/")[-1].replace("-", " ")
            if any(w in title.lower() for w in self.BLOCK_WORDS):
                continue
            pic_m = re.search(r'data-src="([^"]+)"', block)
            pic = pic_m.group(1) if pic_m else ""
            pm = re.match(r"^/(\d+)/(\d+)/1$", pic)
            if pm:
                pic = "https://icdn04.teenxy.com/%s/%s/preview_360p.mp4.jpg" % (pm.group(1), pm.group(2))
            elif pic.startswith("/"):
                pic = self.HOST + pic
            if ".svg" in pic:
                pic = ""
            if pic and pic in seen_pic:
                pic = ""
            if pic:
                seen_pic.add(pic)
            dur_m = re.search(r'class="duration">\s*([^<]+)</span>', block)
            items.append({"vod_id": self.HOST + path, "vod_name": title, "vod_pic": pic,
                          "vod_remarks": ("TEENXY " + (self._clean(dur_m.group(1)) if dur_m else "")).strip()})
            if len(items) >= 60:
                break
        return items
    def _parse_xv(self, page_html, host, site_name):
        items, seen, seen_pic = [], set(), set()
        for block in (page_html or "").split("thumb-block")[1:]:
            block = block[:6000]
            m = re.search(r'href="(/video[.-][^"]+)"', block)
            if not m:
                continue
            path = m.group(1)
            if path in seen:
                continue
            seen.add(path)
            title_m = re.search(r'class="title">\s*<a[^>]*title="([^"]+)"', block, re.S) or\
                re.search(r'title="([^"]+)"', block)
            title = self._clean(title_m.group(1)) if title_m else path.split("/")[-1].replace("_", " ")
            if any(w in title.lower() for w in self.BLOCK_WORDS):
                continue
            pic_m = re.search(r'data-src="(https?://[^"]+)"', block)
            pic = pic_m.group(1).replace("&amp;", "&") if pic_m else ""
            if pic and pic in seen_pic:
                pic = ""
            if pic:
                seen_pic.add(pic)
            dur_m = re.search(r'class="duration">\s*([^<]+)</span>', block)
            items.append({"vod_id": host + path, "vod_name": title, "vod_pic": pic,
                          "vod_remarks": (site_name + " " +
                                          (self._clean(dur_m.group(1)) if dur_m else "")).strip()})
            if len(items) >= 60:
                break
        return items
    def _parse_porntrex(self, page_html):
        items, seen, seen_pic = [], set(), set()
        for block in (page_html or "").split("video-item")[1:]:
            block = block[:6000]
            m = re.search(r'href="(https://www\.porntrex\.com/video/\d+/[^"]+)"', block)
            if not m:
                continue
            url = m.group(1)
            if url in seen:
                continue
            seen.add(url)
            alt_m = re.search(r'alt="([^"]+)"', block)
            title = self._clean(alt_m.group(1)) if alt_m else url.rstrip("/").split("/")[-1].replace("-", " ")
            if any(w in title.lower() for w in self.BLOCK_WORDS):
                continue
            pic_m = re.search(r'data-src="((?://|https?://)[^"]+\.(?:jpg|webp)[^"]*)"', block)
            pic = pic_m.group(1) if pic_m else ""
            if pic.startswith("//"):
                pic = "https:" + pic
            if pic and pic in seen_pic:
                pic = ""
            if pic:
                seen_pic.add(pic)
            dur_m = re.search(r'class="duration[^"]*">\s*([^<]+)<', block)
            items.append({"vod_id": url, "vod_name": title, "vod_pic": pic,
                          "vod_remarks": ("Porntrex " +
                                          (self._clean(dur_m.group(1)) if dur_m else "")).strip()})
            if len(items) >= 60:
                break
        return items
    def _parse_ph(self, page_html):
        items, seen, seen_pic = [], set(), set()
        for block in (page_html or "").split("pcVideoListItem")[1:]:
            block = block[:6000]
            m = re.search(r'href="(/view_video\.php\?viewkey=[^"]+)"[^>]*title="([^"]+)"', block)
            if m:
                path, title = m.group(1), self._clean(m.group(2))
            else:
                m2 = re.search(r'href="(/view_video\.php\?viewkey=[^"]+)"', block)
                if not m2:
                    continue
                path = m2.group(1)
                alt = re.search(r'alt="([^"]+)"', block)
                title = self._clean(alt.group(1)) if alt else "Pornhub视频"
            if path in seen:
                continue
            seen.add(path)
            if any(w in title.lower() for w in self.BLOCK_WORDS):
                continue
            pic_m = re.search(r'<img[^>]+(?:data-src|src)="(https?://[^"]+)"', block)
            pic = pic_m.group(1).replace("&amp;", "&") if pic_m else ""
            if ".svg" in pic:
                pic = ""
            if pic and pic in seen_pic:
                pic = ""
            if pic:
                seen_pic.add(pic)
            dur_m = re.search(r'class="duration">\s*([^<]+)<', block)
            items.append({"vod_id": "https://www.pornhub.com" + path.replace("&amp;", "&"),
                          "vod_name": title, "vod_pic": pic,
                          "vod_remarks": ("Pornhub " +
                                          (self._clean(dur_m.group(1)) if dur_m else "")).strip()})
            if len(items) >= 60:
                break
        return items
    def _txxx_list(self, page, key=None, asian=False, host="txxx.com", label="TXXX"):
        _capped = host in ("hclips.com", "upornia.com", "hdzog.com")
        if key:
            url = ("https://%s/api/videos2.php?params=86400/str/relevance/60/search..%d.all..&s=%s"
                   % (host, page, quote(key)))
        elif asian:
            url = ("https://%s/api/json/videos2/86400/str/latest-updates/60/categories.asian.%d.all...jsond"
                   % (host, page))
        elif _capped:
            url = ("https://%s/api/json/videos2/86400/str/most-commented/60/..%d.all...jsond"
                   % (host, page))
        else:
            url = ("https://%s/api/json/videos2/86400/str/latest-updates/60/..%d.all...jsond"
                   % (host, page))
        raw = self._fetch_race(url, "https://%s/" % host, marker="videos", n=2, timeout=3)
        try:
            data = json.loads(raw)
        except Exception:
            return []
        items, seen_pic = [], set()
        for v in data.get("videos") or []:
            title = self._clean(v.get("title") or "")
            if not title or any(w in title.lower() for w in self.BLOCK_WORDS):
                continue
            if (v.get("duration") or "") in ("07:59", "08:00"):
                continue
            pic = v.get("scr") or ""
            if pic and pic in seen_pic:
                pic = ""
            if pic:
                seen_pic.add(pic)
            items.append({
                "vod_id": "https://%s/videos/%s/%s/" % (host, v.get("video_id"), v.get("dir") or ""),
                "vod_name": title, "vod_pic": pic,
                "vod_remarks": (label + " " + (v.get("duration") or "")).strip(),
            })
        return items
