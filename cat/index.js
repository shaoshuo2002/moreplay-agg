// 鲍鱼tv4.0 猫源版 (CatVod Node bundle, MiraPlay index.js.md5)
// 基于 tvbox164 转写: 856分类/32站, 首页10条全Nikia正片, 短片<=120秒+8:00封顶剔除,
// EliteBabes预览如实标(正片付费不攻), 画质官网有哪档给哪档。单文件无依赖(Node>=14)。
'use strict';
const http = require('node:http');
const https = require('node:https');
const crypto = require('node:crypto');
const DATA = {"cats":[["nikia|recommend","Nikia·推荐"],["aijiao|madouchuanmei","爱交·麻豆传媒免费"],["aijiao|tianmeichuanmei","爱交·天美传媒免费"],["aijiao|tangxin","爱交·糖心Vlog免费"],["aijiao|bingganjiejie","爱交·饼干姐姐免费"],["aijiao|hongkongdoll","爱交·玩偶姐姐免费"],["aijiao|guodongchuanmei","爱交·果冻传媒免费"],["aijiao|xingkongchuanmei","爱交·星空传媒免费"],["aijiao|jingdong","爱交·精东传媒免费"],["aijiao|91zhipianchang","爱交·91制片厂免费"],["aijiao|tag:探花","爱交·探花免费"],["xnxx|Jelly Media","XNXX·天美免费搜索"],["eporner|糖心","Eporner·糖心Vlog免费搜索"],["eporner|玩偶姐姐","Eporner·玩偶姐姐免费搜索"],["xv|麻豆","XVideos·麻豆免费搜索"],["xnxx|madou","XNXX·麻豆免费搜索"],["txxx|麻豆","TXXX·麻豆免费搜索"],["upornia|麻豆","Upornia·麻豆免费搜索"],["hdzog|麻豆","HDZog·麻豆免费搜索"],["eporner|madou","Eporner·麻豆免费搜索"],["xv|chinese webcam","XVideos·中国网红搜索"],["xv|tanhua chinese","XVideos·探花搜索"],["xv|chinese couple","XVideos·糖心搜索"],["xv|Jelly Media","XVideos·天美免费搜索"],["xv|chinese pink","XVideos·蜜桃搜索"],["xv|91CM","XVideos·91制片厂搜索"],["teenxy|asian-porn","TEENXY·🌏亚洲"],["xv|korean girl","XVideos·韩国"],["xv|japanese","XVideos·日本"],["xv|thai","XVideos·泰国"],["xv|vietnamese","XVideos·越南"],["xv|filipina","XVideos·菲律宾"],["xv|indonesian","XVideos·印尼"],["xv|malaysian","XVideos·马来西亚"],["xv|taiwanese girl","XVideos·台湾"],["xv|hong kong girl","XVideos·香港"],["xv|asian long legs","XVideos·亚洲大长腿"],["xv|asian model","XVideos·亚洲"],["xv|asian pink pussy close up","XVideos·亚洲特写搜索"],["xv|asian camgirl goddess","XVideos·亚洲主播女神搜索"],["xnxx|asian","XNXX·亚洲"],["porntrex|categories/asian","Porntrex·亚洲"],["ph|asian","Pornhub·亚洲"],["elitebabes|asian","EliteBabes·亚洲搜索"],["teenxy|japanese-porn","TEENXY·🇯🇵日本"],["youporn|asian","YouPorn·亚洲"],["redtube|asian","RedTube·亚洲"],["tube8|asian","Tube8·亚洲"],["eporner|asian","Eporner·亚洲"],["pornone|asian","PornOne·亚洲"],["xhamster|asian","xHamster·亚洲"],["txxx|asian","TXXX·亚洲"],["sunporno|asian","SunPorno·亚洲"],["pornzog|asian","PornZog·亚洲"],["rule34|asian","Rule34Video·亚洲"],["hclips|asian","HClips·亚洲"],["upornia|asian","Upornia·亚洲"],["hdzog|asian","HDZog·亚洲"],["youporn|japanese","YouPorn·日本"],["youporn|korean","YouPorn·韩国"],["redtube|japanese","RedTube·日本"],["redtube|korean","RedTube·韩国"],["tube8|japanese","Tube8·日本"],["tube8|korean","Tube8·韩国"],["eporner|japanese","Eporner·日本"],["eporner|korean","Eporner·韩国"],["pornone|japanese","PornOne·日本"],["pornone|korean","PornOne·韩国"],["xhamster|japanese","xHamster·日本"],["xhamster|korean","xHamster·韩国"],["txxx|japanese","TXXX·日本"],["txxx|korean","TXXX·韩国"],["pornzog|japanese","PornZog·日本"],["pornzog|korean","PornZog·韩国"],["rule34|japanese","Rule34Video·日本"],["rule34|korean","Rule34Video·韩国"],["hclips|japanese","HClips·日本"],["hclips|korean","HClips·韩国"],["upornia|japanese","Upornia·日本"],["upornia|korean","Upornia·韩国"],["hdzog|japanese","HDZog·日本"],["hdzog|korean","HDZog·韩国"],["thumbzilla|asian","Thumbzilla·亚洲"],["thumbzilla|japanese","Thumbzilla·日本"],["thumbzilla|korean","Thumbzilla·韩国"],["sunporno|japanese","SunPorno·日本"],["sunporno|korean","SunPorno·韩国"],["empflix|asian","EmpFlix·亚洲"],["empflix|japanese","EmpFlix·日本"],["empflix|korean","EmpFlix·韩国"],["elitebabes|korean","EliteBabes·韩国搜索"],["beeg|asian","Beeg·亚洲"],["beeg|japanese","Beeg·日本"],["beeg|korean","Beeg·韩国"],["beeg|chinese","Beeg·中国"],["beeg|thai","Beeg·泰国"],["cb|asia","Chaturbate·直播·亚洲"],["cb|asia_female","Chaturbate·直播·亚洲女"],["cb|chinese","Chaturbate·直播·中国"],["sc|chinese","Stripchat·直播·中国"],["sc|asia","Stripchat·直播·亚洲"],["ph|search/japanese","Pornhub·日本"],["ph|search/korean","Pornhub·韩国"],["xnxx|japanese","XNXX·日本"],["xnxx|korean","XNXX·韩国"],["xnxx|chinese","XNXX·中国"],["xnxx|thai","XNXX·泰国"],["youporn|thai","YouPorn·泰国"],["redtube|chinese","RedTube·中国"],["redtube|thai","RedTube·泰国"],["tube8|chinese","Tube8·中国"],["tube8|thai","Tube8·泰国"],["thumbzilla|chinese","Thumbzilla·中国"],["thumbzilla|thai","Thumbzilla·泰国"],["eporner|tag:chinese","Eporner·中国"],["eporner|tag:thai","Eporner·泰国"],["eporner|tag:pinay","Eporner·菲律宾"],["pornone|chinese","PornOne·中国"],["pornone|thai","PornOne·泰国"],["xhamster|chinese","xHamster·中国"],["sunporno|chinese","SunPorno·中国"],["sunporno|thai","SunPorno·泰国"],["empflix|chinese","EmpFlix·中国"],["empflix|thai","EmpFlix·泰国"],["pornzog|chinese","PornZog·中国"],["pornzog|thai","PornZog·泰国"],["elitebabes|chinese","EliteBabes·中国搜索"],["txxx|chinese","TXXX·中国"],["txxx|thai","TXXX·泰国"],["hclips|chinese","HClips·中国"],["hclips|thai","HClips·泰国"],["upornia|chinese","Upornia·中国"],["upornia|thai","Upornia·泰国"],["hdzog|chinese","HDZog·中国"],["hdzog|thai","HDZog·泰国"],["ph|search/chinese","Pornhub·中国"],["ph|search/thai","Pornhub·泰国"],["porntrex|categories/japanese","Porntrex·日本"],["teenxy|search/vietnamese","TEENXY·🇻🇳越南搜索"],["teenxy|search/filipina","TEENXY·🇵🇭菲律宾搜索"],["teenxy|search/chinese%20beautiful","TEENXY·🇨🇳中国精选搜索"],["teenxy|search/japanese%20beautiful","TEENXY·🇯🇵日本精选搜索"],["teenxy|search/thai%20beautiful","TEENXY·🇹🇭泰国精选搜索"],["teenxy|search/chinese","TEENXY·🇨🇳中国搜索"],["teenxy|search/thai","TEENXY·🇹🇭泰国搜索"],["teenxy|search/korean","TEENXY·🇰🇷韩国搜索"],["javtiful|videos","Javtiful·日本全部最新"],["javtiful|videos?sort=most_viewed","Javtiful·日本热门"],["javtiful|videos?sort=most_liked","Javtiful·日本精选"],["javtiful|category/beautiful-girl","Javtiful·日本美女粉嫩"],["javtiful|category/big-tits","Javtiful·日本大胸"],["javtiful|category/chinese-av","Javtiful·中国"],["javtiful|category/cosplay","Javtiful·日本Cosplay"],["javtiful|category/amateur","Javtiful·日本素人"],["javtiful|category/office-lady","Javtiful·日本OL"],["javtiful|category/nurse","Javtiful·日本护士"],["javtiful|category/drama","Javtiful·日本剧情"],["javtiful|category/affair","Javtiful·日本出轨"],["javtiful|category/married-woman","Javtiful·日本人妻"],["javtiful|category/milf","Javtiful·日本熟女"],["javtiful|category/female-boss","Javtiful·日本女上司"],["javtiful|category/mature-woman","Javtiful·日本成熟女人"],["av123|all","123AV·日本全部最新"],["av123|hot","123AV·日本热门"],["av123|all?sort=week","123AV·日本周榜"],["av123|genres/beautiful-girl","123AV·日本美女粉嫩"],["av123|genres/slender","123AV·日本身材苗条"],["av123|genres/shaved-pussy","123AV·日本白虎粉嫩"],["av123|genres/big-tits","123AV·日本大胸"],["av123|genres/beautiful-breasts","123AV·日本美乳"],["av123|genres/big-ass","123AV·日本美臀"],["av123|genres/solowork","123AV·日本自慰单人"],["av123|genres/squirting","123AV·日本喷水"],["av123|genres/creampie","123AV·日本中出"],["av123|genres/amateur","123AV·日本素人"],["av123|genres/high-vision","123AV·日本高画质"],["av123|genres/drama","123AV·日本剧情"],["av123|genres/older-sister","123AV·日本姐姐"],["av123|makers/s-cute","123AV·日本S-Cute粉嫩"],["sexvid|c/asian/duration","Sexvid·亚洲粉嫩"],["sexvid|c/japanese/duration","Sexvid·日本粉嫩"],["sexvid|c/chinese/duration","Sexvid·中国"],["sexvid|c/thai/duration","Sexvid·泰国"],["sexvid|c/asian/date","Sexvid·亚洲最新"],["sexvid|c/japanese/date","Sexvid·日本最新"],["zbporn|categories/asian","ZBPorn·亚洲粉嫩"],["zbporn|categories/japanese","ZBPorn·日本粉嫩"],["zbporn|search/chinese","ZBPorn·中国搜索"],["zbporn|search/thai","ZBPorn·泰国搜索"],["zbporn|search/korean","ZBPorn·韩国搜索"],["zbporn|search/filipina","ZBPorn·菲律宾搜索"],["korean|home","韩国粉嫩·全部最新"],["korean|category/korean","韩国粉嫩·韩国电影"],["korean|tag/korean-erotic","韩国粉嫩·韩国情色粉嫩"],["korean|tag/asian-erotic","韩国粉嫩·亚洲情色"],["korean|tag/beautiful-girl","韩国粉嫩·美女粉嫩"],["korean|tag/actress","韩国粉嫩·女演员"],["korean|tag/celebrity-porn-movies","韩国粉嫩·明星女神"],["korean|tag/young","韩国粉嫩·年轻美女"],["korean|tag/big-tits","韩国粉嫩·大胸"],["korean|tag/nude-boobs","韩国粉嫩·美乳"],["korean|tag/wife","韩国粉嫩·人妻"],["korean|tag/sister","韩国粉嫩·姐姐"],["korean|tag/mother","韩国粉嫩·妈妈"],["korean|tag/milf","韩国粉嫩·熟女"],["korean|tag/amateur","韩国粉嫩·素人"],["korean|tag/lesbian","韩国粉嫩·女同"],["korean|tag/massage","韩国粉嫩·按摩"],["korean|tag/uniform","韩国粉嫩·制服"],["korean|tag/nurse","韩国粉嫩·护士"],["korean|tag/office","韩国粉嫩·办公室OL"],["korean|tag/romance","韩国粉嫩·浪漫剧情"],["korean|tag/drama","韩国粉嫩·剧情"],["korean|tag/creampie","韩国粉嫩·中出"],["korean|tag/korean-sex","韩国粉嫩·韩国性爱"],["korean|tag/solo","韩国粉嫩·单人"],["korean|tag/threesome","韩国粉嫩·三人"],["korean|tag/hd","韩国粉嫩·高画质"],["korean|tag/korean-adult-movies","韩国粉嫩·韩国成人电影"],["porndig|channels/38/asian","PornDig·亚洲粉嫩"],["porndig|videos/s=thai","PornDig·泰国搜索"],["porndig|studios/42/javhd.html","PornDig·日本JAV"],["teenxy|beautiful","TEENXY·精选"],["teenxy|search/blonde%20beautiful","TEENXY·金发美女搜索"],["teenxy|search/brunette%20beautiful","TEENXY·黑发美女搜索"],["teenxy|search/WOWGIRLS","TEENXY·WOWGIRLS高画质搜索"],["xv|femjoy","XVideos·Femjoy搜索"],["xv|playboy","XVideos·Playboy搜索"],["teenxy|search/Vixen","TEENXY·Vixen搜索"],["teenxy|search/X-Art","TEENXY·X-Art搜索"],["teenxy|search/Joymii","TEENXY·Joymii搜索"],["xv|pink pussy hd","XVideos·粉逼高清搜索"],["xv|vixen","XVideos·Vixen搜索"],["xv|metart x","XVideos·MetArtX搜索"],["xv|pink pussy masturbation","XVideos·粉逼扣逼搜索"],["xv|pink pussy close up","XVideos·特写搜索"],["xv|puffy pink pussy closeup","XVideos·馒头特写搜索"],["xv|shaved pink pussy","XVideos·白虎搜索"],["xv|puffy pussy","XVideos·馒头搜索"],["teenxy|babe","TEENXY·美女"],["teenxy|close-up","TEENXY·特写"],["teenxy|bald-pussies","TEENXY·白虎"],["empflix|new","EmpFlix·精选"],["beeg|pink","Beeg·粉逼"],["pornzog|pink-pussy","PornZog·粉逼"],["pornzog|close-up","PornZog·特写"],["teenxy|search/russian%20beautiful","TEENXY·🇷🇺俄罗斯精选搜索"],["teenxy|search/ukrainian%20beautiful","TEENXY·🇺🇦乌克兰精选搜索"],["teenxy|search/czech%20beautiful","TEENXY·🇨🇿捷克精选搜索"],["teenxy|search/british%20beautiful","TEENXY·🇬🇧英国精选搜索"],["teenxy|search/french%20beautiful","TEENXY·🇫🇷法国精选搜索"],["teenxy|search/italian%20beautiful","TEENXY·🇮🇹意大利精选搜索"],["teenxy|search/latina%20beautiful","TEENXY·🌎拉丁精选搜索"],["teenxy|search/european%20beautiful","TEENXY·🇪🇺欧洲精选搜索"],["elitebabes|metart","EliteBabes·MetArt视频搜索"],["sexvid|c/babes/duration","Sexvid·美女粉嫩"],["sexvid|c/petite/duration","Sexvid·身材苗条"],["sexvid|c/shaved/duration","Sexvid·白虎粉嫩"],["zbporn|categories/babes","ZBPorn·美女粉嫩"],["zbporn|categories/brunettes","ZBPorn·黑发美女"],["zbporn|categories/blondes","ZBPorn·金发美女"],["zbporn|categories/close-ups","ZBPorn·特写粉嫩"],["zbporn|categories/hd-videos","ZBPorn·高画质"],["porndig|channels/34/young","PornDig·年轻美女"],["porndig|videos/s=petite","PornDig·身材苗条搜索"],["porndig|channels/67/small-tits","PornDig·小胸粉嫩"],["porndig|channels/1243/erotic","PornDig·情色粉嫩"],["porndig|channels/36/blonde","PornDig·金发美女"],["aijiao|tag:按摩","爱交·按摩免费"],["xv|chinese massage","XVideos·按摩店搜索"],["aijiao|tag:自拍","爱交·自拍免费"],["xv|asian selfie masturbation","XVideos·自拍搜索"],["teenxy|russian-porno","TEENXY·🇷🇺俄罗斯"],["teenxy|couple","TEENXY·双人"],["teenxy|lesbians","TEENXY·女同"],["teenxy|search/21Naturals","TEENXY·21Naturals搜索"],["teenxy|search/Bellesa","TEENXY·Bellesa搜索"],["teenxy|search/Nubiles","TEENXY·Nubiles搜索"],["teenxy|search/female masturbation","TEENXY·自慰搜索"],["teenxy|search/Twistys","TEENXY·Twistys搜索"],["teenxy|search/Brazzers","TEENXY·Brazzers搜索"],["teenxy|search/Tushy","TEENXY·Tushy搜索"],["teenxy|search/Blacked","TEENXY·Blacked搜索"],["teenxy|search/Mofos","TEENXY·Mofos搜索"],["teenxy|search/blonde","TEENXY·金发搜索"],["teenxy|search/brunette","TEENXY·黑发搜索"],["xv|mpl studios","XVideos·MPL搜索"],["xv|trans man pussy","XVideos·男生带逼搜索"],["xv|indian girl","XVideos·印度"],["xv|ukrainian","XVideos·乌克兰"],["xv|american","XVideos·美国"],["xv|british","XVideos·英国"],["xv|french","XVideos·法国"],["xv|german","XVideos·德国"],["xv|italian","XVideos·意大利"],["xv|spanish","XVideos·西班牙"],["xv|brazilian","XVideos·巴西"],["xv|latina","XVideos·拉丁"],["xv|arab","XVideos·阿拉伯"],["xv|turkish","XVideos·土耳其"],["xv|canadian","XVideos·加拿大"],["xv|australian","XVideos·澳大利亚"],["xv|polish","XVideos·波兰"],["xv|czech","XVideos·捷克"],["xv|hungarian","XVideos·匈牙利"],["xv|romanian","XVideos·罗马尼亚"],["xv|bulgarian","XVideos·保加利亚"],["xv|greek","XVideos·希腊"],["xv|portuguese","XVideos·葡萄牙"],["xv|dutch","XVideos·荷兰"],["xv|swedish","XVideos·瑞典"],["xv|norwegian girl","XVideos·挪威"],["xv|denmark","XVideos·丹麦"],["xv|finnish","XVideos·芬兰"],["xv|mexican","XVideos·墨西哥"],["xv|colombian","XVideos·哥伦比亚"],["xv|argentinian","XVideos·阿根廷"],["xv|chilean","XVideos·智利"],["xv|peruvian","XVideos·秘鲁"],["xv|home","XVideos·首页全部"],["xv|russian","XVideos·俄罗斯"],["xv|standing carry","XVideos·站着抱起搜索"],["xv|standing","XVideos·站着高难度搜索"],["ph|search/onlyfans","Pornhub·OnlyFans"],["ph|search/fansly","Pornhub·Fansly"],["xv|brazzers","XVideos·Brazzers搜索"],["xv|manyvids","XVideos·ManyVids搜索"],["xv|jk uniform cosplay","XVideos·JK制服搜索"],["xv|black stockings","XVideos·黑丝搜索"],["xv|european pink pussy","XVideos·欧洲"],["xv|shemale","XVideos·人妖搜索"],["xv|trans girl","XVideos·变性搜索"],["xv|trans man","XVideos·变性男生搜索"],["xv|masturbation","XVideos·自慰搜索"],["xv|futanari","XVideos·双性人搜索"],["xv|gay","XVideos·男同搜索"],["xv|viv thomas","XVideos·VivThomas搜索"],["xv|the life erotic","XVideos·LifeErotic搜索"],["xv|rylsky art","XVideos·Rylsky搜索"],["xv|chinese subtitles","XVideos·中文字幕搜索"],["xv|digital desire","XVideos·DigitalDesire搜索"],["xv|ftv girls","XVideos·FTVGirls搜索"],["xv|erika lust","XVideos·ErikaLust搜索"],["xv|slayed lesbian","XVideos·Slayed搜索"],["xv|girlfriends films","XVideos·Girlfriends搜索"],["xv|new sensations","XVideos·NewSensations搜索"],["xv|elegant angel","XVideos·ElegantAngel搜索"],["xv|xl girls","XVideos·XLGirls搜索"],["xv|reality kings","XVideos·RealityKings搜索"],["xv|naughty america","XVideos·NaughtyAmerica搜索"],["xv|bang bros","XVideos·BangBros搜索"],["xv|jules jordan","XVideos·JulesJordan搜索"],["xv|fake taxi","XVideos·FakeTaxi搜索"],["xv|evil angel","XVideos·EvilAngel搜索"],["xv|digital playground","XVideos·DigitalPlayground搜索"],["xv|wicked pictures","XVideos·Wicked搜索"],["xv|mile high","XVideos·MileHigh搜索"],["xv|blacked raw","XVideos·BlackedRaw搜索"],["xv|tushy raw","XVideos·TushyRaw搜索"],["xv|naked news","XVideos·裸体新闻搜索"],["xv|mutual masturbation","XVideos·互相自慰搜索"],["xv|chaturbate","XVideos·Chaturbate回放搜索"],["xv|stripchat asian goddess","XVideos·Stripchat搜索"],["xv|spankbang pink","XVideos·SpankBang搜索"],["xv|european model","XVideos·欧美"],["xv|lesbian two girls","XVideos·女女搜索"],["xnxx|home","XNXX·热门趋势"],["porntrex|latest-updates","Porntrex·最新"],["porntrex|search/Nikia","Porntrex·Nikia搜索"],["porntrex|categories/shemale","Porntrex·人妖"],["ph|mv","Pornhub·热门趋势"],["xv|hq porner","XVideos·HQPorner搜索"],["elitebabes|new","EliteBabes·全部最新"],["teenxy|search/UltraFilms","TEENXY·UltraFilms搜索"],["teenxy|new","TEENXY·全部最新"],["teenxy|best","TEENXY·热门趋势"],["teenxy|amateur-porn","TEENXY·素人"],["teenxy|skinny","TEENXY·瘦"],["teenxy|smalltits","TEENXY·小胸"],["teenxy|anal","TEENXY·肛交"],["teenxy|blowjobs","TEENXY·口交"],["teenxy|american-porn","TEENXY·🇺🇸美国"],["teenxy|ass-licking","TEENXY·舔臀"],["teenxy|big-beautiful-woman","TEENXY·丰满"],["teenxy|bdsm","TEENXY·BDSM"],["teenxy|bathroom","TEENXY·浴室"],["teenxy|beach","TEENXY·海滩"],["teenxy|best-friend","TEENXY·闺蜜"],["teenxy|big-ass","TEENXY·大屁股"],["teenxy|big-black-cock","TEENXY·黑人大鸡吧"],["teenxy|big-cock","TEENXY·大鸡吧"],["teenxy|bigtits","TEENXY·大胸"],["teenxy|big-white-cock","TEENXY·白人大鸡吧"],["teenxy|black-porn","TEENXY·黑人专区"],["teenxy|blonde-with-big-tits","TEENXY·金发大胸"],["teenxy|bondage","TEENXY·捆绑"],["teenxy|brazil-porno","TEENXY·🇧🇷巴西"],["teenxy|british-porn","TEENXY·🇬🇧英国"],["teenxy|brunette-with-big-tits","TEENXY·黑发大胸"],["teenxy|brutal","TEENXY·粗暴"],["teenxy|bustygirls","TEENXY·丰满女"],["teenxy|fuck-in-car","TEENXY·车震"],["teenxy|casting","TEENXY·试镜"],["teenxy|chubby","TEENXY·微胖"],["teenxy|clothed","TEENXY·穿衣"],["teenxy|compilation","TEENXY·合集"],["teenxy|cosplay","TEENXY·Cosplay"],["teenxy|cougar","TEENXY·熟女姐姐"],["teenxy|creampie","TEENXY·中出"],["teenxy|cuckold","TEENXY·绿帽"],["teenxy|doggystyle","TEENXY·后入"],["teenxy|ebony","TEENXY·黑人"],["teenxy|fetish","TEENXY·恋物"],["teenxy|fingering","TEENXY·扣逼"],["teenxy|gangbang","TEENXY·群交"],["teenxy|interracial","TEENXY·跨种族"],["teenxy|lingerie","TEENXY·内衣"],["teenxy|massage","TEENXY·按摩"],["teenxy|milf","TEENXY·熟女"],["teenxy|orgasm","TEENXY·高潮"],["teenxy|outdoor","TEENXY·户外"],["teenxy|petite","TEENXY·娇小"],["teenxy|pov","TEENXY·POV"],["teenxy|public","TEENXY·公共场所"],["teenxy|redhead","TEENXY·红发"],["teenxy|shower","TEENXY·淋浴"],["teenxy|stockings","TEENXY·丝袜"],["teenxy|threesome","TEENXY·三人"],["teenxy|uniform","TEENXY·制服"],["teenxy|voyeur","TEENXY·偷窥"],["teenxy|wife","TEENXY·人妻"],["teenxy|pussy-licking","TEENXY·舔逼"],["teenxy|indian-porn","TEENXY·🇮🇳印度"],["teenxy|hard","TEENXY·硬核"],["teenxy|female-masturbation","TEENXY·女生自慰"],["teenxy|solo-girls","TEENXY·女生单人"],["teenxy|handjobs","TEENXY·手活"],["xnxx|all","XNXX·全部搜索"],["ph|new","Pornhub·最新"],["youporn|new","YouPorn·首页全部"],["redtube|new","RedTube·全部最新"],["tube8|new","Tube8·全部最新"],["eporner|new","Eporner·首页全部"],["pornone|new","PornOne·首页全部"],["xhamster|new","xHamster·全部最新"],["txxx|new","TXXX·全部最新"],["thumbzilla|new","Thumbzilla·首页全部"],["sunporno|new","SunPorno·热门趋势"],["pornzog|new","PornZog·最新"],["rule34|new","Rule34Video·全部最新"],["hclips|new","HClips·全部最新"],["upornia|new","Upornia·全部最新"],["hdzog|new","HDZog·全部最新"],["youporn|russian","YouPorn·俄罗斯"],["youporn|lesbian","YouPorn·女同"],["redtube|russian","RedTube·俄罗斯"],["redtube|lesbian","RedTube·女同"],["tube8|russian","Tube8·俄罗斯"],["tube8|lesbian","Tube8·女同"],["eporner|russian","Eporner·俄罗斯"],["eporner|lesbian","Eporner·女同"],["pornone|russian","PornOne·俄罗斯"],["pornone|lesbian","PornOne·女同"],["xhamster|russian","xHamster·俄罗斯"],["xhamster|lesbian","xHamster·女同"],["txxx|russian","TXXX·俄罗斯"],["txxx|lesbian","TXXX·女同"],["pornzog|russian","PornZog·俄罗斯"],["pornzog|lesbian","PornZog·女同"],["rule34|russian","Rule34Video·俄罗斯"],["rule34|lesbian","Rule34Video·女同"],["hclips|russian","HClips·俄罗斯"],["hclips|lesbian","HClips·女同"],["upornia|russian","Upornia·俄罗斯"],["upornia|lesbian","Upornia·女同"],["hdzog|russian","HDZog·俄罗斯"],["hdzog|lesbian","HDZog·女同"],["thumbzilla|russian","Thumbzilla·俄罗斯"],["thumbzilla|lesbian","Thumbzilla·女同"],["sunporno|russian","SunPorno·俄罗斯"],["empflix|russian","EmpFlix·俄罗斯"],["empflix|lesbian","EmpFlix·女同"],["elitebabes|lesbian","EliteBabes·女同搜索"],["beeg|index","Beeg·首页全部"],["beeg|russian","Beeg·俄罗斯"],["beeg|lesbian","Beeg·女同"],["beeg|milf","Beeg·熟女"],["cb|all","Chaturbate·直播·全部"],["cb|female","Chaturbate·直播·女"],["cb|couple","Chaturbate·直播·情侣"],["cb|trans","Chaturbate·直播·变性"],["sc|all","Stripchat·直播·全部"],["sc|couple","Stripchat·直播·情侣"],["sc|trans","Stripchat·直播·变性"],["sunporno|lesbian","SunPorno·女同"],["ph|search/russian","Pornhub·俄罗斯"],["ph|search/lesbian","Pornhub·女同"],["xnxx|russian","XNXX·俄罗斯"],["xnxx|lesbian","XNXX·女同"],["xnxx|indian","XNXX·印度"],["xnxx|latina","XNXX·拉丁"],["xnxx|milf","XNXX·熟女"],["xnxx|shemale","XNXX·人妖"],["xnxx|cosplay","XNXX·Cosplay"],["xnxx|stockings","XNXX·丝袜"],["xnxx|masturbation","XNXX·自慰"],["youporn|indian","YouPorn·印度"],["youporn|latina","YouPorn·拉丁"],["youporn|ebony","YouPorn·黑人"],["youporn|milf","YouPorn·熟女"],["youporn|amateur","YouPorn·素人"],["youporn|masturbation","YouPorn·自慰"],["youporn|transgender","YouPorn·变性"],["youporn|cosplay","YouPorn·Cosplay"],["youporn|webcam","YouPorn·主播"],["redtube|blonde","RedTube·金发"],["redtube|indian","RedTube·印度"],["redtube|latina","RedTube·拉丁"],["redtube|ebony","RedTube·黑人"],["redtube|milf","RedTube·熟女"],["redtube|amateur","RedTube·素人"],["redtube|masturbation","RedTube·自慰"],["redtube|transgender","RedTube·变性"],["redtube|cosplay","RedTube·Cosplay"],["redtube|webcam","RedTube·主播"],["tube8|blonde","Tube8·金发"],["tube8|indian","Tube8·印度"],["tube8|latina","Tube8·拉丁"],["tube8|ebony","Tube8·黑人"],["tube8|milf","Tube8·熟女"],["tube8|amateur","Tube8·素人"],["tube8|masturbation","Tube8·自慰"],["tube8|transgender","Tube8·变性"],["tube8|cosplay","Tube8·Cosplay"],["tube8|webcam","Tube8·主播"],["thumbzilla|indian","Thumbzilla·印度"],["thumbzilla|latina","Thumbzilla·拉丁"],["thumbzilla|ebony","Thumbzilla·黑人"],["thumbzilla|blonde","Thumbzilla·金发"],["thumbzilla|milf","Thumbzilla·熟女"],["thumbzilla|amateur","Thumbzilla·素人"],["thumbzilla|cosplay","Thumbzilla·Cosplay"],["thumbzilla|webcam","Thumbzilla·主播"],["thumbzilla|bigass","Thumbzilla·大屁股"],["thumbzilla|small-tits","Thumbzilla·小胸"],["thumbzilla|threesome","Thumbzilla·三人"],["thumbzilla|pussy-licking","Thumbzilla·舔逼"],["eporner|tag:indian","Eporner·印度"],["eporner|tag:latina","Eporner·拉丁"],["eporner|ebony","Eporner·黑人"],["eporner|shemale","Eporner·人妖"],["eporner|pregnant","Eporner·孕妇"],["eporner|cosplay","Eporner·Cosplay"],["eporner|webcam","Eporner·主播"],["eporner|blonde","Eporner·金发"],["eporner|uniform","Eporner·制服"],["pornone|indian","PornOne·印度"],["pornone|latina","PornOne·拉丁"],["pornone|ebony","PornOne·黑人"],["pornone|blonde","PornOne·金发"],["pornone|milf","PornOne·熟女"],["pornone|amateur","PornOne·素人"],["pornone|shemale","PornOne·人妖"],["pornone|pregnant","PornOne·孕妇"],["pornone|cosplay","PornOne·Cosplay"],["pornone|onlyfans","PornOne·OnlyFans"],["pornone|stockings","PornOne·丝袜"],["pornone|massage","PornOne·按摩"],["xhamster|indian","xHamster·印度"],["xhamster|latina","xHamster·拉丁"],["xhamster|black","xHamster·黑人"],["xhamster|blonde","xHamster·金发"],["xhamster|milf","xHamster·熟女"],["xhamster|amateur","xHamster·素人"],["xhamster|futanari","xHamster·双性人"],["xhamster|pregnant","xHamster·孕妇"],["xhamster|cosplay","xHamster·Cosplay"],["xhamster|stockings","xHamster·丝袜"],["xhamster|uncensored","xHamster·无码"],["sunporno|indian","SunPorno·印度"],["sunporno|latina","SunPorno·拉丁"],["sunporno|ebony","SunPorno·黑人"],["sunporno|blonde","SunPorno·金发"],["sunporno|milf","SunPorno·熟女"],["sunporno|amateur","SunPorno·素人"],["sunporno|shemale","SunPorno·人妖"],["sunporno|pregnant","SunPorno·孕妇"],["sunporno|cosplay","SunPorno·Cosplay"],["sunporno|stockings","SunPorno·丝袜"],["sunporno|massage","SunPorno·按摩"],["empflix|indian","EmpFlix·印度"],["empflix|latina","EmpFlix·拉丁"],["empflix|ebony","EmpFlix·黑人"],["empflix|blonde","EmpFlix·金发"],["empflix|milf","EmpFlix·熟女"],["empflix|amateur","EmpFlix·素人"],["empflix|shemale","EmpFlix·人妖"],["empflix|cosplay","EmpFlix·Cosplay"],["empflix|webcam","EmpFlix·主播"],["empflix|stockings","EmpFlix·丝袜"],["empflix|massage","EmpFlix·按摩"],["pornzog|indian","PornZog·印度"],["pornzog|latina","PornZog·拉丁"],["pornzog|ebony","PornZog·黑人"],["pornzog|blonde","PornZog·金发"],["pornzog|milf","PornZog·熟女"],["pornzog|amateur","PornZog·素人"],["pornzog|futanari","PornZog·双性人"],["pornzog|pregnant","PornZog·孕妇"],["pornzog|cosplay","PornZog·Cosplay"],["pornzog|ukrainian","PornZog·乌克兰"],["rule34|futanari","Rule34Video·双性人"],["rule34|yuri","Rule34Video·百合"],["rule34|milf","Rule34Video·熟女"],["rule34|cosplay","Rule34Video·Cosplay"],["rule34|creampie","Rule34Video·中出"],["rule34|anal","Rule34Video·肛交"],["rule34|maid","Rule34Video·女仆"],["rule34|nurse","Rule34Video·护士"],["rule34|pregnant","Rule34Video·孕妇"],["rule34|stockings","Rule34Video·丝袜"],["rule34|tentacles","Rule34Video·触手"],["rule34|uncensored","Rule34Video·无码"],["rule34|ahegao","Rule34Video·阿嘿颜"],["elitebabes|blonde","EliteBabes·金发搜索"],["elitebabes|brunette","EliteBabes·黑发搜索"],["elitebabes|lingerie","EliteBabes·内衣搜索"],["elitebabes|stockings","EliteBabes·丝袜搜索"],["elitebabes|cosplay","EliteBabes·Cosplay搜索"],["elitebabes|petite","EliteBabes·娇小搜索"],["elitebabes|solo","EliteBabes·单人搜索"],["elitebabes|milf","EliteBabes·熟女搜索"],["elitebabes|indian","EliteBabes·印度搜索"],["elitebabes|latina","EliteBabes·拉丁搜索"],["txxx|indian","TXXX·印度"],["txxx|latina","TXXX·拉丁"],["txxx|ebony","TXXX·黑人"],["txxx|blonde","TXXX·金发"],["txxx|milf","TXXX·熟女"],["txxx|amateur","TXXX·素人"],["txxx|shemale","TXXX·人妖"],["txxx|cosplay","TXXX·Cosplay"],["txxx|webcam","TXXX·主播"],["txxx|onlyfans","TXXX·OnlyFans"],["txxx|stockings","TXXX·丝袜"],["txxx|massage","TXXX·按摩"],["hclips|indian","HClips·印度"],["hclips|latina","HClips·拉丁"],["hclips|ebony","HClips·黑人"],["hclips|blonde","HClips·金发"],["hclips|milf","HClips·熟女"],["hclips|amateur","HClips·素人"],["hclips|shemale","HClips·人妖"],["hclips|cosplay","HClips·Cosplay"],["hclips|webcam","HClips·主播"],["hclips|onlyfans","HClips·OnlyFans"],["hclips|stockings","HClips·丝袜"],["hclips|massage","HClips·按摩"],["upornia|indian","Upornia·印度"],["upornia|latina","Upornia·拉丁"],["upornia|ebony","Upornia·黑人"],["upornia|blonde","Upornia·金发"],["upornia|milf","Upornia·熟女"],["upornia|amateur","Upornia·素人"],["upornia|shemale","Upornia·人妖"],["upornia|cosplay","Upornia·Cosplay"],["upornia|webcam","Upornia·主播"],["upornia|onlyfans","Upornia·OnlyFans"],["upornia|stockings","Upornia·丝袜"],["upornia|massage","Upornia·按摩"],["hdzog|indian","HDZog·印度"],["hdzog|latina","HDZog·拉丁"],["hdzog|ebony","HDZog·黑人"],["hdzog|blonde","HDZog·金发"],["hdzog|milf","HDZog·熟女"],["hdzog|amateur","HDZog·素人"],["hdzog|shemale","HDZog·人妖"],["hdzog|cosplay","HDZog·Cosplay"],["hdzog|webcam","HDZog·主播"],["hdzog|onlyfans","HDZog·OnlyFans"],["hdzog|stockings","HDZog·丝袜"],["hdzog|massage","HDZog·按摩"],["ph|search/indian","Pornhub·印度"],["ph|search/latina","Pornhub·拉丁"],["ph|search/milf","Pornhub·熟女"],["ph|search/amateur","Pornhub·素人"],["ph|search/shemale","Pornhub·人妖"],["ph|search/cosplay","Pornhub·Cosplay"],["ph|search/stockings","Pornhub·丝袜"],["ph|search/masturbation","Pornhub·自慰"],["porntrex|categories/russian","Porntrex·俄罗斯"],["porntrex|categories/lesbian","Porntrex·女同"],["porntrex|categories/indian","Porntrex·印度"],["porntrex|categories/blonde","Porntrex·金发"],["porntrex|categories/milf","Porntrex·熟女"],["porntrex|categories/amateur","Porntrex·素人"],["porntrex|categories/uniform","Porntrex·制服"],["porntrex|categories/petite","Porntrex·娇小"],["porntrex|categories/skinny","Porntrex·瘦"],["porntrex|categories/solo","Porntrex·单人"],["porntrex|categories/masturbation","Porntrex·自慰"],["porntrex|categories/creampie","Porntrex·中出"],["porntrex|categories/czech","Porntrex·捷克"],["teenxy|latinas","TEENXY·🌎拉丁"],["teenxy|czech-porn","TEENXY·🇨🇿捷克"],["teenxy|search/sri%20lankan","TEENXY·🇱🇰斯里兰卡搜索"],["teenxy|search/kazakh","TEENXY·🇰🇿哈萨克斯坦搜索"],["teenxy|search/ukrainian","TEENXY·🇺🇦乌克兰搜索"],["teenxy|search/belarusian","TEENXY·🇧🇾白俄罗斯搜索"],["teenxy|search/slovak","TEENXY·🇸🇰斯洛伐克搜索"],["teenxy|search/hungarian","TEENXY·🇭🇺匈牙利搜索"],["teenxy|search/romanian","TEENXY·🇷🇴罗马尼亚搜索"],["teenxy|search/turkish","TEENXY·🇹🇷土耳其搜索"],["teenxy|search/french","TEENXY·🇫🇷法国搜索"],["teenxy|search/german","TEENXY·🇩🇪德国搜索"],["teenxy|search/italian","TEENXY·🇮🇹意大利搜索"],["teenxy|search/spanish","TEENXY·🇪🇸西班牙搜索"],["teenxy|search/dutch","TEENXY·🇳🇱荷兰搜索"],["teenxy|search/swedish","TEENXY·🇸🇪瑞典搜索"],["teenxy|search/danish","TEENXY·🇩🇰丹麦搜索"],["teenxy|search/irish","TEENXY·🇮🇪爱尔兰搜索"],["teenxy|search/canadian","TEENXY·🇨🇦加拿大搜索"],["teenxy|search/mexican","TEENXY·🇲🇽墨西哥搜索"],["teenxy|search/argentina","TEENXY·🇦🇷阿根廷搜索"],["teenxy|search/colombian","TEENXY·🇨🇴哥伦比亚搜索"],["teenxy|search/venezuelan","TEENXY·🇻🇪委内瑞拉搜索"],["teenxy|search/cuban","TEENXY·🇨🇺古巴搜索"],["teenxy|search/puerto%20rican","TEENXY·🇵🇷波多黎各搜索"],["teenxy|search/australian","TEENXY·🇦🇺澳大利亚搜索"],["teenxy|search/south%20african","TEENXY·🇿🇦南非搜索"],["teenxy|search/afghan","TEENXY·🇦🇫阿富汗搜索"],["teenxy|search/arab","TEENXY·🌙阿拉伯搜索"],["teenxy|search/african","TEENXY·🌍非洲搜索"],["teenxy|search/european","TEENXY·🇪🇺欧洲搜索"],["teenxy|search/latina","TEENXY·🌎拉丁搜索"],["teenxy|search/ebony","TEENXY·黑人搜索"],["teenxy|search/pregnant","TEENXY·孕妇搜索"],["teenxy|search/onlyfans","TEENXY·OnlyFans搜索"],["teenxy|search/webcam","TEENXY·主播搜索"],["teenxy|search/maid","TEENXY·女仆搜索"],["teenxy|search/nurse","TEENXY·护士搜索"],["teenxy|search/bikini","TEENXY·比基尼搜索"],["teenxy|search/yoga","TEENXY·瑜伽搜索"],["teenxy|search/massage","TEENXY·按摩搜索"],["xv|pregnant","XVideos·孕妇搜索"],["xv|maid","XVideos·女仆搜索"],["xv|bikini","XVideos·比基尼搜索"],["xv|yoga","XVideos·瑜伽搜索"],["xv|voyeur","XVideos·偷窥搜索"],["xv|massage","XVideos·按摩搜索"],["xv|lingerie","XVideos·内衣搜索"],["xv|casting","XVideos·试镜搜索"],["xv|webcam","XVideos·主播搜索"],["xv|glasses","XVideos·眼镜搜索"],["xv|hairy","XVideos·多毛搜索"],["xv|big clit","XVideos·大阴蒂搜索"],["youporn|model/angela-white","YouPorn·模特·Angela White"],["youporn|channel/brazzers","YouPorn·频道·Brazzers"],["redtube|model/angela+white","RedTube·模特·Angela White"],["tube8|model/angela-white","Tube8·模特·Angela White"],["thumbzilla|model/angela-white","Thumbzilla·模特·Angela White"],["thumbzilla|channel/puba","Thumbzilla·频道·Puba"],["pornzog|model/angela-white","PornZog·模特·Angela White"],["rule34|model/jackerman","Rule34Video·模特·Jackerman"],["teenxy|models/sweetie-fox","TEENXY·模特·Sweetie Fox"],["porntrex|models/angela-white","Porntrex·模特·Angela White"],["porntrex|channels/faphouse","Porntrex·频道·FapHouse"],["ph|channel/brazzers","Pornhub·频道·Brazzers"],["sunporno|model/angela-white","SunPorno·模特·Angela White"],["teenxy|models/eva-elfie","TEENXY·模特·Eva Elfie"],["youporn|model/eva-elfie","YouPorn·模特·Eva Elfie"],["redtube|model/eva+elfie","RedTube·模特·Eva Elfie"],["pornzog|model/eva-elfie","PornZog·模特·Eva Elfie"],["eporner|eva elfie","Eporner·Eva Elfie搜索"],["javtiful|actress/hatano-yui","Javtiful·女优·波多野结衣"],["javtiful|actress/iioka-kanako","Javtiful·女优·饭冈加奈子"],["javtiful|actress/misono-waka","Javtiful·女优·美园和花"],["javtiful|actress/yayoi-mizuki","Javtiful·女优·弥生美月"],["javtiful|actress/minatsuki-hikaru","Javtiful·女优·皆月光"],["javtiful|actress/hanazawa-himari","Javtiful·女优·花泽日葵"],["javtiful|actress/tenma-yui","Javtiful·女优·天马唯"],["javtiful|actress/kitano-mina","Javtiful·女优·北野未奈"],["javtiful|actress/kuramoto-sumire","Javtiful·女优·仓本菫"],["javtiful|actress/shinoda-yuu","Javtiful·女优·筱田优"],["javtiful|actress/julia","Javtiful·女优·Julia"],["javtiful|actress/hamasaki-mao","Javtiful·女优·滨崎真绪"],["av123|actresses/yua-mikami","123AV·女优·三上悠亚"],["av123|actresses/yui-hatano","123AV·女优·波多野结衣"],["av123|actresses/shinoda-yu","123AV·女优·筱田优"],["av123|actresses/hibiki-ohtsuki","123AV·女优·大槻响"],["av123|actresses/hamazaki-mao","123AV·女优·滨崎真绪"],["av123|actresses/ichika-matsumoto","123AV·女优·松本一香"],["av123|actresses/aika","123AV·女优·Aika"],["av123|actresses/kaede-karen","123AV·女优·枫可怜"],["av123|actresses/mina-kitano","123AV·女优·北野未奈"],["av123|actresses/miu-shiramine","123AV·女优·白峰美羽"],["av123|actresses/nagi-hikaru","123AV·女优·凪光"],["sexvid|home","Sexvid·全部热门"],["sexvid|c/masturbation/duration","Sexvid·自慰"],["sexvid|c/solo/duration","Sexvid·单人自慰"],["sexvid|c/squirting/duration","Sexvid·喷水"],["sexvid|c/stockings/duration","Sexvid·丝袜"],["sexvid|c/lingerie/duration","Sexvid·内衣"],["sexvid|c/massage/duration","Sexvid·按摩"],["sexvid|c/amateur/duration","Sexvid·素人"],["sexvid|c/homemade/duration","Sexvid·自拍"],["sexvid|c/pov/duration","Sexvid·POV"],["sexvid|c/big-ass/duration","Sexvid·美臀"],["sexvid|c/tits/duration","Sexvid·美乳"],["sexvid|c/hardcore/duration","Sexvid·硬核"],["sexvid|c/anal/duration","Sexvid·肛交"],["sexvid|c/interracial/duration","Sexvid·跨种族"],["sexvid|c/latina/duration","Sexvid·拉丁"],["sexvid|c/russian/duration","Sexvid·俄罗斯"],["sexvid|c/indian/duration","Sexvid·印度"],["sexvid|c/old-young/duration","Sexvid·熟女"],["zbporn|latest-updates","ZBPorn·全部最新"],["zbporn|most-popular","ZBPorn·全部热门"],["zbporn|categories/big-tits","ZBPorn·大胸"],["zbporn|categories/big-asses","ZBPorn·美臀"],["zbporn|categories/tits","ZBPorn·美乳"],["zbporn|categories/solo","ZBPorn·单人自慰"],["zbporn|categories/fingering","ZBPorn·扣逼自慰"],["zbporn|categories/sex-toys","ZBPorn·玩具自慰"],["zbporn|categories/stockings","ZBPorn·丝袜"],["zbporn|categories/massage","ZBPorn·按摩"],["zbporn|categories/amateur","ZBPorn·素人"],["zbporn|categories/webcams","ZBPorn·主播"],["zbporn|categories/pornstars","ZBPorn·女优"],["zbporn|categories/creampie","ZBPorn·中出"],["zbporn|categories/shemales","ZBPorn·变性"],["zbporn|categories/milfs","ZBPorn·熟女"],["zbporn|categories/russian","ZBPorn·俄罗斯"],["porndig|home","PornDig·全部热门"],["porndig|channels/882/full-hd","PornDig·全高清1080"],["porndig|channels/1172/uhd-4k","PornDig·超高清4K"],["porndig|channels/43/big-boobs","PornDig·大胸"],["porndig|channels/1198/big-ass","PornDig·美臀"],["porndig|channels/68/squirters","PornDig·喷水"],["porndig|channels/47/creampie","PornDig·中出"],["porndig|channels/48/masturbation","PornDig·自慰"],["porndig|channels/1178/solo","PornDig·单人自慰"],["porndig|channels/40/lesbian","PornDig·女同"],["porndig|channels/39/milf","PornDig·熟女"],["porndig|channels/41/mature","PornDig·成熟女人"],["porndig|channels/816/stockings","PornDig·丝袜"],["porndig|channels/74/massage","PornDig·按摩"],["porndig|channels/1233/cosplay","PornDig·Cosplay"],["porndig|channels/1234/nurse","PornDig·护士"],["porndig|channels/1117/european","PornDig·欧洲"],["porndig|channels/33/anal","PornDig·肛交"],["porndig|videos/s=big-tits","PornDig·大胸搜索"],["porndig|videos/s=cosplay","PornDig·Cosplay搜索"],["xv|adult game show","XVideos·成人综艺搜索"],["xv|japanese game show","XVideos·日本综艺搜索"],["xv|strip game show","XVideos·脱衣综艺搜索"]],"groups":[{"id":"nikia|recommend","name":"Nikia·推荐","cats":null},{"id":"group|site:teenxy","name":"TEENXY","cats":[["teenxy|asian-porn","TEENXY·🌏亚洲"],["teenxy|russian-porno","TEENXY·🇷🇺俄罗斯"],["teenxy|search/russian%20beautiful","TEENXY·🇷🇺俄罗斯精选搜索"],["teenxy|search/ukrainian","TEENXY·🇺🇦乌克兰搜索"],["teenxy|search/ukrainian%20beautiful","TEENXY·🇺🇦乌克兰精选搜索"],["teenxy|czech-porn","TEENXY·🇨🇿捷克"],["teenxy|search/czech%20beautiful","TEENXY·🇨🇿捷克精选搜索"],["teenxy|japanese-porn","TEENXY·🇯🇵日本"],["teenxy|search/chinese%20beautiful","TEENXY·🇨🇳中国精选搜索"],["teenxy|search/korean","TEENXY·🇰🇷韩国搜索"],["teenxy|search/thai%20beautiful","TEENXY·🇹🇭泰国精选搜索"],["teenxy|american-porn","TEENXY·🇺🇸美国"],["teenxy|british-porn","TEENXY·🇬🇧英国"],["teenxy|search/vietnamese","TEENXY·🇻🇳越南搜索"],["teenxy|search/filipina","TEENXY·🇵🇭菲律宾搜索"],["teenxy|search/japanese%20beautiful","TEENXY·🇯🇵日本精选搜索"],["teenxy|search/chinese","TEENXY·🇨🇳中国搜索"],["teenxy|search/thai","TEENXY·🇹🇭泰国搜索"],["teenxy|search/british%20beautiful","TEENXY·🇬🇧英国精选搜索"],["teenxy|search/french%20beautiful","TEENXY·🇫🇷法国精选搜索"],["teenxy|search/italian%20beautiful","TEENXY·🇮🇹意大利精选搜索"],["teenxy|search/latina%20beautiful","TEENXY·🌎拉丁精选搜索"],["teenxy|search/european%20beautiful","TEENXY·🇪🇺欧洲精选搜索"],["teenxy|brazil-porno","TEENXY·🇧🇷巴西"],["teenxy|indian-porn","TEENXY·🇮🇳印度"],["teenxy|latinas","TEENXY·🌎拉丁"],["teenxy|search/sri%20lankan","TEENXY·🇱🇰斯里兰卡搜索"],["teenxy|search/kazakh","TEENXY·🇰🇿哈萨克斯坦搜索"],["teenxy|search/belarusian","TEENXY·🇧🇾白俄罗斯搜索"],["teenxy|search/slovak","TEENXY·🇸🇰斯洛伐克搜索"],["teenxy|search/hungarian","TEENXY·🇭🇺匈牙利搜索"],["teenxy|search/romanian","TEENXY·🇷🇴罗马尼亚搜索"],["teenxy|search/turkish","TEENXY·🇹🇷土耳其搜索"],["teenxy|search/french","TEENXY·🇫🇷法国搜索"],["teenxy|search/german","TEENXY·🇩🇪德国搜索"],["teenxy|search/italian","TEENXY·🇮🇹意大利搜索"],["teenxy|search/spanish","TEENXY·🇪🇸西班牙搜索"],["teenxy|search/dutch","TEENXY·🇳🇱荷兰搜索"],["teenxy|search/swedish","TEENXY·🇸🇪瑞典搜索"],["teenxy|search/danish","TEENXY·🇩🇰丹麦搜索"],["teenxy|search/irish","TEENXY·🇮🇪爱尔兰搜索"],["teenxy|search/canadian","TEENXY·🇨🇦加拿大搜索"],["teenxy|search/mexican","TEENXY·🇲🇽墨西哥搜索"],["teenxy|search/argentina","TEENXY·🇦🇷阿根廷搜索"],["teenxy|search/colombian","TEENXY·🇨🇴哥伦比亚搜索"],["teenxy|search/venezuelan","TEENXY·🇻🇪委内瑞拉搜索"],["teenxy|search/cuban","TEENXY·🇨🇺古巴搜索"],["teenxy|search/puerto%20rican","TEENXY·🇵🇷波多黎各搜索"],["teenxy|search/australian","TEENXY·🇦🇺澳大利亚搜索"],["teenxy|search/south%20african","TEENXY·🇿🇦南非搜索"],["teenxy|search/afghan","TEENXY·🇦🇫阿富汗搜索"],["teenxy|search/arab","TEENXY·🌙阿拉伯搜索"],["teenxy|search/african","TEENXY·🌍非洲搜索"],["teenxy|search/european","TEENXY·🇪🇺欧洲搜索"],["teenxy|search/latina","TEENXY·🌎拉丁搜索"],["teenxy|beautiful","TEENXY·精选"],["teenxy|new","TEENXY·全部最新"],["teenxy|best","TEENXY·热门趋势"],["teenxy|babe","TEENXY·美女"],["teenxy|close-up","TEENXY·特写"],["teenxy|bald-pussies","TEENXY·白虎"],["teenxy|couple","TEENXY·双人"],["teenxy|lesbians","TEENXY·女同"],["teenxy|amateur-porn","TEENXY·素人"],["teenxy|skinny","TEENXY·瘦"],["teenxy|smalltits","TEENXY·小胸"],["teenxy|anal","TEENXY·肛交"],["teenxy|blowjobs","TEENXY·口交"],["teenxy|ass-licking","TEENXY·舔臀"],["teenxy|big-beautiful-woman","TEENXY·丰满"],["teenxy|bdsm","TEENXY·BDSM"],["teenxy|bathroom","TEENXY·浴室"],["teenxy|beach","TEENXY·海滩"],["teenxy|best-friend","TEENXY·闺蜜"],["teenxy|big-ass","TEENXY·大屁股"],["teenxy|big-black-cock","TEENXY·黑人大鸡吧"],["teenxy|big-cock","TEENXY·大鸡吧"],["teenxy|bigtits","TEENXY·大胸"],["teenxy|big-white-cock","TEENXY·白人大鸡吧"],["teenxy|black-porn","TEENXY·黑人专区"],["teenxy|blonde-with-big-tits","TEENXY·金发大胸"],["teenxy|bondage","TEENXY·捆绑"],["teenxy|brunette-with-big-tits","TEENXY·黑发大胸"],["teenxy|brutal","TEENXY·粗暴"],["teenxy|bustygirls","TEENXY·丰满女"],["teenxy|fuck-in-car","TEENXY·车震"],["teenxy|casting","TEENXY·试镜"],["teenxy|chubby","TEENXY·微胖"],["teenxy|clothed","TEENXY·穿衣"],["teenxy|compilation","TEENXY·合集"],["teenxy|cosplay","TEENXY·Cosplay"],["teenxy|cougar","TEENXY·熟女姐姐"],["teenxy|creampie","TEENXY·中出"],["teenxy|cuckold","TEENXY·绿帽"],["teenxy|doggystyle","TEENXY·后入"],["teenxy|ebony","TEENXY·黑人"],["teenxy|fetish","TEENXY·恋物"],["teenxy|fingering","TEENXY·扣逼"],["teenxy|gangbang","TEENXY·群交"],["teenxy|interracial","TEENXY·跨种族"],["teenxy|lingerie","TEENXY·内衣"],["teenxy|massage","TEENXY·按摩"],["teenxy|milf","TEENXY·熟女"],["teenxy|orgasm","TEENXY·高潮"],["teenxy|outdoor","TEENXY·户外"],["teenxy|petite","TEENXY·娇小"],["teenxy|pov","TEENXY·POV"],["teenxy|public","TEENXY·公共场所"],["teenxy|redhead","TEENXY·红发"],["teenxy|shower","TEENXY·淋浴"],["teenxy|stockings","TEENXY·丝袜"],["teenxy|threesome","TEENXY·三人"],["teenxy|uniform","TEENXY·制服"],["teenxy|voyeur","TEENXY·偷窥"],["teenxy|wife","TEENXY·人妻"],["teenxy|pussy-licking","TEENXY·舔逼"],["teenxy|hard","TEENXY·硬核"],["teenxy|female-masturbation","TEENXY·女生自慰"],["teenxy|solo-girls","TEENXY·女生单人"],["teenxy|handjobs","TEENXY·手活"],["teenxy|models/sweetie-fox","TEENXY·模特·Sweetie Fox"],["teenxy|models/eva-elfie","TEENXY·模特·Eva Elfie"],["teenxy|search/blonde%20beautiful","TEENXY·金发美女搜索"],["teenxy|search/brunette%20beautiful","TEENXY·黑发美女搜索"],["teenxy|search/WOWGIRLS","TEENXY·WOWGIRLS高画质搜索"],["teenxy|search/Vixen","TEENXY·Vixen搜索"],["teenxy|search/X-Art","TEENXY·X-Art搜索"],["teenxy|search/Joymii","TEENXY·Joymii搜索"],["teenxy|search/21Naturals","TEENXY·21Naturals搜索"],["teenxy|search/Bellesa","TEENXY·Bellesa搜索"],["teenxy|search/Nubiles","TEENXY·Nubiles搜索"],["teenxy|search/female masturbation","TEENXY·自慰搜索"],["teenxy|search/Twistys","TEENXY·Twistys搜索"],["teenxy|search/Brazzers","TEENXY·Brazzers搜索"],["teenxy|search/Tushy","TEENXY·Tushy搜索"],["teenxy|search/Blacked","TEENXY·Blacked搜索"],["teenxy|search/Mofos","TEENXY·Mofos搜索"],["teenxy|search/blonde","TEENXY·金发搜索"],["teenxy|search/brunette","TEENXY·黑发搜索"],["teenxy|search/UltraFilms","TEENXY·UltraFilms搜索"],["teenxy|search/ebony","TEENXY·黑人搜索"],["teenxy|search/pregnant","TEENXY·孕妇搜索"],["teenxy|search/onlyfans","TEENXY·OnlyFans搜索"],["teenxy|search/webcam","TEENXY·主播搜索"],["teenxy|search/maid","TEENXY·女仆搜索"],["teenxy|search/nurse","TEENXY·护士搜索"],["teenxy|search/bikini","TEENXY·比基尼搜索"],["teenxy|search/yoga","TEENXY·瑜伽搜索"],["teenxy|search/massage","TEENXY·按摩搜索"]]},{"id":"group|asian","name":"亚洲·分类","cats":[["xv|asian long legs","XVideos·亚洲大长腿"],["xv|asian pink pussy close up","XVideos·亚洲特写搜索"],["xv|asian camgirl goddess","XVideos·亚洲主播女神搜索"],["teenxy|asian-porn","TEENXY·🌏亚洲"],["teenxy|japanese-porn","TEENXY·🇯🇵日本"],["teenxy|search/chinese","TEENXY·🇨🇳中国搜索"],["teenxy|search/thai","TEENXY·🇹🇭泰国搜索"],["teenxy|search/korean","TEENXY·🇰🇷韩国搜索"],["elitebabes|asian","EliteBabes·亚洲搜索"],["elitebabes|korean","EliteBabes·韩国搜索"],["elitebabes|chinese","EliteBabes·中国搜索"],["beeg|asian","Beeg·亚洲"],["beeg|japanese","Beeg·日本"],["beeg|korean","Beeg·韩国"],["beeg|chinese","Beeg·中国"],["beeg|thai","Beeg·泰国"],["porntrex|categories/asian","Porntrex·亚洲"],["porntrex|categories/japanese","Porntrex·日本"],["xv|chinese webcam","XVideos·中国网红搜索"],["xv|tanhua chinese","XVideos·探花搜索"],["xv|chinese couple","XVideos·糖心搜索"],["xv|Jelly Media","XVideos·天美免费搜索"],["xv|chinese pink","XVideos·蜜桃搜索"],["xv|91CM","XVideos·91制片厂搜索"],["xv|korean girl","XVideos·韩国"],["xv|japanese","XVideos·日本"],["xv|thai","XVideos·泰国"],["xv|vietnamese","XVideos·越南"],["xv|filipina","XVideos·菲律宾"],["xv|indonesian","XVideos·印尼"],["xv|malaysian","XVideos·马来西亚"],["xv|taiwanese girl","XVideos·台湾"],["xv|hong kong girl","XVideos·香港"],["xv|asian model","XVideos·亚洲"],["ph|asian","Pornhub·亚洲"],["ph|search/japanese","Pornhub·日本"],["ph|search/korean","Pornhub·韩国"],["ph|search/chinese","Pornhub·中国"],["ph|search/thai","Pornhub·泰国"],["xnxx|asian","XNXX·亚洲"],["xnxx|japanese","XNXX·日本"],["xnxx|korean","XNXX·韩国"],["xnxx|chinese","XNXX·中国"],["xnxx|thai","XNXX·泰国"],["youporn|asian","YouPorn·亚洲"],["redtube|asian","RedTube·亚洲"],["tube8|asian","Tube8·亚洲"],["eporner|asian","Eporner·亚洲"],["pornone|asian","PornOne·亚洲"],["xhamster|asian","xHamster·亚洲"],["txxx|asian","TXXX·亚洲"],["sunporno|asian","SunPorno·亚洲"],["pornzog|asian","PornZog·亚洲"],["rule34|asian","Rule34Video·亚洲"],["hclips|asian","HClips·亚洲"],["upornia|asian","Upornia·亚洲"],["hdzog|asian","HDZog·亚洲"],["youporn|japanese","YouPorn·日本"],["youporn|korean","YouPorn·韩国"],["redtube|japanese","RedTube·日本"],["redtube|korean","RedTube·韩国"],["tube8|japanese","Tube8·日本"],["tube8|korean","Tube8·韩国"],["eporner|japanese","Eporner·日本"],["eporner|korean","Eporner·韩国"],["pornone|japanese","PornOne·日本"],["pornone|korean","PornOne·韩国"],["xhamster|japanese","xHamster·日本"],["xhamster|korean","xHamster·韩国"],["txxx|japanese","TXXX·日本"],["txxx|korean","TXXX·韩国"],["pornzog|japanese","PornZog·日本"],["pornzog|korean","PornZog·韩国"],["rule34|japanese","Rule34Video·日本"],["rule34|korean","Rule34Video·韩国"],["hclips|japanese","HClips·日本"],["hclips|korean","HClips·韩国"],["upornia|japanese","Upornia·日本"],["upornia|korean","Upornia·韩国"],["hdzog|japanese","HDZog·日本"],["hdzog|korean","HDZog·韩国"],["thumbzilla|asian","Thumbzilla·亚洲"],["thumbzilla|japanese","Thumbzilla·日本"],["thumbzilla|korean","Thumbzilla·韩国"],["sunporno|japanese","SunPorno·日本"],["sunporno|korean","SunPorno·韩国"],["empflix|asian","EmpFlix·亚洲"],["empflix|japanese","EmpFlix·日本"],["empflix|korean","EmpFlix·韩国"],["cb|asia","Chaturbate·直播·亚洲"],["cb|asia_female","Chaturbate·直播·亚洲女"],["cb|chinese","Chaturbate·直播·中国"],["sc|chinese","Stripchat·直播·中国"],["sc|asia","Stripchat·直播·亚洲"],["youporn|thai","YouPorn·泰国"],["redtube|chinese","RedTube·中国"],["redtube|thai","RedTube·泰国"],["tube8|chinese","Tube8·中国"],["tube8|thai","Tube8·泰国"],["thumbzilla|chinese","Thumbzilla·中国"],["thumbzilla|thai","Thumbzilla·泰国"],["eporner|tag:chinese","Eporner·中国"],["eporner|tag:thai","Eporner·泰国"],["eporner|tag:pinay","Eporner·菲律宾"],["pornone|chinese","PornOne·中国"],["pornone|thai","PornOne·泰国"],["xhamster|chinese","xHamster·中国"],["sunporno|chinese","SunPorno·中国"],["sunporno|thai","SunPorno·泰国"],["empflix|chinese","EmpFlix·中国"],["empflix|thai","EmpFlix·泰国"],["pornzog|chinese","PornZog·中国"],["pornzog|thai","PornZog·泰国"],["txxx|chinese","TXXX·中国"],["txxx|thai","TXXX·泰国"],["hclips|chinese","HClips·中国"],["hclips|thai","HClips·泰国"],["upornia|chinese","Upornia·中国"],["upornia|thai","Upornia·泰国"],["hdzog|chinese","HDZog·中国"],["hdzog|thai","HDZog·泰国"],["aijiao|91zhipianchang","爱交·91制片厂免费"],["aijiao|tianmeichuanmei","爱交·天美传媒免费"],["aijiao|tag:探花","爱交·探花免费"],["aijiao|xingkongchuanmei","爱交·星空传媒免费"],["aijiao|guodongchuanmei","爱交·果冻传媒免费"],["aijiao|hongkongdoll","爱交·玩偶姐姐免费"],["aijiao|jingdong","爱交·精东传媒免费"],["aijiao|tangxin","爱交·糖心Vlog免费"],["aijiao|bingganjiejie","爱交·饼干姐姐免费"],["aijiao|madouchuanmei","爱交·麻豆传媒免费"],["teenxy|search/chinese%20beautiful","TEENXY·🇨🇳中国精选搜索"],["teenxy|search/japanese%20beautiful","TEENXY·🇯🇵日本精选搜索"],["teenxy|search/filipina","TEENXY·🇵🇭菲律宾搜索"],["teenxy|search/thai%20beautiful","TEENXY·🇹🇭泰国精选搜索"],["teenxy|search/vietnamese","TEENXY·🇻🇳越南搜索"],["xv|chinese massage","XVideos·按摩店搜索"],["xv|麻豆","XVideos·麻豆免费搜索"],["xnxx|Jelly Media","XNXX·天美免费搜索"],["xnxx|madou","XNXX·麻豆免费搜索"],["txxx|麻豆","TXXX·麻豆免费搜索"],["upornia|麻豆","Upornia·麻豆免费搜索"],["hdzog|麻豆","HDZog·麻豆免费搜索"],["eporner|玩偶姐姐","Eporner·玩偶姐姐免费搜索"],["eporner|糖心","Eporner·糖心Vlog免费搜索"],["eporner|madou","Eporner·麻豆免费搜索"],["javtiful|category/chinese-av","Javtiful·中国"],["javtiful|category/cosplay","Javtiful·日本Cosplay"],["javtiful|category/office-lady","Javtiful·日本OL"],["javtiful|category/married-woman","Javtiful·日本人妻"],["javtiful|videos","Javtiful·日本全部最新"],["javtiful|category/affair","Javtiful·日本出轨"],["javtiful|category/drama","Javtiful·日本剧情"],["javtiful|category/big-tits","Javtiful·日本大胸"],["javtiful|category/female-boss","Javtiful·日本女上司"],["javtiful|category/mature-woman","Javtiful·日本成熟女人"],["javtiful|category/nurse","Javtiful·日本护士"],["javtiful|videos?sort=most_viewed","Javtiful·日本热门"],["javtiful|category/milf","Javtiful·日本熟女"],["javtiful|videos?sort=most_liked","Javtiful·日本精选"],["javtiful|category/amateur","Javtiful·日本素人"],["javtiful|category/beautiful-girl","Javtiful·日本美女粉嫩"],["av123|makers/s-cute","123AV·日本S-Cute粉嫩"],["av123|genres/creampie","123AV·日本中出"],["av123|all","123AV·日本全部最新"],["av123|genres/drama","123AV·日本剧情"],["av123|all?sort=week","123AV·日本周榜"],["av123|genres/squirting","123AV·日本喷水"],["av123|genres/big-tits","123AV·日本大胸"],["av123|genres/older-sister","123AV·日本姐姐"],["av123|hot","123AV·日本热门"],["av123|genres/shaved-pussy","123AV·日本白虎粉嫩"],["av123|genres/amateur","123AV·日本素人"],["av123|genres/beautiful-breasts","123AV·日本美乳"],["av123|genres/beautiful-girl","123AV·日本美女粉嫩"],["av123|genres/big-ass","123AV·日本美臀"],["av123|genres/solowork","123AV·日本自慰单人"],["av123|genres/slender","123AV·日本身材苗条"],["av123|genres/high-vision","123AV·日本高画质"],["sexvid|c/chinese/duration","Sexvid·中国"],["sexvid|c/asian/date","Sexvid·亚洲最新"],["sexvid|c/asian/duration","Sexvid·亚洲粉嫩"],["sexvid|c/japanese/date","Sexvid·日本最新"],["sexvid|c/japanese/duration","Sexvid·日本粉嫩"],["sexvid|c/thai/duration","Sexvid·泰国"],["zbporn|search/chinese","ZBPorn·中国搜索"],["zbporn|categories/asian","ZBPorn·亚洲粉嫩"],["zbporn|categories/japanese","ZBPorn·日本粉嫩"],["zbporn|search/thai","ZBPorn·泰国搜索"],["zbporn|search/filipina","ZBPorn·菲律宾搜索"],["zbporn|search/korean","ZBPorn·韩国搜索"],["korean|tag/threesome","韩国粉嫩·三人"],["korean|tag/creampie","韩国粉嫩·中出"],["korean|tag/asian-erotic","韩国粉嫩·亚洲情色"],["korean|tag/wife","韩国粉嫩·人妻"],["korean|home","韩国粉嫩·全部最新"],["korean|tag/uniform","韩国粉嫩·制服"],["korean|tag/drama","韩国粉嫩·剧情"],["korean|tag/office","韩国粉嫩·办公室OL"],["korean|tag/solo","韩国粉嫩·单人"],["korean|tag/big-tits","韩国粉嫩·大胸"],["korean|tag/lesbian","韩国粉嫩·女同"],["korean|tag/actress","韩国粉嫩·女演员"],["korean|tag/mother","韩国粉嫩·妈妈"],["korean|tag/sister","韩国粉嫩·姐姐"],["korean|tag/young","韩国粉嫩·年轻美女"],["korean|tag/nurse","韩国粉嫩·护士"],["korean|tag/massage","韩国粉嫩·按摩"],["korean|tag/celebrity-porn-movies","韩国粉嫩·明星女神"],["korean|tag/romance","韩国粉嫩·浪漫剧情"],["korean|tag/milf","韩国粉嫩·熟女"],["korean|tag/amateur","韩国粉嫩·素人"],["korean|tag/nude-boobs","韩国粉嫩·美乳"],["korean|tag/beautiful-girl","韩国粉嫩·美女粉嫩"],["korean|tag/korean-sex","韩国粉嫩·韩国性爱"],["korean|tag/korean-erotic","韩国粉嫩·韩国情色粉嫩"],["korean|tag/korean-adult-movies","韩国粉嫩·韩国成人电影"],["korean|category/korean","韩国粉嫩·韩国电影"],["korean|tag/hd","韩国粉嫩·高画质"],["porndig|channels/38/asian","PornDig·亚洲粉嫩"],["porndig|studios/42/javhd.html","PornDig·日本JAV"],["porndig|videos/s=thai","PornDig·泰国搜索"]]},{"id":"group|beauty","name":"颜值高·粉嫩身材好","cats":[["teenxy|search/Joymii","TEENXY·Joymii搜索"],["teenxy|search/Vixen","TEENXY·Vixen搜索"],["teenxy|search/WOWGIRLS","TEENXY·WOWGIRLS高画质搜索"],["teenxy|search/X-Art","TEENXY·X-Art搜索"],["teenxy|close-up","TEENXY·特写"],["teenxy|bald-pussies","TEENXY·白虎"],["teenxy|beautiful","TEENXY·精选"],["teenxy|babe","TEENXY·美女"],["teenxy|search/blonde%20beautiful","TEENXY·金发美女搜索"],["teenxy|search/brunette%20beautiful","TEENXY·黑发美女搜索"],["teenxy|search/czech%20beautiful","TEENXY·🇨🇿捷克精选搜索"],["teenxy|search/european%20beautiful","TEENXY·🇪🇺欧洲精选搜索"],["teenxy|search/french%20beautiful","TEENXY·🇫🇷法国精选搜索"],["teenxy|search/british%20beautiful","TEENXY·🇬🇧英国精选搜索"],["teenxy|search/italian%20beautiful","TEENXY·🇮🇹意大利精选搜索"],["teenxy|search/russian%20beautiful","TEENXY·🇷🇺俄罗斯精选搜索"],["teenxy|search/ukrainian%20beautiful","TEENXY·🇺🇦乌克兰精选搜索"],["teenxy|search/latina%20beautiful","TEENXY·🌎拉丁精选搜索"],["elitebabes|metart","EliteBabes·MetArt视频搜索"],["beeg|pink","Beeg·粉逼"],["xv|femjoy","XVideos·Femjoy搜索"],["xv|metart x","XVideos·MetArtX搜索"],["xv|playboy","XVideos·Playboy搜索"],["xv|vixen","XVideos·Vixen搜索"],["xv|pink pussy close up","XVideos·特写搜索"],["xv|shaved pink pussy","XVideos·白虎搜索"],["xv|pink pussy masturbation","XVideos·粉逼扣逼搜索"],["xv|pink pussy hd","XVideos·粉逼高清搜索"],["xv|puffy pussy","XVideos·馒头搜索"],["xv|puffy pink pussy closeup","XVideos·馒头特写搜索"],["pornzog|close-up","PornZog·特写"],["pornzog|pink-pussy","PornZog·粉逼"],["empflix|new","EmpFlix·精选"],["sexvid|c/shaved/duration","Sexvid·白虎粉嫩"],["sexvid|c/babes/duration","Sexvid·美女粉嫩"],["sexvid|c/petite/duration","Sexvid·身材苗条"],["zbporn|categories/close-ups","ZBPorn·特写粉嫩"],["zbporn|categories/babes","ZBPorn·美女粉嫩"],["zbporn|categories/blondes","ZBPorn·金发美女"],["zbporn|categories/hd-videos","ZBPorn·高画质"],["zbporn|categories/brunettes","ZBPorn·黑发美女"],["porndig|channels/67/small-tits","PornDig·小胸粉嫩"],["porndig|channels/34/young","PornDig·年轻美女"],["porndig|channels/1243/erotic","PornDig·情色粉嫩"],["porndig|videos/s=petite","PornDig·身材苗条搜索"],["porndig|channels/36/blonde","PornDig·金发美女"]]},{"id":"group|site:aijiao","name":"爱交","cats":[["aijiao|madouchuanmei","爱交·麻豆传媒免费"],["aijiao|tianmeichuanmei","爱交·天美传媒免费"],["aijiao|tangxin","爱交·糖心Vlog免费"],["aijiao|bingganjiejie","爱交·饼干姐姐免费"],["aijiao|hongkongdoll","爱交·玩偶姐姐免费"],["aijiao|guodongchuanmei","爱交·果冻传媒免费"],["aijiao|xingkongchuanmei","爱交·星空传媒免费"],["aijiao|jingdong","爱交·精东传媒免费"],["aijiao|91zhipianchang","爱交·91制片厂免费"],["aijiao|tag:探花","爱交·探花免费"],["aijiao|tag:按摩","爱交·按摩免费"],["aijiao|tag:自拍","爱交·自拍免费"]]},{"id":"group|site:elitebabes","name":"EliteBabes","cats":[["elitebabes|new","EliteBabes·全部最新"],["elitebabes|chinese","EliteBabes·中国搜索"],["elitebabes|asian","EliteBabes·亚洲搜索"],["elitebabes|korean","EliteBabes·韩国搜索"],["elitebabes|cosplay","EliteBabes·Cosplay搜索"],["elitebabes|metart","EliteBabes·MetArt视频搜索"],["elitebabes|stockings","EliteBabes·丝袜搜索"],["elitebabes|lingerie","EliteBabes·内衣搜索"],["elitebabes|solo","EliteBabes·单人搜索"],["elitebabes|indian","EliteBabes·印度搜索"],["elitebabes|lesbian","EliteBabes·女同搜索"],["elitebabes|petite","EliteBabes·娇小搜索"],["elitebabes|latina","EliteBabes·拉丁搜索"],["elitebabes|milf","EliteBabes·熟女搜索"],["elitebabes|blonde","EliteBabes·金发搜索"],["elitebabes|brunette","EliteBabes·黑发搜索"]]},{"id":"group|site:beeg","name":"Beeg","cats":[["beeg|index","Beeg·首页全部"],["beeg|chinese","Beeg·中国"],["beeg|asian","Beeg·亚洲"],["beeg|japanese","Beeg·日本"],["beeg|thai","Beeg·泰国"],["beeg|korean","Beeg·韩国"],["beeg|russian","Beeg·俄罗斯"],["beeg|lesbian","Beeg·女同"],["beeg|milf","Beeg·熟女"],["beeg|pink","Beeg·粉逼"]]},{"id":"group|site:porntrex","name":"Porntrex","cats":[["porntrex|latest-updates","Porntrex·最新"],["porntrex|categories/asian","Porntrex·亚洲"],["porntrex|categories/japanese","Porntrex·日本"],["porntrex|categories/creampie","Porntrex·中出"],["porntrex|categories/shemale","Porntrex·人妖"],["porntrex|categories/russian","Porntrex·俄罗斯"],["porntrex|categories/uniform","Porntrex·制服"],["porntrex|categories/solo","Porntrex·单人"],["porntrex|categories/indian","Porntrex·印度"],["porntrex|categories/lesbian","Porntrex·女同"],["porntrex|categories/petite","Porntrex·娇小"],["porntrex|categories/czech","Porntrex·捷克"],["porntrex|categories/milf","Porntrex·熟女"],["porntrex|categories/skinny","Porntrex·瘦"],["porntrex|categories/amateur","Porntrex·素人"],["porntrex|categories/masturbation","Porntrex·自慰"],["porntrex|categories/blonde","Porntrex·金发"],["porntrex|models/angela-white","Porntrex·模特·Angela White"],["porntrex|channels/faphouse","Porntrex·频道·FapHouse"],["porntrex|search/Nikia","Porntrex·Nikia搜索"]]},{"id":"group|site:xv","name":"XVideos","cats":[["xv|home","XVideos·首页全部"],["xv|91CM","XVideos·91制片厂搜索"],["xv|chinese webcam","XVideos·中国网红搜索"],["xv|asian model","XVideos·亚洲"],["xv|asian camgirl goddess","XVideos·亚洲主播女神搜索"],["xv|asian long legs","XVideos·亚洲大长腿"],["xv|asian pink pussy close up","XVideos·亚洲特写搜索"],["xv|indonesian","XVideos·印尼"],["xv|taiwanese girl","XVideos·台湾"],["xv|Jelly Media","XVideos·天美免费搜索"],["xv|chinese massage","XVideos·按摩店搜索"],["xv|tanhua chinese","XVideos·探花搜索"],["xv|japanese","XVideos·日本"],["xv|japanese game show","XVideos·日本综艺搜索"],["xv|thai","XVideos·泰国"],["xv|chinese couple","XVideos·糖心搜索"],["xv|filipina","XVideos·菲律宾"],["xv|chinese pink","XVideos·蜜桃搜索"],["xv|vietnamese","XVideos·越南"],["xv|korean girl","XVideos·韩国"],["xv|hong kong girl","XVideos·香港"],["xv|malaysian","XVideos·马来西亚"],["xv|麻豆","XVideos·麻豆免费搜索"],["xv|denmark","XVideos·丹麦"],["xv|ukrainian","XVideos·乌克兰"],["xv|russian","XVideos·俄罗斯"],["xv|bulgarian","XVideos·保加利亚"],["xv|canadian","XVideos·加拿大"],["xv|hungarian","XVideos·匈牙利"],["xv|indian girl","XVideos·印度"],["xv|colombian","XVideos·哥伦比亚"],["xv|turkish","XVideos·土耳其"],["xv|mexican","XVideos·墨西哥"],["xv|brazilian","XVideos·巴西"],["xv|greek","XVideos·希腊"],["xv|german","XVideos·德国"],["xv|italian","XVideos·意大利"],["xv|latina","XVideos·拉丁"],["xv|norwegian girl","XVideos·挪威"],["xv|czech","XVideos·捷克"],["xv|chilean","XVideos·智利"],["xv|european pink pussy","XVideos·欧洲"],["xv|european model","XVideos·欧美"],["xv|french","XVideos·法国"],["xv|polish","XVideos·波兰"],["xv|australian","XVideos·澳大利亚"],["xv|swedish","XVideos·瑞典"],["xv|peruvian","XVideos·秘鲁"],["xv|romanian","XVideos·罗马尼亚"],["xv|american","XVideos·美国"],["xv|finnish","XVideos·芬兰"],["xv|british","XVideos·英国"],["xv|dutch","XVideos·荷兰"],["xv|portuguese","XVideos·葡萄牙"],["xv|spanish","XVideos·西班牙"],["xv|arab","XVideos·阿拉伯"],["xv|argentinian","XVideos·阿根廷"],["xv|bang bros","XVideos·BangBros搜索"],["xv|blacked raw","XVideos·BlackedRaw搜索"],["xv|brazzers","XVideos·Brazzers搜索"],["xv|chaturbate","XVideos·Chaturbate回放搜索"],["xv|digital desire","XVideos·DigitalDesire搜索"],["xv|digital playground","XVideos·DigitalPlayground搜索"],["xv|elegant angel","XVideos·ElegantAngel搜索"],["xv|erika lust","XVideos·ErikaLust搜索"],["xv|evil angel","XVideos·EvilAngel搜索"],["xv|ftv girls","XVideos·FTVGirls搜索"],["xv|fake taxi","XVideos·FakeTaxi搜索"],["xv|femjoy","XVideos·Femjoy搜索"],["xv|girlfriends films","XVideos·Girlfriends搜索"],["xv|hq porner","XVideos·HQPorner搜索"],["xv|jk uniform cosplay","XVideos·JK制服搜索"],["xv|jules jordan","XVideos·JulesJordan搜索"],["xv|the life erotic","XVideos·LifeErotic搜索"],["xv|mpl studios","XVideos·MPL搜索"],["xv|manyvids","XVideos·ManyVids搜索"],["xv|metart x","XVideos·MetArtX搜索"],["xv|mile high","XVideos·MileHigh搜索"],["xv|naughty america","XVideos·NaughtyAmerica搜索"],["xv|new sensations","XVideos·NewSensations搜索"],["xv|playboy","XVideos·Playboy搜索"],["xv|reality kings","XVideos·RealityKings搜索"],["xv|rylsky art","XVideos·Rylsky搜索"],["xv|slayed lesbian","XVideos·Slayed搜索"],["xv|spankbang pink","XVideos·SpankBang搜索"],["xv|stripchat asian goddess","XVideos·Stripchat搜索"],["xv|tushy raw","XVideos·TushyRaw搜索"],["xv|viv thomas","XVideos·VivThomas搜索"],["xv|vixen","XVideos·Vixen搜索"],["xv|wicked pictures","XVideos·Wicked搜索"],["xv|xl girls","XVideos·XLGirls搜索"],["xv|chinese subtitles","XVideos·中文字幕搜索"],["xv|webcam","XVideos·主播搜索"],["xv|mutual masturbation","XVideos·互相自慰搜索"],["xv|shemale","XVideos·人妖搜索"],["xv|voyeur","XVideos·偷窥搜索"],["xv|lingerie","XVideos·内衣搜索"],["xv|futanari","XVideos·双性人搜索"],["xv|trans girl","XVideos·变性搜索"],["xv|trans man","XVideos·变性男生搜索"],["xv|hairy","XVideos·多毛搜索"],["xv|big clit","XVideos·大阴蒂搜索"],["xv|maid","XVideos·女仆搜索"],["xv|lesbian two girls","XVideos·女女搜索"],["xv|pregnant","XVideos·孕妇搜索"],["xv|adult game show","XVideos·成人综艺搜索"],["xv|massage","XVideos·按摩搜索"],["xv|bikini","XVideos·比基尼搜索"],["xv|pink pussy close up","XVideos·特写搜索"],["xv|yoga","XVideos·瑜伽搜索"],["xv|gay","XVideos·男同搜索"],["xv|trans man pussy","XVideos·男生带逼搜索"],["xv|shaved pink pussy","XVideos·白虎搜索"],["xv|glasses","XVideos·眼镜搜索"],["xv|standing carry","XVideos·站着抱起搜索"],["xv|standing","XVideos·站着高难度搜索"],["xv|pink pussy masturbation","XVideos·粉逼扣逼搜索"],["xv|pink pussy hd","XVideos·粉逼高清搜索"],["xv|strip game show","XVideos·脱衣综艺搜索"],["xv|masturbation","XVideos·自慰搜索"],["xv|asian selfie masturbation","XVideos·自拍搜索"],["xv|naked news","XVideos·裸体新闻搜索"],["xv|casting","XVideos·试镜搜索"],["xv|puffy pussy","XVideos·馒头搜索"],["xv|puffy pink pussy closeup","XVideos·馒头特写搜索"],["xv|black stockings","XVideos·黑丝搜索"]]},{"id":"group|site:ph","name":"Pornhub","cats":[["ph|new","Pornhub·最新"],["ph|mv","Pornhub·热门趋势"],["ph|search/chinese","Pornhub·中国"],["ph|asian","Pornhub·亚洲"],["ph|search/japanese","Pornhub·日本"],["ph|search/thai","Pornhub·泰国"],["ph|search/korean","Pornhub·韩国"],["ph|search/cosplay","Pornhub·Cosplay"],["ph|search/fansly","Pornhub·Fansly"],["ph|search/onlyfans","Pornhub·OnlyFans"],["ph|search/stockings","Pornhub·丝袜"],["ph|search/shemale","Pornhub·人妖"],["ph|search/russian","Pornhub·俄罗斯"],["ph|search/indian","Pornhub·印度"],["ph|search/lesbian","Pornhub·女同"],["ph|search/latina","Pornhub·拉丁"],["ph|search/milf","Pornhub·熟女"],["ph|search/amateur","Pornhub·素人"],["ph|search/masturbation","Pornhub·自慰"],["ph|channel/brazzers","Pornhub·频道·Brazzers"]]},{"id":"group|site:xnxx","name":"XNXX","cats":[["xnxx|all","XNXX·全部搜索"],["xnxx|home","XNXX·热门趋势"],["xnxx|chinese","XNXX·中国"],["xnxx|asian","XNXX·亚洲"],["xnxx|Jelly Media","XNXX·天美免费搜索"],["xnxx|japanese","XNXX·日本"],["xnxx|thai","XNXX·泰国"],["xnxx|korean","XNXX·韩国"],["xnxx|madou","XNXX·麻豆免费搜索"],["xnxx|cosplay","XNXX·Cosplay"],["xnxx|stockings","XNXX·丝袜"],["xnxx|shemale","XNXX·人妖"],["xnxx|russian","XNXX·俄罗斯"],["xnxx|indian","XNXX·印度"],["xnxx|lesbian","XNXX·女同"],["xnxx|latina","XNXX·拉丁"],["xnxx|milf","XNXX·熟女"],["xnxx|masturbation","XNXX·自慰"]]},{"id":"group|site:youporn","name":"YouPorn","cats":[["youporn|new","YouPorn·首页全部"],["youporn|asian","YouPorn·亚洲"],["youporn|japanese","YouPorn·日本"],["youporn|thai","YouPorn·泰国"],["youporn|korean","YouPorn·韩国"],["youporn|cosplay","YouPorn·Cosplay"],["youporn|webcam","YouPorn·主播"],["youporn|russian","YouPorn·俄罗斯"],["youporn|indian","YouPorn·印度"],["youporn|transgender","YouPorn·变性"],["youporn|lesbian","YouPorn·女同"],["youporn|latina","YouPorn·拉丁"],["youporn|milf","YouPorn·熟女"],["youporn|amateur","YouPorn·素人"],["youporn|masturbation","YouPorn·自慰"],["youporn|ebony","YouPorn·黑人"],["youporn|model/angela-white","YouPorn·模特·Angela White"],["youporn|model/eva-elfie","YouPorn·模特·Eva Elfie"],["youporn|channel/brazzers","YouPorn·频道·Brazzers"]]},{"id":"group|site:xhamster","name":"xHamster","cats":[["xhamster|new","xHamster·全部最新"],["xhamster|chinese","xHamster·中国"],["xhamster|asian","xHamster·亚洲"],["xhamster|japanese","xHamster·日本"],["xhamster|korean","xHamster·韩国"],["xhamster|cosplay","xHamster·Cosplay"],["xhamster|stockings","xHamster·丝袜"],["xhamster|russian","xHamster·俄罗斯"],["xhamster|indian","xHamster·印度"],["xhamster|futanari","xHamster·双性人"],["xhamster|lesbian","xHamster·女同"],["xhamster|pregnant","xHamster·孕妇"],["xhamster|latina","xHamster·拉丁"],["xhamster|uncensored","xHamster·无码"],["xhamster|milf","xHamster·熟女"],["xhamster|amateur","xHamster·素人"],["xhamster|blonde","xHamster·金发"],["xhamster|black","xHamster·黑人"]]},{"id":"group|site:txxx","name":"TXXX","cats":[["txxx|new","TXXX·全部最新"],["txxx|chinese","TXXX·中国"],["txxx|asian","TXXX·亚洲"],["txxx|japanese","TXXX·日本"],["txxx|thai","TXXX·泰国"],["txxx|korean","TXXX·韩国"],["txxx|麻豆","TXXX·麻豆免费搜索"],["txxx|cosplay","TXXX·Cosplay"],["txxx|onlyfans","TXXX·OnlyFans"],["txxx|stockings","TXXX·丝袜"],["txxx|webcam","TXXX·主播"],["txxx|shemale","TXXX·人妖"],["txxx|russian","TXXX·俄罗斯"],["txxx|indian","TXXX·印度"],["txxx|lesbian","TXXX·女同"],["txxx|latina","TXXX·拉丁"],["txxx|massage","TXXX·按摩"],["txxx|milf","TXXX·熟女"],["txxx|amateur","TXXX·素人"],["txxx|blonde","TXXX·金发"],["txxx|ebony","TXXX·黑人"]]},{"id":"group|site:hclips","name":"HClips","cats":[["hclips|new","HClips·全部最新"],["hclips|chinese","HClips·中国"],["hclips|asian","HClips·亚洲"],["hclips|japanese","HClips·日本"],["hclips|thai","HClips·泰国"],["hclips|korean","HClips·韩国"],["hclips|cosplay","HClips·Cosplay"],["hclips|onlyfans","HClips·OnlyFans"],["hclips|stockings","HClips·丝袜"],["hclips|webcam","HClips·主播"],["hclips|shemale","HClips·人妖"],["hclips|russian","HClips·俄罗斯"],["hclips|indian","HClips·印度"],["hclips|lesbian","HClips·女同"],["hclips|latina","HClips·拉丁"],["hclips|massage","HClips·按摩"],["hclips|milf","HClips·熟女"],["hclips|amateur","HClips·素人"],["hclips|blonde","HClips·金发"],["hclips|ebony","HClips·黑人"]]},{"id":"group|site:upornia","name":"Upornia","cats":[["upornia|new","Upornia·全部最新"],["upornia|chinese","Upornia·中国"],["upornia|asian","Upornia·亚洲"],["upornia|japanese","Upornia·日本"],["upornia|thai","Upornia·泰国"],["upornia|korean","Upornia·韩国"],["upornia|麻豆","Upornia·麻豆免费搜索"],["upornia|cosplay","Upornia·Cosplay"],["upornia|onlyfans","Upornia·OnlyFans"],["upornia|stockings","Upornia·丝袜"],["upornia|webcam","Upornia·主播"],["upornia|shemale","Upornia·人妖"],["upornia|russian","Upornia·俄罗斯"],["upornia|indian","Upornia·印度"],["upornia|lesbian","Upornia·女同"],["upornia|latina","Upornia·拉丁"],["upornia|massage","Upornia·按摩"],["upornia|milf","Upornia·熟女"],["upornia|amateur","Upornia·素人"],["upornia|blonde","Upornia·金发"],["upornia|ebony","Upornia·黑人"]]},{"id":"group|site:hdzog","name":"HDZog","cats":[["hdzog|new","HDZog·全部最新"],["hdzog|chinese","HDZog·中国"],["hdzog|asian","HDZog·亚洲"],["hdzog|japanese","HDZog·日本"],["hdzog|thai","HDZog·泰国"],["hdzog|korean","HDZog·韩国"],["hdzog|麻豆","HDZog·麻豆免费搜索"],["hdzog|cosplay","HDZog·Cosplay"],["hdzog|onlyfans","HDZog·OnlyFans"],["hdzog|stockings","HDZog·丝袜"],["hdzog|webcam","HDZog·主播"],["hdzog|shemale","HDZog·人妖"],["hdzog|russian","HDZog·俄罗斯"],["hdzog|indian","HDZog·印度"],["hdzog|lesbian","HDZog·女同"],["hdzog|latina","HDZog·拉丁"],["hdzog|massage","HDZog·按摩"],["hdzog|milf","HDZog·熟女"],["hdzog|amateur","HDZog·素人"],["hdzog|blonde","HDZog·金发"],["hdzog|ebony","HDZog·黑人"]]},{"id":"group|site:pornzog","name":"PornZog","cats":[["pornzog|new","PornZog·最新"],["pornzog|chinese","PornZog·中国"],["pornzog|asian","PornZog·亚洲"],["pornzog|japanese","PornZog·日本"],["pornzog|thai","PornZog·泰国"],["pornzog|korean","PornZog·韩国"],["pornzog|cosplay","PornZog·Cosplay"],["pornzog|ukrainian","PornZog·乌克兰"],["pornzog|russian","PornZog·俄罗斯"],["pornzog|indian","PornZog·印度"],["pornzog|futanari","PornZog·双性人"],["pornzog|lesbian","PornZog·女同"],["pornzog|pregnant","PornZog·孕妇"],["pornzog|latina","PornZog·拉丁"],["pornzog|milf","PornZog·熟女"],["pornzog|close-up","PornZog·特写"],["pornzog|pink-pussy","PornZog·粉逼"],["pornzog|amateur","PornZog·素人"],["pornzog|blonde","PornZog·金发"],["pornzog|ebony","PornZog·黑人"],["pornzog|model/angela-white","PornZog·模特·Angela White"],["pornzog|model/eva-elfie","PornZog·模特·Eva Elfie"]]},{"id":"group|site:redtube","name":"RedTube","cats":[["redtube|new","RedTube·全部最新"],["redtube|chinese","RedTube·中国"],["redtube|asian","RedTube·亚洲"],["redtube|japanese","RedTube·日本"],["redtube|thai","RedTube·泰国"],["redtube|korean","RedTube·韩国"],["redtube|cosplay","RedTube·Cosplay"],["redtube|webcam","RedTube·主播"],["redtube|russian","RedTube·俄罗斯"],["redtube|indian","RedTube·印度"],["redtube|transgender","RedTube·变性"],["redtube|lesbian","RedTube·女同"],["redtube|latina","RedTube·拉丁"],["redtube|milf","RedTube·熟女"],["redtube|amateur","RedTube·素人"],["redtube|masturbation","RedTube·自慰"],["redtube|blonde","RedTube·金发"],["redtube|ebony","RedTube·黑人"],["redtube|model/angela+white","RedTube·模特·Angela White"],["redtube|model/eva+elfie","RedTube·模特·Eva Elfie"]]},{"id":"group|site:tube8","name":"Tube8","cats":[["tube8|new","Tube8·全部最新"],["tube8|chinese","Tube8·中国"],["tube8|asian","Tube8·亚洲"],["tube8|japanese","Tube8·日本"],["tube8|thai","Tube8·泰国"],["tube8|korean","Tube8·韩国"],["tube8|cosplay","Tube8·Cosplay"],["tube8|webcam","Tube8·主播"],["tube8|russian","Tube8·俄罗斯"],["tube8|indian","Tube8·印度"],["tube8|transgender","Tube8·变性"],["tube8|lesbian","Tube8·女同"],["tube8|latina","Tube8·拉丁"],["tube8|milf","Tube8·熟女"],["tube8|amateur","Tube8·素人"],["tube8|masturbation","Tube8·自慰"],["tube8|blonde","Tube8·金发"],["tube8|ebony","Tube8·黑人"],["tube8|model/angela-white","Tube8·模特·Angela White"]]},{"id":"group|site:thumbzilla","name":"Thumbzilla","cats":[["thumbzilla|new","Thumbzilla·首页全部"],["thumbzilla|chinese","Thumbzilla·中国"],["thumbzilla|asian","Thumbzilla·亚洲"],["thumbzilla|japanese","Thumbzilla·日本"],["thumbzilla|thai","Thumbzilla·泰国"],["thumbzilla|korean","Thumbzilla·韩国"],["thumbzilla|cosplay","Thumbzilla·Cosplay"],["thumbzilla|threesome","Thumbzilla·三人"],["thumbzilla|webcam","Thumbzilla·主播"],["thumbzilla|russian","Thumbzilla·俄罗斯"],["thumbzilla|indian","Thumbzilla·印度"],["thumbzilla|bigass","Thumbzilla·大屁股"],["thumbzilla|lesbian","Thumbzilla·女同"],["thumbzilla|small-tits","Thumbzilla·小胸"],["thumbzilla|latina","Thumbzilla·拉丁"],["thumbzilla|milf","Thumbzilla·熟女"],["thumbzilla|amateur","Thumbzilla·素人"],["thumbzilla|pussy-licking","Thumbzilla·舔逼"],["thumbzilla|blonde","Thumbzilla·金发"],["thumbzilla|ebony","Thumbzilla·黑人"],["thumbzilla|model/angela-white","Thumbzilla·模特·Angela White"],["thumbzilla|channel/puba","Thumbzilla·频道·Puba"]]},{"id":"group|site:eporner","name":"Eporner","cats":[["eporner|new","Eporner·首页全部"],["eporner|tag:chinese","Eporner·中国"],["eporner|asian","Eporner·亚洲"],["eporner|japanese","Eporner·日本"],["eporner|tag:thai","Eporner·泰国"],["eporner|玩偶姐姐","Eporner·玩偶姐姐免费搜索"],["eporner|糖心","Eporner·糖心Vlog免费搜索"],["eporner|tag:pinay","Eporner·菲律宾"],["eporner|korean","Eporner·韩国"],["eporner|madou","Eporner·麻豆免费搜索"],["eporner|cosplay","Eporner·Cosplay"],["eporner|webcam","Eporner·主播"],["eporner|shemale","Eporner·人妖"],["eporner|russian","Eporner·俄罗斯"],["eporner|uniform","Eporner·制服"],["eporner|tag:indian","Eporner·印度"],["eporner|lesbian","Eporner·女同"],["eporner|pregnant","Eporner·孕妇"],["eporner|tag:latina","Eporner·拉丁"],["eporner|blonde","Eporner·金发"],["eporner|ebony","Eporner·黑人"],["eporner|eva elfie","Eporner·Eva Elfie搜索"]]},{"id":"group|site:pornone","name":"PornOne","cats":[["pornone|new","PornOne·首页全部"],["pornone|chinese","PornOne·中国"],["pornone|asian","PornOne·亚洲"],["pornone|japanese","PornOne·日本"],["pornone|thai","PornOne·泰国"],["pornone|korean","PornOne·韩国"],["pornone|cosplay","PornOne·Cosplay"],["pornone|onlyfans","PornOne·OnlyFans"],["pornone|stockings","PornOne·丝袜"],["pornone|shemale","PornOne·人妖"],["pornone|russian","PornOne·俄罗斯"],["pornone|indian","PornOne·印度"],["pornone|lesbian","PornOne·女同"],["pornone|pregnant","PornOne·孕妇"],["pornone|latina","PornOne·拉丁"],["pornone|massage","PornOne·按摩"],["pornone|milf","PornOne·熟女"],["pornone|amateur","PornOne·素人"],["pornone|blonde","PornOne·金发"],["pornone|ebony","PornOne·黑人"]]},{"id":"group|site:empflix","name":"EmpFlix","cats":[["empflix|new","EmpFlix·精选"],["empflix|chinese","EmpFlix·中国"],["empflix|asian","EmpFlix·亚洲"],["empflix|japanese","EmpFlix·日本"],["empflix|thai","EmpFlix·泰国"],["empflix|korean","EmpFlix·韩国"],["empflix|cosplay","EmpFlix·Cosplay"],["empflix|stockings","EmpFlix·丝袜"],["empflix|webcam","EmpFlix·主播"],["empflix|shemale","EmpFlix·人妖"],["empflix|russian","EmpFlix·俄罗斯"],["empflix|indian","EmpFlix·印度"],["empflix|lesbian","EmpFlix·女同"],["empflix|latina","EmpFlix·拉丁"],["empflix|massage","EmpFlix·按摩"],["empflix|milf","EmpFlix·熟女"],["empflix|amateur","EmpFlix·素人"],["empflix|blonde","EmpFlix·金发"],["empflix|ebony","EmpFlix·黑人"]]},{"id":"group|site:sunporno","name":"SunPorno","cats":[["sunporno|new","SunPorno·热门趋势"],["sunporno|chinese","SunPorno·中国"],["sunporno|asian","SunPorno·亚洲"],["sunporno|japanese","SunPorno·日本"],["sunporno|thai","SunPorno·泰国"],["sunporno|korean","SunPorno·韩国"],["sunporno|cosplay","SunPorno·Cosplay"],["sunporno|stockings","SunPorno·丝袜"],["sunporno|shemale","SunPorno·人妖"],["sunporno|russian","SunPorno·俄罗斯"],["sunporno|indian","SunPorno·印度"],["sunporno|lesbian","SunPorno·女同"],["sunporno|pregnant","SunPorno·孕妇"],["sunporno|latina","SunPorno·拉丁"],["sunporno|massage","SunPorno·按摩"],["sunporno|milf","SunPorno·熟女"],["sunporno|amateur","SunPorno·素人"],["sunporno|blonde","SunPorno·金发"],["sunporno|ebony","SunPorno·黑人"],["sunporno|model/angela-white","SunPorno·模特·Angela White"]]},{"id":"group|site:rule34","name":"Rule34Video","cats":[["rule34|new","Rule34Video·全部最新"],["rule34|asian","Rule34Video·亚洲"],["rule34|japanese","Rule34Video·日本"],["rule34|korean","Rule34Video·韩国"],["rule34|cosplay","Rule34Video·Cosplay"],["rule34|stockings","Rule34Video·丝袜"],["rule34|creampie","Rule34Video·中出"],["rule34|russian","Rule34Video·俄罗斯"],["rule34|futanari","Rule34Video·双性人"],["rule34|maid","Rule34Video·女仆"],["rule34|lesbian","Rule34Video·女同"],["rule34|pregnant","Rule34Video·孕妇"],["rule34|nurse","Rule34Video·护士"],["rule34|uncensored","Rule34Video·无码"],["rule34|milf","Rule34Video·熟女"],["rule34|yuri","Rule34Video·百合"],["rule34|anal","Rule34Video·肛交"],["rule34|tentacles","Rule34Video·触手"],["rule34|ahegao","Rule34Video·阿嘿颜"],["rule34|model/jackerman","Rule34Video·模特·Jackerman"]]},{"id":"group|site:cb","name":"Chaturbate","cats":[["cb|all","Chaturbate·直播·全部"],["cb|chinese","Chaturbate·直播·中国"],["cb|asia","Chaturbate·直播·亚洲"],["cb|asia_female","Chaturbate·直播·亚洲女"],["cb|trans","Chaturbate·直播·变性"],["cb|female","Chaturbate·直播·女"],["cb|couple","Chaturbate·直播·情侣"]]},{"id":"group|site:sc","name":"Stripchat","cats":[["sc|all","Stripchat·直播·全部"],["sc|chinese","Stripchat·直播·中国"],["sc|asia","Stripchat·直播·亚洲"],["sc|trans","Stripchat·直播·变性"],["sc|couple","Stripchat·直播·情侣"]]},{"id":"group|site:javtiful","name":"Javtiful","cats":[["javtiful|videos","Javtiful·日本全部最新"],["javtiful|videos?sort=most_viewed","Javtiful·日本热门"],["javtiful|videos?sort=most_liked","Javtiful·日本精选"],["javtiful|category/chinese-av","Javtiful·中国"],["javtiful|category/cosplay","Javtiful·日本Cosplay"],["javtiful|category/office-lady","Javtiful·日本OL"],["javtiful|category/married-woman","Javtiful·日本人妻"],["javtiful|category/affair","Javtiful·日本出轨"],["javtiful|category/drama","Javtiful·日本剧情"],["javtiful|category/big-tits","Javtiful·日本大胸"],["javtiful|category/female-boss","Javtiful·日本女上司"],["javtiful|category/mature-woman","Javtiful·日本成熟女人"],["javtiful|category/nurse","Javtiful·日本护士"],["javtiful|category/milf","Javtiful·日本熟女"],["javtiful|category/amateur","Javtiful·日本素人"],["javtiful|category/beautiful-girl","Javtiful·日本美女粉嫩"],["javtiful|actress/julia","Javtiful·女优·Julia"],["javtiful|actress/kuramoto-sumire","Javtiful·女优·仓本菫"],["javtiful|actress/kitano-mina","Javtiful·女优·北野未奈"],["javtiful|actress/tenma-yui","Javtiful·女优·天马唯"],["javtiful|actress/yayoi-mizuki","Javtiful·女优·弥生美月"],["javtiful|actress/hatano-yui","Javtiful·女优·波多野结衣"],["javtiful|actress/hamasaki-mao","Javtiful·女优·滨崎真绪"],["javtiful|actress/minatsuki-hikaru","Javtiful·女优·皆月光"],["javtiful|actress/shinoda-yuu","Javtiful·女优·筱田优"],["javtiful|actress/misono-waka","Javtiful·女优·美园和花"],["javtiful|actress/hanazawa-himari","Javtiful·女优·花泽日葵"],["javtiful|actress/iioka-kanako","Javtiful·女优·饭冈加奈子"]]},{"id":"group|site:av123","name":"123AV","cats":[["av123|all","123AV·日本全部最新"],["av123|hot","123AV·日本热门"],["av123|makers/s-cute","123AV·日本S-Cute粉嫩"],["av123|genres/creampie","123AV·日本中出"],["av123|genres/drama","123AV·日本剧情"],["av123|all?sort=week","123AV·日本周榜"],["av123|genres/squirting","123AV·日本喷水"],["av123|genres/big-tits","123AV·日本大胸"],["av123|genres/older-sister","123AV·日本姐姐"],["av123|genres/shaved-pussy","123AV·日本白虎粉嫩"],["av123|genres/amateur","123AV·日本素人"],["av123|genres/beautiful-breasts","123AV·日本美乳"],["av123|genres/beautiful-girl","123AV·日本美女粉嫩"],["av123|genres/big-ass","123AV·日本美臀"],["av123|genres/solowork","123AV·日本自慰单人"],["av123|genres/slender","123AV·日本身材苗条"],["av123|genres/high-vision","123AV·日本高画质"],["av123|actresses/aika","123AV·女优·Aika"],["av123|actresses/yua-mikami","123AV·女优·三上悠亚"],["av123|actresses/nagi-hikaru","123AV·女优·凪光"],["av123|actresses/mina-kitano","123AV·女优·北野未奈"],["av123|actresses/hibiki-ohtsuki","123AV·女优·大槻响"],["av123|actresses/ichika-matsumoto","123AV·女优·松本一香"],["av123|actresses/kaede-karen","123AV·女优·枫可怜"],["av123|actresses/yui-hatano","123AV·女优·波多野结衣"],["av123|actresses/hamazaki-mao","123AV·女优·滨崎真绪"],["av123|actresses/miu-shiramine","123AV·女优·白峰美羽"],["av123|actresses/shinoda-yu","123AV·女优·筱田优"]]},{"id":"group|site:sexvid","name":"Sexvid","cats":[["sexvid|c/asian/date","Sexvid·亚洲最新"],["sexvid|home","Sexvid·全部热门"],["sexvid|c/japanese/date","Sexvid·日本最新"],["sexvid|c/chinese/duration","Sexvid·中国"],["sexvid|c/asian/duration","Sexvid·亚洲粉嫩"],["sexvid|c/japanese/duration","Sexvid·日本粉嫩"],["sexvid|c/thai/duration","Sexvid·泰国"],["sexvid|c/pov/duration","Sexvid·POV"],["sexvid|c/stockings/duration","Sexvid·丝袜"],["sexvid|c/russian/duration","Sexvid·俄罗斯"],["sexvid|c/lingerie/duration","Sexvid·内衣"],["sexvid|c/solo/duration","Sexvid·单人自慰"],["sexvid|c/indian/duration","Sexvid·印度"],["sexvid|c/squirting/duration","Sexvid·喷水"],["sexvid|c/latina/duration","Sexvid·拉丁"],["sexvid|c/massage/duration","Sexvid·按摩"],["sexvid|c/old-young/duration","Sexvid·熟女"],["sexvid|c/shaved/duration","Sexvid·白虎粉嫩"],["sexvid|c/hardcore/duration","Sexvid·硬核"],["sexvid|c/amateur/duration","Sexvid·素人"],["sexvid|c/tits/duration","Sexvid·美乳"],["sexvid|c/babes/duration","Sexvid·美女粉嫩"],["sexvid|c/big-ass/duration","Sexvid·美臀"],["sexvid|c/anal/duration","Sexvid·肛交"],["sexvid|c/masturbation/duration","Sexvid·自慰"],["sexvid|c/homemade/duration","Sexvid·自拍"],["sexvid|c/interracial/duration","Sexvid·跨种族"],["sexvid|c/petite/duration","Sexvid·身材苗条"]]},{"id":"group|site:zbporn","name":"ZBPorn","cats":[["zbporn|latest-updates","ZBPorn·全部最新"],["zbporn|most-popular","ZBPorn·全部热门"],["zbporn|search/chinese","ZBPorn·中国搜索"],["zbporn|categories/asian","ZBPorn·亚洲粉嫩"],["zbporn|categories/japanese","ZBPorn·日本粉嫩"],["zbporn|search/thai","ZBPorn·泰国搜索"],["zbporn|search/filipina","ZBPorn·菲律宾搜索"],["zbporn|search/korean","ZBPorn·韩国搜索"],["zbporn|categories/stockings","ZBPorn·丝袜"],["zbporn|categories/creampie","ZBPorn·中出"],["zbporn|categories/webcams","ZBPorn·主播"],["zbporn|categories/russian","ZBPorn·俄罗斯"],["zbporn|categories/solo","ZBPorn·单人自慰"],["zbporn|categories/shemales","ZBPorn·变性"],["zbporn|categories/big-tits","ZBPorn·大胸"],["zbporn|categories/pornstars","ZBPorn·女优"],["zbporn|categories/fingering","ZBPorn·扣逼自慰"],["zbporn|categories/massage","ZBPorn·按摩"],["zbporn|categories/milfs","ZBPorn·熟女"],["zbporn|categories/close-ups","ZBPorn·特写粉嫩"],["zbporn|categories/sex-toys","ZBPorn·玩具自慰"],["zbporn|categories/amateur","ZBPorn·素人"],["zbporn|categories/tits","ZBPorn·美乳"],["zbporn|categories/babes","ZBPorn·美女粉嫩"],["zbporn|categories/big-asses","ZBPorn·美臀"],["zbporn|categories/blondes","ZBPorn·金发美女"],["zbporn|categories/hd-videos","ZBPorn·高画质"],["zbporn|categories/brunettes","ZBPorn·黑发美女"]]},{"id":"group|site:korean","name":"韩国粉嫩","cats":[["korean|home","韩国粉嫩·全部最新"],["korean|tag/threesome","韩国粉嫩·三人"],["korean|tag/creampie","韩国粉嫩·中出"],["korean|tag/asian-erotic","韩国粉嫩·亚洲情色"],["korean|tag/wife","韩国粉嫩·人妻"],["korean|tag/uniform","韩国粉嫩·制服"],["korean|tag/drama","韩国粉嫩·剧情"],["korean|tag/office","韩国粉嫩·办公室OL"],["korean|tag/solo","韩国粉嫩·单人"],["korean|tag/big-tits","韩国粉嫩·大胸"],["korean|tag/lesbian","韩国粉嫩·女同"],["korean|tag/actress","韩国粉嫩·女演员"],["korean|tag/mother","韩国粉嫩·妈妈"],["korean|tag/sister","韩国粉嫩·姐姐"],["korean|tag/young","韩国粉嫩·年轻美女"],["korean|tag/nurse","韩国粉嫩·护士"],["korean|tag/massage","韩国粉嫩·按摩"],["korean|tag/celebrity-porn-movies","韩国粉嫩·明星女神"],["korean|tag/romance","韩国粉嫩·浪漫剧情"],["korean|tag/milf","韩国粉嫩·熟女"],["korean|tag/amateur","韩国粉嫩·素人"],["korean|tag/nude-boobs","韩国粉嫩·美乳"],["korean|tag/beautiful-girl","韩国粉嫩·美女粉嫩"],["korean|tag/korean-sex","韩国粉嫩·韩国性爱"],["korean|tag/korean-erotic","韩国粉嫩·韩国情色粉嫩"],["korean|tag/korean-adult-movies","韩国粉嫩·韩国成人电影"],["korean|category/korean","韩国粉嫩·韩国电影"],["korean|tag/hd","韩国粉嫩·高画质"]]},{"id":"group|site:porndig","name":"PornDig","cats":[["porndig|home","PornDig·全部热门"],["porndig|channels/38/asian","PornDig·亚洲粉嫩"],["porndig|studios/42/javhd.html","PornDig·日本JAV"],["porndig|videos/s=thai","PornDig·泰国搜索"],["porndig|channels/1233/cosplay","PornDig·Cosplay"],["porndig|channels/816/stockings","PornDig·丝袜"],["porndig|channels/47/creampie","PornDig·中出"],["porndig|channels/882/full-hd","PornDig·全高清1080"],["porndig|channels/1178/solo","PornDig·单人自慰"],["porndig|channels/68/squirters","PornDig·喷水"],["porndig|channels/43/big-boobs","PornDig·大胸"],["porndig|channels/40/lesbian","PornDig·女同"],["porndig|channels/67/small-tits","PornDig·小胸粉嫩"],["porndig|channels/34/young","PornDig·年轻美女"],["porndig|channels/1243/erotic","PornDig·情色粉嫩"],["porndig|channels/41/mature","PornDig·成熟女人"],["porndig|channels/1234/nurse","PornDig·护士"],["porndig|channels/74/massage","PornDig·按摩"],["porndig|channels/1117/european","PornDig·欧洲"],["porndig|channels/39/milf","PornDig·熟女"],["porndig|channels/1198/big-ass","PornDig·美臀"],["porndig|channels/33/anal","PornDig·肛交"],["porndig|channels/48/masturbation","PornDig·自慰"],["porndig|channels/1172/uhd-4k","PornDig·超高清4K"],["porndig|channels/36/blonde","PornDig·金发美女"],["porndig|videos/s=cosplay","PornDig·Cosplay搜索"],["porndig|videos/s=big-tits","PornDig·大胸搜索"],["porndig|videos/s=petite","PornDig·身材苗条搜索"]]}],"preset":{"ts":1798457704,"groups":{"nikia|recommend":[["https://teenxy.com/videos/27651/wowgirls-nikia-a-girl-with-an-amazing-body-stuns-a-guy/","WOWGIRLS Nikia - A Girl With An Amazing Body Stuns A Guy","https://icdn05.teenxy.com/47973/2398621_1.webp","TEENXY 12:46","nikia|recommend"],["https://teenxy.com/videos/16443/wowgirls-very-cute-russian-model-nikia-talking-about-her-life-ans-playing-with-her-pussy/","WOWGIRLS Very cute Russian model Nikia talking about her lif","https://icdn04.teenxy.com/16000/16443/preview_360p.mp4.jpg","TEENXY 15:39","nikia|recommend"],["https://teenxy.com/videos/14599/wowgirls-hottest-gifted-with-a-beautiful-body-stunning-nikia-also-highly-skilled-in-sex/","WOWGIRLS HOTTEST Gifted with a beautiful body stunning Nikia","https://icdn04.teenxy.com/14000/14599/preview_360p.mp4.jpg","TEENXY 16:26","nikia|recommend"],["https://teenxy.com/videos/12302/wowgirls-beautiful-russian-blonde-nikia-luring-her-tutor-into-a-great-hardcore-action/","WOWGIRLS Beautiful Russian blonde Nikia luring her tutor int","https://icdn04.teenxy.com/12000/12302/preview_360p.mp4.jpg","TEENXY 16:05","nikia|recommend"],["https://teenxy.com/videos/11506/wowgirls-beautiful-girl-nikia-getting-her-pussy-licked-by-her-boyfriend-and-then-fucked-by-him/","WOWGIRLS Beautiful girl Nikia getting her pussy licked by he","https://icdn04.teenxy.com/11000/11506/preview_360p.mp4.jpg","TEENXY 15:36","nikia|recommend"],["https://teenxy.com/videos/11470/wowgirls-beautiful-petite-girl-nikia-getting-fucked-in-different-positions/","WOWGIRLS Beautiful petite girl Nikia getting fucked in diffe","https://icdn04.teenxy.com/11000/11470/preview_360p.mp4.jpg","TEENXY 15:54","nikia|recommend"],["https://teenxy.com/videos/11491/wowgirls-hottest-nikia-a-hottie-with-a-perfect-body-spoiling-the-lucky-boy-with-real-lust/","WOWGIRLS HOTTEST Nikia - a hottie with a perfect body spoili","https://icdn04.teenxy.com/11000/11491/preview_360p.mp4.jpg","TEENXY 12:27","nikia|recommend"],["https://teenxy.com/videos/8430/wowgirls-nikia-answers-some-straight-questions-and-showing-off-her-perfect-body/","WOWGIRLS Nikia answers some straight questions and showing o","https://icdn04.teenxy.com/8000/8430/preview_360p.mp4.jpg","TEENXY 12:31","nikia|recommend"]],"group|site:teenxy":[["https://teenxy.com/videos/26564/russian-man-markus-dupree-fucks-young-exotic-girl-vina-skys-ass/","Russian Man Markus Dupree Fucks Young Exotic Girl Vina Skys Ass","https://icdn05.teenxy.com/48550/2427461_1.webp","TEENXY 34:20","teenxy|asian-porn"],["https://teenxy.com/videos/34611/super-hot-amateur-japanese-babe-banged/","Super Hot Amateur Japanese Babe Banged","https://icdn05.teenxy.com/45153/2257608_1.webp","TEENXY 118:05","teenxy|asian-porn"],["https://teenxy.com/videos/10364/i-wake-him-to-fuck-my-horny-pussy/","I Wake Him To fuck My Horny Pussy","https://icdn04.teenxy.com/10000/10364/preview_360p.mp4.jpg","TEENXY 14:25","teenxy|asian-porn"],["https://teenxy.com/videos/25738/horny-petite-babes-taking-some-hot-cock-ride-one-at-a-t/","Horny Petite Babes Taking Some Hot Cock Ride One At A T","https://icdn05.teenxy.com/48982/2449071_1.webp","TEENXY 7:14","teenxy|asian-porn"],["https://teenxy.com/videos/31684/rin-aoki-and-pal-get-played-with-by-fat-guy-fingered-bj/","Rin Aoki And Pal Get Played With By Fat Guy Fingered BJ","https://icdn05.teenxy.com/45356/2267757_1.webp","TEENXY 11:56","teenxy|asian-porn"],["https://teenxy.com/videos/29052/may-thai-exchange-student-lessons/","May Thai - Exchange Student Lessons","https://icdn05.teenxy.com/46071/2303511_1.webp","TEENXY 9:39","teenxy|asian-porn"],["https://teenxy.com/videos/27776/petite-asian-violet-rae-gets-impaled-on-a-bbc/","Petite Asian Violet Rae Gets Impaled On A BBC","https://icdn05.teenxy.com/47913/2395641_1.webp","TEENXY 8:23","teenxy|asian-porn"],["https://teenxy.com/videos/15359/hot-asian-roommate-can-t-make-rent/","Hot Asian Roommate Can't Make Rent","https://icdn04.teenxy.com/15000/15359/preview_360p.mp4.jpg","TEENXY 23:56","teenxy|asian-porn"]],"group|asian":[["https://teenxy.com/videos/26564/russian-man-markus-dupree-fucks-young-exotic-girl-vina-skys-ass/","Russian Man Markus Dupree Fucks Young Exotic Girl Vina Skys Ass","https://icdn05.teenxy.com/48550/2427461_1.webp","TEENXY 34:20","teenxy|asian-porn"],["https://teenxy.com/videos/34611/super-hot-amateur-japanese-babe-banged/","Super Hot Amateur Japanese Babe Banged","https://icdn05.teenxy.com/45153/2257608_1.webp","TEENXY 118:05","teenxy|asian-porn"],["https://teenxy.com/videos/10364/i-wake-him-to-fuck-my-horny-pussy/","I Wake Him To fuck My Horny Pussy","https://icdn04.teenxy.com/10000/10364/preview_360p.mp4.jpg","TEENXY 14:25","teenxy|asian-porn"],["https://teenxy.com/videos/25738/horny-petite-babes-taking-some-hot-cock-ride-one-at-a-t/","Horny Petite Babes Taking Some Hot Cock Ride One At A T","https://icdn05.teenxy.com/48982/2449071_1.webp","TEENXY 7:14","teenxy|asian-porn"],["https://teenxy.com/videos/31684/rin-aoki-and-pal-get-played-with-by-fat-guy-fingered-bj/","Rin Aoki And Pal Get Played With By Fat Guy Fingered BJ","https://icdn05.teenxy.com/45356/2267757_1.webp","TEENXY 11:56","teenxy|asian-porn"],["https://teenxy.com/videos/29052/may-thai-exchange-student-lessons/","May Thai - Exchange Student Lessons","https://icdn05.teenxy.com/46071/2303511_1.webp","TEENXY 9:39","teenxy|asian-porn"],["https://teenxy.com/videos/27776/petite-asian-violet-rae-gets-impaled-on-a-bbc/","Petite Asian Violet Rae Gets Impaled On A BBC","https://icdn05.teenxy.com/47913/2395641_1.webp","TEENXY 8:23","teenxy|asian-porn"],["https://teenxy.com/videos/15359/hot-asian-roommate-can-t-make-rent/","Hot Asian Roommate Can't Make Rent","https://icdn04.teenxy.com/15000/15359/preview_360p.mp4.jpg","TEENXY 23:56","teenxy|asian-porn"]],"group|beauty":[["https://teenxy.com/videos/18656/joymii-hot-blonde-ivi-rein-handles-a-big-cock-in-her-tight-pussy-during-naughty-sex/","JOYMII - Hot Blonde Ivi Rein Handles A Big Cock In Her Tight","https://icdn04.teenxy.com/18000/18656/preview_360p.mp4.jpg","TEENXY 11:16","teenxy|search/Joymii"],["https://teenxy.com/videos/8123/joymii-naughty-mary-rock-invites-her-hot-bestie-over-for-a-threesome-with-her-hung-boyfriend/","JOYMII - Naughty Mary Rock Invites Her Hot Bestie Over For a","https://icdn04.teenxy.com/8000/8123/preview_360p.mp4.jpg","TEENXY 11:56","teenxy|search/Joymii"],["https://teenxy.com/videos/11203/joymii-hungry-guy-destroys-his-sexy-stepsister-s-virgin-pussy-all-afternoon/","JOYMII - Hungry Guy Destroys His Sexy Stepsister's Virgin Pu","https://icdn04.teenxy.com/11000/11203/preview_360p.mp4.jpg","TEENXY 12:04","teenxy|search/Joymii"],["https://teenxy.com/videos/18655/joymii-stunning-girl-tries-to-get-her-boyfriend-s-attention-with-her-pretty-pussy/","JOYMII - Stunning Girl Tries To Get Her Boyfriend's Attentio","https://icdn04.teenxy.com/18000/18655/preview_360p.mp4.jpg","TEENXY 10:36","teenxy|search/Joymii"],["https://teenxy.com/videos/18660/joymii-cute-brunette-rides-her-boyfriend-s-big-cock-with-her-warm-pussy-to-get-his-attention/","JOYMII - Cute Brunette Rides Her Boyfriend's Big Cock With H","https://icdn04.teenxy.com/18000/18660/preview_360p.mp4.jpg","TEENXY 10:36","teenxy|search/Joymii"],["https://teenxy.com/videos/7638/joymii-caring-boyfriend-has-morning-sex-with-his-sexy-18yo-girlfriend-after-breakfast-in-bed/","JOYMII - Caring Boyfriend Has Morning Sex With His Sexy 18yo","https://icdn04.teenxy.com/7000/7638/preview_360p.mp4.jpg","TEENXY 12:27","teenxy|search/Joymii"],["https://teenxy.com/videos/18651/joymii-cute-brunette-kylie-green-loves-getting-her-tight-pussy-fucked-by-a-big-cock/","JOYMII - Cute Brunette Kylie Green Loves Getting Her Tight P","https://icdn04.teenxy.com/18000/18651/preview_360p.mp4.jpg","TEENXY 11:16","teenxy|search/Joymii"],["https://teenxy.com/videos/10455/joymii-naturally-stacked-babe-has-her-pussy-passionately-destroyed-by-her-long-time-best-friend/","JOYMII - Naturally Stacked Babe Has Her Pussy Passionately D","https://icdn04.teenxy.com/10000/10455/preview_360p.mp4.jpg","TEENXY 12:05","teenxy|search/Joymii"]],"group|site:aijiao":[["https://aijiaox.com/watch/5iewgb2pboq0/","麻豆传媒 出差艳遇 上了心仪已久的女同事","http://127.0.0.1:9978/proxy?do=py&siteKey=baoyu&url=aHR0cHM6Ly9uZXcyLmJuZ2hncy5jbi91cGxvYWRfMDEvdXBsb2FkLzIwMjYxMjEzLzIwMjYxMjEzMTAzNjQwNjk0ODEuanBlZy53ZWJw&type=img","爱交 31:12","aijiao|madouchuanmei"],["https://aijiaox.com/watch/ob2354dcsxkz/","麻豆传媒 人体寿司多人把玩女体盛","http://127.0.0.1:9978/proxy?do=py&siteKey=baoyu&url=aHR0cHM6Ly9uZXcyLmJuZ2hncy5jbi91cGxvYWRfMDEvdXBsb2FkLzIwMjYxMjEzLzIwMjYxMjEzMTAzMzMxNDg3MDAuanBlZy53ZWJw&type=img","爱交 33:17","aijiao|madouchuanmei"],["https://aijiaox.com/watch/dtmxoi09rm0z/","麻豆传媒 爱吮棒棒糖 少女肉棒成瘾舔不停","http://127.0.0.1:9978/proxy?do=py&siteKey=baoyu&url=aHR0cHM6Ly9uZXcyLmJuZ2hncy5jbi91cGxvYWRfMDEvdXBsb2FkLzIwMjYxMTI5LzIwMjYxMTI5MTMwNTI0NjcxNDQuanBlZy53ZWJw&type=img","爱交 26:33","aijiao|madouchuanmei"],["https://aijiaox.com/watch/8m1kmb2rcuqp/","麻豆传媒 吴梦梦性爱游戏实况 首款情色手游AV","http://127.0.0.1:9978/proxy?do=py&siteKey=baoyu&url=aHR0cHM6Ly9uZXcyLmJuZ2hncy5jbi91cGxvYWRfMDEvdXBsb2FkLzIwMjYxMTI5LzIwMjYxMTI5MTMwMzU1NzgxNjYuanBlZy53ZWJw&type=img","爱交 35:47","aijiao|madouchuanmei"],["https://aijiaox.com/watch/w21afvvq6p7m/","麻豆传媒 温芮欣书店里止不住淫水的学姐","http://127.0.0.1:9978/proxy?do=py&siteKey=baoyu&url=aHR0cHM6Ly9uZXcyLmJuZ2hncy5jbi91cGxvYWRfMDEvdXBsb2FkLzIwMjYxMTI5LzIwMjYxMTI5MTMwMzM2MTk1ODQuanBlZy53ZWJw&type=img","爱交 35:16","aijiao|madouchuanmei"],["https://aijiaox.com/watch/u2zzadev2j83/","麻豆传媒  樱空桃桃 足球少女的浪漫邂逅 嫩足学妹的高潮 美乳丰臀超反差小姐姐","http://127.0.0.1:9978/proxy?do=py&siteKey=baoyu&url=aHR0cHM6Ly9uZXcyLmJuZ2hncy5jbi91cGxvYWRfMDEvdXBsb2FkLzIwMjYxMTI5LzIwMjYxMTI5MTMwMzMwMzI1MDkuanBlZy53ZWJw&type=img","爱交 17:59","aijiao|madouchuanmei"],["https://aijiaox.com/watch/q8kn0ee3xr0k/","麻豆传媒 吴梦梦 沉沦于偷欢的荡妇姐妹","http://127.0.0.1:9978/proxy?do=py&siteKey=baoyu&url=aHR0cHM6Ly9uZXcyLmJuZ2hncy5jbi91cGxvYWRfMDEvdXBsb2FkLzIwMjYxMTIzLzIwMjYxMTIzMTg1NDQwNzMxNDYuanBlZy53ZWJw&type=img","爱交 30:01","aijiao|madouchuanmei"],["https://aijiaox.com/watch/6q2ip194es85/","麻豆传媒  苏清歌 国风秘院","http://127.0.0.1:9978/proxy?do=py&siteKey=baoyu&url=aHR0cHM6Ly9uZXcyLmJuZ2hncy5jbi91cGxvYWRfMDEvdXBsb2FkLzIwMjYxMTIzLzIwMjYxMTIzMTg1NDEzMTg3NzYuanBlZy53ZWJw&type=img","爱交 40:38","aijiao|madouchuanmei"]],"group|site:elitebabes":[["https://www.elitebabes.com/stunning-18-elloise-in-erotic-performance-125816/","A seductive gal spreads her long pale legs wide and rubs her","https://cdn.elitebabes.com/content/261252/3773260_masonry_400.jpg","EliteBabes","elitebabes|new"],["https://www.elitebabes.com/metart-x-julia-morozzi-in-julias-christmas-2-125808/","Redhead Julia Morozzi wishes you a merry Christmas as she be","https://cdn.elitebabes.com/content/261252/3773250_masonry_400.jpg","EliteBabes","elitebabes|new"],["https://www.elitebabes.com/the-life-erotic-viviene-vee-in-spitting-2-125784/","Vivienne Vee, a hot Ukrainian brunette in a tight black leat","https://cdn.elitebabes.com/content/261249/3763801_masonry_400.jpg","EliteBabes","elitebabes|new"],["https://www.elitebabes.com/straplez-vixi-rafi-in-playing-your-game-2-125783/","Her hot friend bends the stockinged babe over and fucks her ","https://cdn.elitebabes.com/content/261249/3763800_masonry_400.jpg","EliteBabes","elitebabes|new"],["https://www.elitebabes.com/viv-thomas-pearl-in-pearls-for-christmas-125782/","Lula tilts Pearl's face closer and kisses her tenderly, her ","https://cdn.elitebabes.com/content/261249/3763799_masonry_400.jpg","EliteBabes","elitebabes|new"],["https://www.elitebabes.com/watch-4-beauty-irene-rouse-in-little-red-riding-hood-125794/","Irene slowly circles her fingers around her wet vagina befor","https://cdn.elitebabes.com/content/261251/3763394_masonry_400.jpg","EliteBabes","elitebabes|new"],["https://www.elitebabes.com/watch-4-beauty-irene-rouse-in-top-model-in-red-125795/","Spread your legs, relax, and get aroused watching Irene brin","https://cdn.elitebabes.com/content/261251/3763395_masonry_400.jpg","EliteBabes","elitebabes|new"],["https://www.elitebabes.com/eternal-desire-mitzix-in-deep-emotions-125748/","Raven-haired MitziX bends over the couch and fingers her puf","https://cdn.elitebabes.com/content/261247/3755399_masonry_400.jpg","EliteBabes","elitebabes|new"]],"group|site:beeg":[["beeg|454360173423941","Martina puts her foot on his face before he comes on hers","https://thumbs.externulls.com/videos/454360173423941/723.webp?size=640x360","Beeg 34:30","beeg|index"],["beeg|487869527882146","Horny Stepmom Gigi Dior Begs Stepson to Give Her Every Drop ","https://thumbs.externulls.com/videos/487869527882146/211.webp?size=640x360","Beeg 29:40","beeg|index"],["beeg|628885137577325","Stepsister's sneak-out turns into sex with her stepbrother","https://thumbs.externulls.com/videos/628885137577325/949.webp?size=640x360","Beeg 25:07","beeg|index"],["beeg|833822433942986","Petite blonde in stockings seduces for creampie","https://thumbs.externulls.com/videos/833822433942986/402.webp?size=640x360","Beeg 10:23","beeg|index"],["beeg|999692760900700","Stepsister catches him and acts out his fantasy","https://thumbs.externulls.com/videos/999692760900700/453.webp?size=640x360","Beeg 19:51","beeg|index"],["beeg|869851814238792","Stranger observed through window during evening walk","https://thumbs.externulls.com/videos/869851814238792/516.webp?size=640x360","Beeg 10:38","beeg|index"],["beeg|391021209980027","Ancient Greek God Himeros Creampied My Pussy :3 - Spirite Mo","https://thumbs.externulls.com/videos/391021209980027/96.webp?size=640x360","Beeg 10:02","beeg|index"],["beeg|108115390823293","I can barely hold back from cumming on this horny blonde in ","https://thumbs.externulls.com/videos/108115390823293/253.webp?size=640x360","Beeg 11:10","beeg|index"]],"group|site:porntrex":[["https://www.porntrex.com/video/3464062/test-crvr-261-3","test-CRVR-261-3-美波もも","https://ptx.cdntrex.com/contents/videos_screenshots/3464000/3464062/300x168/1.jpg?v=3","Porntrex","porntrex|latest-updates"],["https://www.porntrex.com/video/3463919/wifey-mayalynn","Wifey - Mayalynn","https://ptx.cdntrex.com/contents/videos_screenshots/3463000/3463919/300x168/1.jpg?v=3","Porntrex","porntrex|latest-updates"],["https://www.porntrex.com/video/3463899/summer-vixen-horny-threesome2","Summer Vixen Horny Threesome 2","https://ptx.cdntrex.com/contents/videos_screenshots/3463000/3463899/300x168/1.jpg?v=3","Porntrex","porntrex|latest-updates"],["https://www.porntrex.com/video/3463887/trueanal-lilith-grace4","TrueAnal - Lilith Grace","https://ptx.cdntrex.com/contents/videos_screenshots/3463000/3463887/300x168/1.jpg?v=3","Porntrex","porntrex|latest-updates"],["https://www.porntrex.com/video/3463997/mommyblowsbest-taylor-wild3","MommyBlowsBest - Taylor Wild 3","https://ptx.cdntrex.com/contents/videos_screenshots/3463000/3463997/300x168/1.jpg?v=3","Porntrex","porntrex|latest-updates"],["https://www.porntrex.com/video/3464001/teamskeetallstars-addison-vodka","TeamSkeetAllstars - Addison Vodka","https://ptx.cdntrex.com/contents/videos_screenshots/3464000/3464001/300x168/1.jpg?v=3","Porntrex","porntrex|latest-updates"],["https://www.porntrex.com/video/3463971/privatesociety-emma3","PrivateSociety - Emma","https://ptx.cdntrex.com/contents/videos_screenshots/3463000/3463971/300x168/1.jpg?v=3","Porntrex","porntrex|latest-updates"],["https://www.porntrex.com/video/3463957/onlyfans-skylar-vox-stripper-takes-you-to-the-vip-room-to-drain-your-balls","OnlyFans - Skylar Vox Stripper Takes You To The VIP Room To ","https://ptx.cdntrex.com/contents/videos_screenshots/3463000/3463957/300x168/1.jpg?v=3","Porntrex","porntrex|latest-updates"]],"group|site:xv":[["https://www.xvideos.com/video.olakkllbb44/61511412/0/a_very_unholy_christmas_at_the_north_pole._naughty_or_nice_you_decide_-_ai_interactive_video","A very Unholy Christmas at the North Pole. Naughty or nice? ","https://thumb-cdn77.xvideos-cdn.com/4d1f7723-c7e7-4e74-a6ad-550db0ba4952/8/xv_1_t.jpg","XVideos 16 min","xv|home"],["https://www.xvideos.com/video.olaupckbd80/61511412/0/thick_18yo_cleaning_lady_fucks_for_a_rise","Thick 18yo Cleaning Lady Fucks For A Rise","https://thumb-cdn77.xvideos-cdn.com/9ffe999f-09b9-41c6-be51-d34344a78069/8/xv_29_t.jpg","XVideos 11 min","xv|home"],["https://www.xvideos.com/video.oluaufc390f/61511412/0/she_wanted_it_in_the_ass._all_of_it.","She Wanted It in the Ass. All of It.","https://thumb-cdn77.xvideos-cdn.com/14e6b342-e28b-4dae-8a91-8452ebd0f820/6/xv_13_t.jpg","XVideos 10 min","xv|home"],["https://www.xvideos.com/video.olitvmkd12c/61511412/0/stepsister_got_fucked_during_a_game","Stepsister got Fucked during a Game","https://thumbs-gcore.xvideos-cdn.com/4521d1ff-c018-4583-9b71-61fbd3877ede/6/xv_30_t.jpg","XVideos 15 min","xv|home"],["https://www.xvideos.com/video.olobaat0aeb/61511412/0/i_suck_dick_7_times_a_week","I suck dick 7 times a week","https://thumb-cdn77.xvideos-cdn.com/b9744f42-6505-4a88-b8d8-0cb20bdfb156/6/xv_24_t.jpg","XVideos 6 min","xv|home"],["https://www.xvideos.com/video.oluhohmfb1d/61511412/0/fuck_me_stepdaddy_stepdaughter_sneaks_into_her_stepfather_s_bed_with_no_underwear_on_","Fuck me, stepdaddy! Stepdaughter sneaks into her stepfather’","https://thumbs-gcore.xvideos-cdn.com/0a913045-142f-44be-af1e-5087c490a3fc/6/xv_18_t.jpg","XVideos 10 min","xv|home"],["https://www.xvideos.com/video.oladktp56e6/61511412/0/fucking_my_horny_mother-in-law_on_christmas_eve","Fucking My Horny Mother-In-Law On Christmas Eve","https://thumb-cdn77.xvideos-cdn.com/8c93c17a-0719-425b-881f-e4fda56c4955/8/xv_28_t.jpg","XVideos 15 min","xv|home"],["https://www.xvideos.com/video.olabkve3287/61511412/0/busty_blonde_feels_every_inch_deep","Busty Blonde Feels Every Inch Deep","https://thumb-cdn77.xvideos-cdn.com/5b24f49b-bc6d-4d27-9e9c-c7f22d1defa7/8/xv_30_t.jpg","XVideos 11 min","xv|home"]],"group|site:ph":[["https://www.pornhub.com/view_video.php?viewkey=6ac57fe05ecf6","Hot Step Sis Uses My Cock As A Prop For Her OnlyFans ~ Cassi","https://pix-cdn77.phncdn.com/c6531/videos/202610/06/64938615/original_64938615.mp4/plain/ex:1:no/bg:0:0:0/rs:fit:258:145/vts:727?hash=97dCAuaAn9Bdd1tcZw90QqnT8hc=&validto=1798473841","Pornhub 13:42","ph|new"],["https://www.pornhub.com/view_video.php?viewkey=6b0fcd0f4668c","Compilation: three horny girls fuck the same guy and suck hi","https://pix-cdn77.phncdn.com/c6531/videos/202612/02/71295445/original_71295445.mp4/plain/ex:1:no/bg:0:0:0/rs:fit:258:145/vts:314?hash=o7GOOPeagKcvbpViPBP45Npf-98=&validto=1798473404","Pornhub 10:05","ph|new"],["https://www.pornhub.com/view_video.php?viewkey=67e2f9bef0da3","Sex Obsessed Valerica Steele begs Stepbro to pound her pussy","https://ei.phncdn.com/videos/202503/25/466307165/original/(m=q21SM_ZbecuKGgaaaa)(mh=j4tPk3VhgOJdUlCU)0.jpg","Pornhub 35:59","ph|new"],["https://www.pornhub.com/view_video.php?viewkey=6b308ee63607a","Swallowing everything, showing off her juicy butt, and givin","https://pix-cdn77.phncdn.com/c6531/videos/202612/27/74251585/original_74251585.mp4/plain/ex:1:no/bg:0:0:0/rs:fit:320:180/vts:299?hash=av35eZf9muvi9OkE7alwTsa1qxU=&validto=1798472926","Pornhub 7:04","ph|new"],["https://www.pornhub.com/view_video.php?viewkey=6b307243f0ef5","The best blowjob in the doggy-style position—she’ll make you","https://pix-cdn77.phncdn.com/c6531/videos/202612/27/74240585/original_74240585.mp4/plain/ex:1:no/bg:0:0:0/rs:fit:320:180/vts:67?hash=DwmGuE5RmyHmwxV1_FI8eivXRVI=&validto=1798473892","Pornhub 7:05","ph|new"],["https://www.pornhub.com/view_video.php?viewkey=6b1ead5d1285e","The Last Fuck Of The Year! Part 2 – Playing With All Her Lit","https://pix-cdn77.phncdn.com/c6541/videos/202612/13/72660515/original/01a28621-9260-7416-b871-bf963d1a7afb.png/plain/rs:fit:320:180?hash=af0RjTKBmJqO6fT864qmkWz1X6U=&validto=1798472926","Pornhub 12:50","ph|new"],["https://www.pornhub.com/view_video.php?viewkey=6ad2f560e6aa0","Kayla Synz Welcomes Nick East","https://pix-cdn77.phncdn.com/c6541/videos/202610/17/66111735/original/01a1480f-5519-7010-9868-6fc0cf3a221f.jpg/plain/rs:fit:320:180?hash=BhZ-Z7rZ2mBwnkmAT9oyMcZImLk=&validto=1798473512","Pornhub 11:28","ph|new"],["https://www.pornhub.com/view_video.php?viewkey=6b312430aa245","Watching a movie with my sexy neighbor ended with her stradd","https://pix-cdn77.phncdn.com/c6531/videos/202612/27/74303515/original_74303515.mp4/plain/ex:1:no/bg:0:0:0/rs:fit:320:180/vts:586?hash=EdZYvO5TnDGtZ0lVh_lx2mlCkeU=&validto=1798473015","Pornhub 13:46","ph|new"]],"group|site:xnxx":[["https://www.xnxx.com/video-19i2rrd3/the_seamstress_couldn_t_take_it_","the seamstress couldn't take it!","https://thumb-cdn77.xnxx-cdn.com/00fb67f7-86ff-4bee-8415-35b458aa6695/0/xn_7_t.jpg","XNXX","xnxx|all"],["https://www.xnxx.com/video-1bztkl35/my_stepdad_taught_me_how_to_use_a_dildo","My stepdad taught me how to use a dildo","https://thumb-cdn77.xnxx-cdn.com/b2a32965-f4f8-4c6e-aa7d-5c1e36b0daf4/0/xn_26_t.jpg","XNXX","xnxx|all"],["https://www.xnxx.com/video-1eys697d/big_step_sister_teaches_you_to_relax","Big Step Sister Teaches You To Relax","https://thumb-cdn77.xnxx-cdn.com/ba014007-0512-43d0-8b23-d0f304b1f5a6/0/xn_20_t.jpg","XNXX","xnxx|all"],["https://www.xnxx.com/video-c719p8b/dillion_carter_learns_how_to_wrestle_with_her_step_dad","Dillion Carter learns how to wrestle with her Step Dad","https://thumb-cdn77.xnxx-cdn.com/39bdc6c9-91f8-4f93-91b0-e28561e5f3a5/0/xn_10_t.jpg","XNXX","xnxx|all"],["https://www.xnxx.com/video-1b3uyt86/i_helped_my_stepsister_cope_with_stress.","I helped my stepsister cope with stress.","https://thumb-cdn77.xnxx-cdn.com/d040161d-e4e8-4d20-b2e2-4b6e1df527c0/0/xn_2_t.jpg","XNXX","xnxx|all"],["https://www.xnxx.com/video-mm1jjfa/fuck","fuck","https://thumb-cdn77.xnxx-cdn.com/3b693fa8-cfe5-4690-b0b5-41581147acec/0/xn_2_t.jpg","XNXX","xnxx|all"],["https://www.xnxx.com/video-14pgd387/latina_has_its_first_customer_to_visit","latina has its first customer to visit","https://thumb-cdn77.xnxx-cdn.com/14615516-2150-410e-b406-743d47ee973f/0/xn_4_t.jpg","XNXX","xnxx|all"],["https://www.xnxx.com/video-17fruk54/teaching_him_to_eat_me","teaching him to eat me","https://thumb-cdn77.xnxx-cdn.com/7021c817-8c3c-4934-9241-70dcda67a88a/0/xn_3_t.jpg","XNXX","xnxx|all"]],"group|site:youporn":[["https://www.youporn.com/watch/17123465/marseline-2-nigonika-2023/","Marseline Top Masturbation in the bathtub _ 2 in one + bonus _ NIGONIKA best porn 2023","https://fi1-ph.ypncdn.com/videos/202303/02/426551291/thumbs_40/(m=eGM68f)(mh=pVJaGR12IDc4GaJg)15.jpg","YouPorn 13:40","youporn|new"],["https://www.youporn.com/watch/102866481/","My best friend's mom let me share her bed","https://fi1-ph.ypncdn.com/videos/202308/30/438450331/original/(m=eGM68f)(mh=psp26otEFM3qukCJ)0.jpg","YouPorn 12:04","youporn|new"],["https://www.youporn.com/watch/103431331/","Spectacular RIMMING - PEGGING and PROSTATE MILKING 💦","https://fi1-ph.ypncdn.com/videos/202312/21/445143601/original/(m=eGM68f)(mh=ORaDQqj5YfAayRpN)0.jpg","YouPorn 16:17","youporn|new"],["https://www.youporn.com/watch/291161611/","Step Daughter Punished for Dressing Like A Slut","https://pix-cdn77.ypncdn.com/c6531/videos/202610/09/65235905/original_65235905.mp4/plain/rs:fit:416:234/vts:846?hash=KG3Me470rjv8UZFuOrMHvWMNFiI=&validto=1798461278","YouPorn 18:48","youporn|new"],["https://www.youporn.com/watch/228655251/","Reality Kings - Hippy lesbian threesome","https://fi1-ph.ypncdn.com/videos/201504/30/48349351/original/(m=eGM68f)(mh=ZHuKwy6VKZX_5w0s)12.jpg","YouPorn 11:35","youporn|new"],["https://www.youporn.com/watch/191680311/","I fucked my Stepmom like my dad no longer can.","https://fi1-ph.ypncdn.com/videos/202506/24/470793355/original/(m=eGM68f)(mh=UQY4OSTTun9Fvgye)12.jpg","YouPorn 22:34","youporn|new"],["https://www.youporn.com/watch/221407781/","She let him stay the night... This is what happened in the morning","https://pix-cdn77.ypncdn.com/c6371/videos/202603/31/43908905/original_43908905.mp4/plain/rs:fit:416:234/vts:806?hash=KQu80C-D2ancaIEIGKKiQZo0xdI=&validto=1798461278","YouPorn 17:55","youporn|new"],["https://www.youporn.com/watch/191064271/","Sharing The Bed With Big Titty Roommate - Angie Faith - Perfect Girlfriend - Alex Adams","https://fi1-ph.ypncdn.com/videos/202412/01/461247671/thumbs_10/(m=eGM68f)(mh=OP96j1w3nUAJyHJ9)8.jpg","YouPorn 09:32","youporn|new"]],"group|site:xhamster":[["https://xhamster.com/videos/shy-cosplayer-y-becomes-homura-then-things-get-raw-and-messy-angle1-xhFWHNc","Shy Cosplayer Y Becomes Homura - Then Things Get Raw and Mes","https://ic-vt-nss.xhcdn.com/a/ZTRiZGM2OTdjMzY0YzYwOTBkZGRlMWU4ZmY1MDhjMmU/s(w:1280,h:720),webp/032/125/098/v2/2560x1440.222.webp","xHamster","xhamster|new"],["https://xhamster.com/videos/my-stepsisters-multiple-orgasms-fingers-cunnilingus-vibrator-xhpkAx7","My Stepsisters Multiple Orgasms. Fingers. Cunnilingus. Vibra","https://ic-vt-nss.xhcdn.com/a/YWI4ZjZmNTRmNmRiNjU3YTc5MGUzODUxOGU4Y2VjMmI/s(w:1280,h:720),webp/032/125/177/v2/2560x1440.205.webp","xHamster","xhamster|new"],["https://xhamster.com/videos/mantra-mind-melt-misha-owns-my-mind-repeat-until-you-cum-hands-free-xhSDRhV","Mantra Mind Melt: Misha Owns My Mind, Repeat Until You Cum H","https://ic-vt-nss.xhcdn.com/a/MWI1ZjNmZTExZjQ5MmNkOWM1OWVjOGJkMjQwNjZkODA/s(w:1280,h:720),webp/032/125/113/v2/2560x1440.206.webp","xHamster","xhamster|new"],["https://xhamster.com/videos/big-load-on-white-toenails-xhevk6g","Big Load on White Toenails","https://ic-vt-nss.xhcdn.com/a/OGE4ZDUwZDI2MTM0ZWYzNDQ3YmZhNTBlNGEyZjk0NTE/s(w:1280,h:720),webp/032/124/947/v2/2560x1440.208.webp","xHamster","xhamster|new"],["https://xhamster.com/videos/neighbour-aunty-fucking-xhs0gSL","Neighbour Aunty Fucking","https://ic-vt-nss.xhcdn.com/a/ZjlmMjg2YzBmNDcxYzY0NjQzYjdmNDkzYTg5NTRiNGU/s(w:1280,h:720),webp/032/125/183/v2/2560x1440.204.webp","xHamster","xhamster|new"],["https://xhamster.com/videos/persororation-of-a-missionary-without-condom-to-an-unknown-girl-xhszlwu","Persororation of a Missionary Without Condom to an Unknown G","https://ic-vt-nss.xhcdn.com/a/NDlhODhhNWI0MGM1YzhlNGYwYWI0ODM3YTE4M2RkZDQ/s(w:1280,h:720),webp/032/125/173/v2/2560x1440.210.webp","xHamster","xhamster|new"],["https://xhamster.com/videos/dripping-wet-steamy-shower-xhdVeLL","Dripping Wet Steamy Shower","https://ic-vt-nss.xhcdn.com/a/ZDYyODBjZmZjM2I3NzNlM2U2ZWMxYjM2NWE0Yjg2MDc/s(w:1280,h:720),webp/032/125/187/1280x720.17987558.jpg","xHamster","xhamster|new"],["https://xhamster.com/videos/my-milkman-ask-for-the-bill-payment-indian-village-bhabhi-paying-milk-bill-by-hardfuck-in-kitchen-with-hindi-audio-xhfLXrD","My milkman ask for the bill payment, Indian village bhabhi p","https://ic-vt-nss.xhcdn.com/a/ZmJiMGQ3YWMyY2Q1NDdmZjcyMDQ5NDhlNzFhOWMxMWY/s(w:1280,h:720),webp/032/107/771/v2/2560x1440.215.webp","xHamster","xhamster|new"]],"group|site:txxx":[["https://txxx.com/videos/21880401/inked-babe-bends-for-deep-anal-play-with-pals/","Inked Babe Bends For Deep Anal Play With Pals","https://tn.txxx.tube/contents/videos_screenshots/21880000/21880401/288x162/8.jpg","TXXX 10:09","txxx|new"],["https://txxx.com/videos/21881867/mature-makiko-nakane-gets-fucked-after-work-and-cums-hard/","Mature Makiko Nakane Gets Fucked After Work and Cums Hard","https://tn.txxx.tube/contents/videos_screenshots/21881000/21881867/288x162/1.jpg","TXXX 09:04","txxx|new"],["https://txxx.com/videos/21884373/johntronx-inked-thai-girl-gets-pussy-banged-in-bkk/","JohnTronX - Inked Thai girl gets pussy banged in BKK","https://tn.txxx.tube/contents/videos_screenshots/21884000/21884373/288x162/1.jpg","TXXX 12:45","txxx|new"],["https://txxx.com/videos/21880269/this-tattooed-brunette-latina-had-pierced-nipples-and-a-throat-made-for-my-facefuck/","This tattooed BRUNETTE LATINA had pierced nipples and a thro","https://tn.txxx.tube/contents/videos_screenshots/21880000/21880269/288x162/1.jpg","TXXX 10:08","txxx|new"],["https://txxx.com/videos/21880263/lez-be-bad-hailey-rose-earns-her-girlfriend-kenna-james-forgiveness-with-a-hard-strap-on-fucking/","LEZ BE BAD Hailey Rose Earns Her Girlfriend Kenna James Forg","https://tn.txxx.tube/contents/videos_screenshots/21880000/21880263/288x162/9.jpg","TXXX 15:34","txxx|new"],["https://txxx.com/videos/21874815/abella-danger-and-darcie-dolce-in-well-do-anything-to-be-in-this-sorority-and-you-should-too/","Abella Danger And Darcie Dolce In Well Do Anything To Be In ","https://tn.txxx.tube/contents/videos_screenshots/21874000/21874815/288x162/1.jpg","TXXX 06:14","txxx|new"],["https://txxx.com/videos/21880259/cuck4k-she-cheats-he-watches/","CUCK4K. She cheats, he watches","https://tn.txxx.tube/contents/videos_screenshots/21880000/21880259/288x162/1.jpg","TXXX 15:27","txxx|new"],["https://txxx.com/videos/21881821/chubby-latina-pri-melancia-has-her-fat-pussy-stuffed/","Chubby Latina Pri Melancia Has Her Fat Pussy Stuffed","https://tn.txxx.tube/contents/videos_screenshots/21881000/21881821/288x162/8.jpg","TXXX 06:31","txxx|new"]],"group|site:hclips":[["https://hclips.com/videos/89840/mature-honey/","mature honey","https://hctn.nv7s.com/contents/videos_screenshots/89000/89840/240x180/9.jpg","HClips 12:25","hclips|new"],["https://hclips.com/videos/38045/korean-sex-004-part-1/","Tattooed Asian gf home porn 1","https://hctn.nv7s.com/contents/videos_screenshots/38000/38045/240x180/1.jpg","HClips 19:46","hclips|new"],["https://hclips.com/videos/38061/korean-sex-008-part-3/","Korean amateurs homemade porn 3","https://hctn.nv7s.com/contents/videos_screenshots/38000/38061/240x180/1.jpg","HClips 12:45","hclips|new"],["https://hclips.com/videos/36295/asian-porn-0080/","Asian Cam Slut","https://hctn.nv7s.com/contents/videos_screenshots/36000/36295/240x180/1.jpg","HClips 31:58","hclips|new"],["https://hclips.com/videos/119423/older-wife-is-still-hawt/","Older wife is still hawt","https://hctn.nv7s.com/contents/videos_screenshots/119000/119423/240x180/1.jpg","HClips 08:09","hclips|new"],["https://hclips.com/videos/62750/14102008004/","Hot Indian GF with big tits does BJ","https://hctn.nv7s.com/contents/videos_screenshots/62000/62750/240x180/1.jpg","HClips 07:51","hclips|new"],["https://hclips.com/videos/37480/asian-porn-40765/","Asian gives a striptease at home","https://hctn.nv7s.com/contents/videos_screenshots/37000/37480/240x180/1.jpg","HClips 25:09","hclips|new"],["https://hclips.com/videos/80997/indonesian-gal-with-bald-wet-crack-fucked/","Indonesian gal with bald wet crack fucked","https://hctn.nv7s.com/contents/videos_screenshots/80000/80997/240x180/5.jpg","HClips 12:09","hclips|new"]],"group|site:upornia":[["https://upornia.com/videos/68711/saggy-russian-aged/","Saggy Russian Aged","https://tn.upornia.com/contents/videos_screenshots/68000/68711/360x240/20.jpg","Upornia 06:48","upornia|new"],["https://upornia.com/videos/58159/younger-sister-of-my-wife-came/","Younger Step sister of my wife came (18+)","https://tn.upornia.com/contents/videos_screenshots/58000/58159/360x240/11.jpg","Upornia 37:22","upornia|new"],["https://upornia.com/videos/487098/mom-looks-so-hot-in-her-nylons/","Step mom looks so hot in her nylons","https://tn.upornia.com/contents/videos_screenshots/487000/487098/360x240/8.jpg","Upornia 12:27","upornia|new"],["https://upornia.com/videos/209092/mother-had-looked-sexily-when-i-went-back-to-my-hometown/","Step mother had looked sexily When I went back to my hometown.","https://tn.upornia.com/contents/videos_screenshots/209000/209092/360x240/9.jpg","Upornia 43:30","upornia|new"],["https://upornia.com/videos/124404/bus-d/","bus D","https://tn.upornia.com/contents/videos_screenshots/124000/124404/360x240/1.jpg","Upornia 18:50","upornia|new"],["https://upornia.com/videos/204480/my-super-hawt-wife-is-stripping-for-me/","My super hawt wife is stripping for me","https://tn.upornia.com/contents/videos_screenshots/204000/204480/360x240/3.jpg","Upornia 10:48","upornia|new"],["https://upornia.com/videos/567019/yerena-non-professional-clip-on-1-24-15-19-32-from-chaturbate/","yerena non-professional clip on 1/24/15 19:32 from chaturbate","https://tn.upornia.com/contents/videos_screenshots/567000/567019/360x240/11.jpg","Upornia 31:41","upornia|new"],["https://upornia.com/videos/10115/oiled-asian-darling-prefers-getting-massaged-by-her-friend/","Oiled Asian darling prefers getting massaged by her friend","https://tn.upornia.com/contents/videos_screenshots/10000/10115/360x240/15.jpg","Upornia 235:58","upornia|new"]],"group|site:hdzog":[["https://hdzog.com/videos/5979/fat-girlfriend-riding-on-a-cock/","Fat girlfriend riding on a cock","https://tn.hdzog.com/contents/videos_screenshots/5000/5979/300x169/1.jpg","HDZog 10:00","hdzog|new"],["https://hdzog.com/videos/1035/a-body-of-a-goddess-and-the-mind-of-a-slut/","A body of a goddess and the mind of a slut","https://tn.hdzog.com/contents/videos_screenshots/1000/1035/300x169/1.jpg","HDZog 10:00","hdzog|new"],["https://hdzog.com/videos/45468/i-039-ve-never-been-with-a-girl-like-that/","Ive Never Been With A Girl Like That","https://tn.hdzog.com/contents/videos_screenshots/45000/45468/300x169/1.jpg","HDZog 43:05","hdzog|new"],["https://hdzog.com/videos/46422/office-fuck/","office fuck","https://tn.hdzog.com/contents/videos_screenshots/46000/46422/300x169/1.jpg","HDZog 28:08","hdzog|new"],["https://hdzog.com/videos/3038/if-you-like-tall-curvy-chicks/","If you like tall curvy chicks","https://tn.hdzog.com/contents/videos_screenshots/3000/3038/300x169/1.jpg","HDZog 09:00","hdzog|new"],["https://hdzog.com/videos/47235/moms-cream-pie-2-m22/","Step moms Cream Pie 2 m22","https://tn.hdzog.com/contents/videos_screenshots/47000/47235/300x169/8.jpg","HDZog 27:34","hdzog|new"],["https://hdzog.com/videos/2476183/marina-gold-in-horny-sex-movie-old-young-try-to-watch-for-youve-seen/","Marina Gold In Horny Sex Movie Old/young Try To Watch For Youve Seen (18+)","https://tn.hdzog.com/contents/videos_screenshots/2476000/2476183/300x169/1.jpg","HDZog 31:53","hdzog|new"],["https://hdzog.com/videos/47088/alex-fucking-n15/","Alex Fucking  N15","https://tn.hdzog.com/contents/videos_screenshots/47000/47088/300x169/5.jpg","HDZog 35:01","hdzog|new"]],"group|site:pornzog":[["https://pornzog.com/video/29706780/pearl-struggles-in-a-blue-straitjacket/","Pearl struggles in a blue straitjacket","https://tn1.pornzog.com/media/videos/tmb/029/706/780/1.jpg","PornZog","pornzog|new"],["https://pornzog.com/video/29706781/curvy-redhead-imprisoned-in-straitjacket-and-leg-irons/","Curvy redhead imprisoned in straitjacket and leg irons","https://tn1.pornzog.com/media/videos/tmb/029/706/781/1.jpg","PornZog","pornzog|new"],["https://pornzog.com/video/29706765/juicy-black-booty09-atia-vegas/","Juicy Black Booty09 - Atia Vegas","https://tn1.pornzog.com/media/videos/tmb/029/706/765/1.jpg","PornZog","pornzog|new"],["https://pornzog.com/video/29706766/ebony-babe-wants-to-be-fucked-hard-all-night-by-matthew-meier-and-white-bull/","Ebony Babe Wants To Be Fucked Hard All Night By - Matthew Meier And White Bull","https://tn1.pornzog.com/media/videos/tmb/029/706/766/1.jpg","PornZog","pornzog|new"],["https://pornzog.com/video/29706475/granny-foursome-camilla-creampie-lexsi-layla-ladybird-and-lady-bird/","Granny Foursome Camilla Creampie Lexsi - Layla Ladybird And Lady Bird","https://tn1.pornzog.com/media/videos/tmb/029/706/475/1.jpg","PornZog","pornzog|new"],["https://pornzog.com/video/29706767/hot-beautiful-african-babes-089/","Hot Beautiful African Babes 089","https://tn1.pornzog.com/media/videos/tmb/029/706/767/1.jpg","PornZog","pornzog|new"],["https://pornzog.com/video/29706763/ddhz-013-woman-addicted-to-confinement-a-claustrophobic-business-woman-riona-hirose-scene-4/","[ddhz-013] Woman Addicted To Confinement, A Claustrophobic Business Woman, Riona Hirose Scene 4","https://tn1.pornzog.com/media/videos/tmb/029/706/763/1.jpg","PornZog","pornzog|new"],["https://pornzog.com/video/29706768/ebony-beach-slut-rides-white-cock-on-the-rocks/","Ebony Beach Slut Rides White Cock On The Rocks","https://tn1.pornzog.com/media/videos/tmb/029/706/768/1.jpg","PornZog","pornzog|new"]],"group|site:redtube":[["https://www.redtube.com/321047991","Slutty cheating GF gets used from mouth to pussy by a Snapch","https://pix-cdn77.rdtcdn.com/c6531/videos/202612/27/74293505/original_74293505.mp4/plain/ex:1:no/bg:0:0:0/rs:fit:384:216/vts:777?hash=IUdZEieJXI1bOdJQ1xPE_9rUr9E=&validto=1798391261","RedTube 17:16","redtube|new"],["https://www.redtube.com/321048531","Cheating slutty GF invites Snapchat random to pound her and ","https://pix-cdn77.rdtcdn.com/c6531/videos/202612/27/74293605/original_74293605.mp4/plain/ex:1:no/bg:0:0:0/rs:fit:384:216/vts:642?hash=J9FuKAZMfeJQGfKRKaY05YhThBw=&validto=1798391261","RedTube 14:17","redtube|new"],["https://www.redtube.com/321048481","Watching a movie with my sexy neighbor ended with her stradd","https://pix-cdn77.rdtcdn.com/c6531/videos/202612/27/74303515/original_74303515.mp4/plain/rs:fit:384:216/vts:619?hash=1dwKOZYa_VN5if-K8a5DzDvws2I=&validto=1798391261","RedTube 13:46","redtube|new"],["https://www.redtube.com/321048131","Sexy ebony/Asian compilation full vids coming soon","https://pix-cdn77.rdtcdn.com/c6531/videos/202612/27/74304165/original_74304165.mp4/plain/rs:fit:384:216/vts:470?hash=5hjWqoQ5WkLv96bBFXl8YJ9qkpU=&validto=1798391261","RedTube 10:27","redtube|new"],["https://www.redtube.com/321049481","Bouncing Ass and a Fountain: Squirt Right on the Camera","https://pix-cdn77.rdtcdn.com/c6371/videos/202512/28/34103535/original_34103535.mp4/plain/rs:fit:384:216/vts:452?hash=3E6EqJhgDxjdQrkZe9VHZiFGiZs=&validto=1798391261","RedTube 10:03","redtube|new"],["https://www.redtube.com/321049011","¡Cómo tocar a una mujer! al ver su cuerpo desnudo, perdí el ","https://pix-cdn77.rdtcdn.com/c6531/videos/202612/27/74304795/original_74304795.mp4/plain/rs:fit:384:216/vts:417?hash=CFjkQyVVPYFXQSeaKgGSl7wpAfk=&validto=1798391261","RedTube 9:16","redtube|new"],["https://www.redtube.com/321049971","【乳首吸引】お\"ぉぉぉんっっ💕初めての吸引器で肥大化させた乳首をはじく度にピュッピュッ…デカ乳首しごいて大量潮吹きしちゃ","https://pix-cdn77.rdtcdn.com/c6531/videos/202612/27/74298645/original_74298645.mp4/plain/rs:fit:384:216/vts:405?hash=FH3j55lHI-CFq9QVKjNh_3cv4G0=&validto=1798391261","RedTube 9:00","redtube|new"],["https://www.redtube.com/321048861","Bedroom chest massage turning into a handjob","https://pix-cdn77.rdtcdn.com/c6531/videos/202612/27/74293915/original_74293915.mp4/plain/rs:fit:384:216/vts:315?hash=D45FpFZ6an-_eaCr6vyV6gFxrqo=&validto=1798391261","RedTube 7:01","redtube|new"]],"group|site:tube8":[["https://www.tube8.com/porn-video/321228171/","MASTURBATION CHALLENGE - JOI FOR WOMEN","https://ei-ph.t8cdn.com/videos/202412/28/462454871/original/(m=eGM68f)(mh=xy4UdPyLNfA1b-O9)8.jpg","Tube8 11:27","tube8|new"],["https://www.tube8.com/porn-video/321228061/","Sensual Busty Cougar Strips For Nude Yoga","https://pix-cdn77.t8cdn.com/c6531/videos/202612/17/73193585/original_73193585.m4v/plain/rs:fit:416:234/vts:678?hash=r15LpcOelpAr_67Qphfxk-ek8d4=&validto=1798461293","Tube8 15:05","tube8|new"],["https://www.tube8.com/porn-video/321228021/","All Natural Blonde Beauty Masturbates During Jerk Off Instruction","https://pix-cdn77.t8cdn.com/c6531/videos/202612/11/72454305/original_72454305.m4v/plain/rs:fit:416:234/vts:678?hash=ZXOwdx9N70EGjPGX12ex3Bgje64=&validto=1798461293","Tube8 15:05","tube8|new"],["https://www.tube8.com/porn-video/321227961/","Tuve sexo con un repartidor y le pedí que se quitara el condón","https://pix-cdn77.t8cdn.com/c6531/videos/202612/28/74372295/original_74372295.mp4/plain/rs:fit:416:234/vts:483?hash=dzuuGw3SshhsE7iGmd-ISTOA7KE=&validto=1798461293","Tube8 10:44","tube8|new"],["https://www.tube8.com/porn-video/321227211/","Perfect Cock Sloppy masturbation with nice load","https://ei-ph.t8cdn.com/videos/202306/22/434063691/original/(m=eGM68f)(mh=avB6ADN6NI5u1HQY)6.jpg","Tube8 07:06","tube8|new"],["https://www.tube8.com/porn-video/321226761/","Exclusive shaved pussy orgasm","https://pix-cdn77.t8cdn.com/c6531/videos/202612/28/74407885/original_74407885.mp4/plain/rs:fit:416:234/vts:369?hash=ehOeRWkQlKW4AFDZBjxkSez0O_k=&validto=1798461293","Tube8 08:12","tube8|new"],["https://www.tube8.com/porn-video/321226031/","Ride 012","https://pix-cdn77.t8cdn.com/c6531/videos/202612/28/74393755/original_74393755.mp4/plain/rs:fit:416:234/vts:192?hash=7DWmOfrMPL2s7n0wHFOzzkvRoxg=&validto=1798461295","Tube8 04:16","tube8|new"],["https://www.tube8.com/porn-video/321225771/","Blowjob 012","https://pix-cdn77.t8cdn.com/c6531/videos/202612/28/74393685/original_74393685.mp4/plain/rs:fit:416:234/vts:332?hash=8jJ_628L7sZGxpncsvTZ2rSSaAA=&validto=1798461295","Tube8 07:23","tube8|new"]],"group|site:thumbzilla":[["https://www.thumbzilla.com/watch/321046081/","BRAZZERS- Juan Sneaks Into The Bathroom And Gives Curvy Leil","https://fi1-ph.ypncdn.com/videos/202306/29/434502091/original/(m=eGM68f)(mh=XItO1PEeVrVUHLn9)12.jpg","Thumbzilla 10:43","thumbzilla|new"],["https://www.thumbzilla.com/watch/321045501/","Kay Lovely Eats Pussy While Dark-Haired Babe Face Sits Her","https://pix-cdn77.ypncdn.com/c6531/videos/202612/27/74300485/original_74300485.mp4/plain/rs:fit:416:234/vts:234?hash=IoeTsc_J9z22YSD9yvarZsZugUE=&validto=1798391263","Thumbzilla 05:13","thumbzilla|new"],["https://www.thumbzilla.com/watch/321038851/","Vivienne Vo Bends Over for Rough Doggy on an Outdoor Blanket","https://pix-cdn77.ypncdn.com/c6531/videos/202612/27/74296165/original_74296165.mp4/plain/rs:fit:416:234/vts:732?hash=8bHKEC787DFjsCpMC9Tkh7IRmtE=&validto=1798391263","Thumbzilla 16:17","thumbzilla|new"],["https://www.thumbzilla.com/watch/321038541/","Food Truck Gathering Brings Friends Together for Hot Dogs","https://pix-cdn77.ypncdn.com/c6531/videos/202612/27/74293845/original_74293845.mp4/plain/rs:fit:416:234/vts:235?hash=OZlInAV4cpMrFoY27w4Mx1xYIiE=&validto=1798391263","Thumbzilla 05:14","thumbzilla|new"],["https://www.thumbzilla.com/watch/321023801/","Kylie Rocket Kisses Her Girl While a Blonde Tongue-Fucks Her","https://pix-cdn77.ypncdn.com/c6531/videos/202612/27/74287295/original_74287295.mp4/plain/rs:fit:416:234/vts:234?hash=_3tiuVWOPOAB9GIEOoyUczPvJ5M=&validto=1798391263","Thumbzilla 05:13","thumbzilla|new"],["https://www.thumbzilla.com/watch/321023221/","I Got Fucked on the Table With Everyone Watching and Filming","https://pix-cdn77.ypncdn.com/c6531/videos/202612/27/74288905/original_74288905.mp4/plain/rs:fit:416:234/vts:732?hash=Pt0J_QrhJtfucGZ00UcpZnRmXY8=&validto=1798391263","Thumbzilla 16:17","thumbzilla|new"],["https://www.thumbzilla.com/watch/321015491/","Girlfriend Teaches First Time - miuzxc / Sex Dater","https://pix-cdn77.ypncdn.com/c6531/videos/202612/27/74262065/original_74262065.mp4/plain/rs:fit:416:234/vts:1224?hash=m1W6rwQrJAughCTeVY6VmModfqI=&validto=1798391263","Thumbzilla 27:12","thumbzilla|new"],["https://www.thumbzilla.com/watch/321010981/","Jennifer White Takes Turns Sucking Dick While Getting Fucked","https://pix-cdn77.ypncdn.com/c6531/videos/202612/27/74281685/original_74281685.mp4/plain/rs:fit:416:234/vts:235?hash=GdZvtz0C7Dk63-QXS0651wdWd4U=&validto=1798391263","Thumbzilla 05:14","thumbzilla|new"]],"group|site:eporner":[["https://www.eporner.com/video-fPAK4l9mzAQ/changing-the-order-doesn-t-change-the-result-086/","Changing The Order Doesn't Change The Result 086","https://static-ca-cdn.eporner.com/thumbs/static4/1/19/193/19323531/13_240.jpg","Eporner 51:39","eporner|new"],["https://www.eporner.com/video-gY6FjCrVHeB/booty/","Booty","https://static-ca-cdn.eporner.com/thumbs/static4/1/19/193/19325535/12_240.jpg","Eporner 8:30","eporner|new"],["https://www.eporner.com/video-84nXakW5RkH/nc-hotwife-meets-a-bbc/","NC Hotwife Meets A BBC","https://static-ca-cdn.eporner.com/thumbs/static4/1/19/193/19357368/13_240.jpg","Eporner 48:27","eporner|new"],["https://www.eporner.com/video-Wq6anKKW5mn/milf-teaching-step-son/","Milf Teaching Step Son","https://static-ca-cdn.eporner.com/thumbs/static4/1/18/188/18832011/4_240.jpg","Eporner 44:30","eporner|new"],["https://www.eporner.com/video-31fazhuUW6c/ebony-wants-bbc/","Ebony Wants Bbc","https://static-ca-cdn.eporner.com/thumbs/static4/1/19/192/19212591/8_240.jpg","Eporner 37:34","eporner|new"],["https://www.eporner.com/video-gvGfS6fb8EM/chubby-anal-deep/","Chubby Anal Deep","https://static-ca-cdn.eporner.com/thumbs/static4/1/19/193/19364785/10_240.jpg","Eporner 33:17","eporner|new"],["https://www.eporner.com/video-RbvJ10UCgvm/vxen-curvy-pawg-babe/","Vxen Curvy Pawg Babe ②④","https://static-ca-cdn.eporner.com/thumbs/static4/1/19/191/19135974/3_240.jpg","Eporner 96:27","eporner|new"],["https://www.eporner.com/video-3HsfmPnHoYX/hotwife-caught-masturbating-mfm-double-creampie-threesome/","Hotwife Caught Masturbating - Mfm Double Creampie Threesome","https://static-ca-cdn.eporner.com/thumbs/static4/1/19/194/19442653/15_240.jpg","Eporner 29:48","eporner|new"]],"group|site:pornone":[["https://pornone.com/swing/momswap-millie-morgan-erin-everheart-order-of-the-flame-erin-and-morgan/281265789/","[momswap] Millie Morgan, Erin Everheart -order Of The Flame...","https://th-eu4.pornone.com/t/89/281265789/d155.jpg","PornOne 36:57","pornone|new"],["https://pornone.com/british/skylar-snow-bbc-squirt-creampie/281311547/","Skylar Snow Bbc Squirt Creampie","https://th-eu4.pornone.com/t/47/281311547/d156.jpg","PornOne 27:33","pornone|new"],["https://pornone.com/sensual/mom-is-in-control/280243181/","Mom Is In Control","https://th-eu4.pornone.com/t/81/280243181/b161.jpg","PornOne 45:46","pornone|new"],["https://pornone.com/babysitter/wow-girls-tatted-up-blondie-emily-cutie-p/280504335/","Wow Girls - Tatted Up Blondie - Emily Cutie - 720p","https://th-eu4.pornone.com/t/35/280504335/b165.jpg","PornOne 42:36","pornone|new"],["https://pornone.com/ebony/carmen-hayes-is-back/278179813/","Carmen Hayes Is Back","https://th-eu4.pornone.com/t/13/278179813/b48.jpg","PornOne 19:50","pornone|new"],["https://pornone.com/australian/charlie-forde-my-cheating-stepmom-missax/281225105/","Charlie Forde | My Cheating Stepmom | Missax","https://th-eu4.pornone.com/t/5/281225105/b162.jpg","PornOne 39:46","pornone|new"],["https://pornone.com/cheating/big-booty-latina-cheats-on-her-boyfriend-in-the-woods-he-thinks-she-s/281324649/","Big Booty Latina Cheats On Her Boyfriend In The Woods... He...","https://th-eu4.pornone.com/t/49/281324649/b160.jpg","PornOne 10:12","pornone|new"],["https://pornone.com/student/piano-teacher-rachel-steele-s-unconventional-way-to-help-student-focus/281304735/","Piano Teacher Rachel Steele’s Unconventional Way To Help St...","https://th-eu4.pornone.com/t/35/281304735/b152.jpg","PornOne 11:09","pornone|new"]],"group|site:empflix":[["https://www.empflix.com/amateur-porn/fiery-lighthaired-with-enormous-boobies-and-sugary-caboose-cries-out-for-intense-hardcore-xxx/video3741523","Fiery lighthaired with enormous boobies and sugary caboose cries out for intense hardcore XXX","https://cdnl.empflix.com/thumb/a16:8q80w356r/219/37/41/3741523/27.jpg","EmpFlix 10:51","empflix|new"],["https://www.empflix.com/amateur-porn/deep-ass-drilling-hot-cougar-who-wants-to-experiment/video3741475","Deep ass drilling hot cougar who wants to experiment","https://img.empflix.com/a16:8q80w356r/179/37/41/3741475/thumbs/28.jpg","EmpFlix 06:04","empflix|new"],["https://www.empflix.com/amateur-porn/knock-knock-is-there-a-big-black-cock-i-can-suck-off-n-fuck/video3754667","Knock knock is there a big black cock I can suck off n fuck","https://img.empflix.com/a16:8q80w356r/181/37/54/3754667/thumbs/24.jpg","EmpFlix 06:20","empflix|new"],["https://www.empflix.com/amateur-porn/rickysroom-natural-big-tits-compilation-violet-vs-indica-vs-kendra/video3755301","RICKYSROOM Natural Big Tits Compilation - Violet VS Indica VS Kendra","https://cdnl.empflix.com/thumb/a16:8q80w356r/219/37/55/3755301/28.jpg","EmpFlix 35:44","empflix|new"],["https://www.empflix.com/amateur-porn/i-fuck-my-landlord-for-a-free-stay/video3755530","I fuck my landlord for a free stay","https://cdnl.empflix.com/thumb/a16:8q80w356r/220/37/55/3755530/21.jpg","EmpFlix 03:02","empflix|new"],["https://www.empflix.com/amateur-porn/she-helps-him-get-over-his-bride-by-letting-him-fuck-her-ass/video3756013","She helps him get over his bride by letting him fuck her ass","https://cdnl.empflix.com/thumb/a16:8q80w356r/220/37/56/3756013/13.jpg","EmpFlix 08:14","empflix|new"],["https://www.empflix.com/amateur-porn/cheating-wife-stacy-cuckolds-husband/video3755934","Cheating Wife Stacy Cuckolds Husband","https://img.empflix.com/a16:8q80w356r/179/37/55/3755934/thumbs/14.jpg","EmpFlix 05:13","empflix|new"],["https://www.empflix.com/amateur-porn/classy-hot-blonde-natalia-starr-pleases-lyra-laws-lesbian-needs/video3756315","Classy hot blonde Natalia Starr pleases Lyra Laws lesbian needs","https://cdnl.empflix.com/thumb/a16:8q80w356r/219/37/56/3756315/18.jpg","EmpFlix 06:15","empflix|new"]],"group|site:sunporno":[["https://www.sunporno.com/v/3159/horny-egyptian-fucker-drills-cock-hungry-whore-hard-and-fast/","Horny Egyptian fucker drills cock hungry whore hard and fast","https://acdn.sunporno.com/contents/videos_screenshots/3000/3159/320x180/2.jpg","SunPorno 26:42","sunporno|new"],["https://www.sunporno.com/v/79173/lena-the-plug-round-2-jason-luv/","Lena The Plug Round - Jason Luv","https://acdn.sunporno.com/contents/videos_screenshots/79000/79173/320x180/3.jpg","SunPorno 23:38","sunporno|new"],["https://www.sunporno.com/v/40602/bbc-cuckold-real-wife-fully-painful/","Bbc Cuckold Real Wife Fully Painful","https://acdn.sunporno.com/contents/videos_screenshots/40000/40602/320x180/1.jpg","SunPorno 28:37","sunporno|new"],["https://www.sunporno.com/v/91102/lill-kristin-from-estonia-xxlarge-ass-asiaafrica-arabian-desires-asia-blondi/","Lill Kristin From Estonia XXLarge Ass Arabian Desires - Asia","https://acdn.sunporno.com/contents/videos_screenshots/91000/91102/320x180/1.jpg","SunPorno 27:23","sunporno|new"],["https://www.sunporno.com/v/25742/erotic-norwegian-en-affaere-aka-an-affair-2018-full/","Erotic Norwegian En affaere aka An Affair","https://acdn.sunporno.com/contents/videos_screenshots/25000/25742/320x180/4.jpg","SunPorno 1:31:45","sunporno|new"],["https://www.sunporno.com/v/50856/lillian-phillips-bonnie-blue-25-student-fresher-gangbang-onlyfans-video-lily-phillips/","Lillian Phillips Bonnie Blue 25 Student Fresher Gangbang Onl","https://acdn.sunporno.com/contents/videos_screenshots/50000/50856/320x180/1.jpg","SunPorno 48:55","sunporno|new"],["https://www.sunporno.com/v/49952/he-didn-t-let-me-study-to-fuck-and-cum-in-my-ass-complete-in-sheer-and-red/","He didn't let me study to fuck and cum in my ass!","https://acdn.sunporno.com/contents/videos_screenshots/49000/49952/320x180/2.jpg","SunPorno 11:39","sunporno|new"],["https://www.sunporno.com/v/10868/mother-and-sons-unexpected-sleepover/","Mother and Sons Unexpected Sleepover","https://acdn.sunporno.com/contents/videos_screenshots/10000/10868/320x180/1.jpg","SunPorno 23:14","sunporno|new"]],"group|site:rule34":[["https://rule34video.com/video/4803995/amd-s2-vol-3-part-4-trailer/","AMD S2 Vol 3 Part 4 Trailer","https://rule34video.com/contents/videos_screenshots/4803000/4803995/336x189/3.jpg","Rule34Video 3:15","rule34|new"],["https://rule34video.com/video/4803854/danica-x-mob-video-sex-genshin-impact-ntr/","Danica x Mob video sex (Genshin impact) NTR","https://rule34video.com/contents/videos_screenshots/4803000/4803854/336x189/7.jpg","Rule34Video 5:38","rule34|new"],["https://rule34video.com/video/4803818/church-secrets-nuns-share-a-cock/","Church Secrets: Nuns Share a Cock","https://rule34video.com/contents/videos_screenshots/4803000/4803818/336x189/1.jpg","Rule34Video 2:19","rule34|new"],["https://rule34video.com/video/4803803/ghoul-repairs-sexbot-then-destroys-her-pussy/","Ghoul Repairs Sexbot Then Destroys Her Pussy","https://rule34video.com/contents/videos_screenshots/4803000/4803803/336x189/1.jpg","Rule34Video 3:02","rule34|new"],["https://rule34video.com/video/4803800/the-orc-s-bargain-amazon-takes-huge-green-cock/","The Orc’s Bargain - Amazon Takes Huge Green Cock","https://rule34video.com/contents/videos_screenshots/4803000/4803800/336x189/1.jpg","Rule34Video 3:09","rule34|new"],["https://rule34video.com/video/4803017/tsaritsa-s-intimate-attempt/","Tsaritsa's Intimate Attempt","https://rule34video.com/contents/videos_screenshots/4803000/4803017/336x189/10.jpg","Rule34Video 28:13","rule34|new"],["https://rule34video.com/video/4802762/lucy-s-birthday-gift/","Lucy's Birthday Gift","https://rule34video.com/contents/videos_screenshots/4802000/4802762/336x189/6.jpg","Rule34Video 4:23","rule34|new"],["https://rule34video.com/video/4802603/preview-cut-melina-event-in-elden-ring/","[Preview] Cut Melina Event In Elden Ring.","https://rule34video.com/contents/videos_screenshots/4802000/4802603/336x189/1.jpg","Rule34Video 2:24","rule34|new"]],"group|site:cb":[["cb|jennycutey","jennycutey · zoom pussy [768 tokens left] Lovense free zone!","https://thumb.live.mmcdn.com/ri/jennycutey.jpg?1798387650","Chaturbate直播 51805人","cb|all"],["cb|dreamyylilah","dreamyylilah · Sunday Funday 💋 // GOAL: Topless [176 tokens ","https://thumb.live.mmcdn.com/ri/dreamyylilah.jpg?1798387650","Chaturbate直播 42257人","cb|all"],["cb|gamebelka","gamebelka · Ticket Show: Hot sex + Cum on face - Tip 125tk t","https://thumb.live.mmcdn.com/ri/gamebelka.jpg?1798387650","Chaturbate直播 38149人","cb|all"],["cb|honeyyykate","honeyyykate · Goal: LOTS OF SQUIRTING 🥵💦 [447 tokens left] #","https://thumb.live.mmcdn.com/ri/honeyyykate.jpg?1798387650","Chaturbate直播 48172人","cb|all"],["cb|telladreamer_","telladreamer_ · Goal:  Pinch and tease my hard nipples 😛 Hi!","https://thumb.live.mmcdn.com/ri/telladreamer_.jpg?1798387650","Chaturbate直播 12336人","cb|all"],["cb|ronny_ponny","ronny_ponny · Lets cum! 50 tkn 15 sec Ultra high | - Goal: W","https://thumb.live.mmcdn.com/ri/ronny_ponny.jpg?1798387650","Chaturbate直播 12380人","cb|all"],["cb|myliss","myliss · Xo-xo-xo Santa's favorite 🎅✨🎁 // Goal: Doggy tease ","https://thumb.live.mmcdn.com/ri/myliss.jpg?1798387650","Chaturbate直播 6170人","cb|all"],["cb|xwithy","xwithy · shhhh, —Francy  here, I'm alone with my STEPSON, an","https://thumb.live.mmcdn.com/ri/xwithy.jpg?1798387650","Chaturbate直播 1252人","cb|all"]],"group|site:sc":[["sc|283084638","Xybb8888","https://static-proxy.strpst.com/previews/a/6/b/a6b9bd17665988f465f6bf3992116ea4-thumb-small","Stripchat直播 ","sc|all"],["sc|259766185","cookie522","https://static-proxy.strpst.com/previews/e/2/1/e2165d9a52fb1520df5fb81903da0d7f-thumb-small","Stripchat直播 ","sc|all"],["sc|295059479","QUEEN-OF-LOVE777","https://static-proxy.strpst.com/previews/5/2/2/522e2fdc6b3ba4820350041237e2d739-thumb-small","Stripchat直播 ","sc|all"],["sc|234477079","youyo333","https://static-proxy.strpst.com/previews/3/1/4/31438993819f8e2ce769d0e204015c60-thumb-small","Stripchat直播 ","sc|all"],["sc|279422808","duoduo_ccc","https://static-proxy.strpst.com/previews/5/4/e/54edc5afe68b7cba37498acaf1cab6dc-thumb-small","Stripchat直播 ","sc|all"],["sc|183109572","Caicai-a","https://static-proxy.strpst.com/previews/b/7/2/b726ddf29a47cff2e78538391059d340-thumb-small","Stripchat直播 ","sc|all"],["sc|222064808","xiaowan_xx","https://static-proxy.strpst.com/previews/a/7/4/a74cceb4082c8d7d70bda0ec539a691a-thumb-small","Stripchat直播 ","sc|all"],["sc|257781089","_Thichdit_","https://static-proxy.strpst.com/previews/f/c/8/fc88990fe90fa137167e97c704aa7687-thumb-small","Stripchat直播 ","sc|all"]]},"home":[["https://teenxy.com/videos/27651/wowgirls-nikia-a-girl-with-an-amazing-body-stuns-a-guy/","WOWGIRLS Nikia amazing body","https://icdn05.teenxy.com/47973/2398621_1.webp","TEENXY 12:46","nikia|recommend"],["https://www.porntrex.com/video/1911532/nikia-has-a-rough-anal-dp-session","Nikia Has A Rough Anal & DP","https://ptx.cdntrex.com/contents/videos_screenshots/1911000/1911532/300x168/5.jpg?v=3","Porntrex 60:10","nikia|recommend"],["https://teenxy.com/videos/16443/wowgirls-very-cute-russian-model-nikia-talking-about-her-life-ans-playing-with-her-pussy/","WOWGIRLS Nikia talking life","https://icdn04.teenxy.com/16000/16443/preview_360p.mp4.jpg","TEENXY 15:39","nikia|recommend"],["https://teenxy.com/videos/14599/wowgirls-hottest-gifted-with-a-beautiful-body-stunning-nikia-also-highly-skilled-in-sex/","WOWGIRLS Nikia gifted body","https://icdn04.teenxy.com/14000/14599/preview_360p.mp4.jpg","TEENXY 16:26","nikia|recommend"],["https://teenxy.com/videos/12302/wowgirls-beautiful-russian-blonde-nikia-luring-her-tutor-into-a-great-hardcore-action/","WOWGIRLS Nikia blonde tutor","https://icdn04.teenxy.com/12000/12302/preview_360p.mp4.jpg","TEENXY 16:05","nikia|recommend"],["https://teenxy.com/videos/11470/wowgirls-beautiful-petite-girl-nikia-getting-fucked-in-different-positions/","WOWGIRLS Nikia petite girl","https://icdn04.teenxy.com/11000/11470/preview_360p.mp4.jpg","TEENXY 15:54","nikia|recommend"],["https://teenxy.com/videos/11506/wowgirls-beautiful-girl-nikia-getting-her-pussy-licked-by-her-boyfriend-and-then-fucked-by-him/","WOWGIRLS Nikia beautiful girl","https://icdn04.teenxy.com/11000/11506/preview_360p.mp4.jpg","TEENXY 15:36","nikia|recommend"],["https://teenxy.com/videos/11491/wowgirls-hottest-nikia-a-hottie-with-a-perfect-body-spoiling-the-lucky-boy-with-real-lust/","WOWGIRLS HOTTEST Nikia hottie","https://icdn04.teenxy.com/11000/11491/preview_360p.mp4.jpg","TEENXY 12:27","nikia|recommend"],["https://teenxy.com/videos/8430/wowgirls-nikia-answers-some-straight-questions-and-showing-off-her-perfect-body/","WOWGIRLS Nikia answers","https://icdn04.teenxy.com/8000/8430/preview_360p.mp4.jpg","TEENXY 12:31","nikia|recommend"],["https://teenxy.com/videos/1038/beautiful-girl-nikia-gets-a-full-body-massage-and-then-fucked-in-the-ass/","Beautiful Nikia massage","https://icdn04.teenxy.com/1000/1038/preview_360p.mp4.jpg","TEENXY 16:32","nikia|recommend"]]},"merge":{"teenxy|search/chinese%20beautiful":["chinese beautiful","chinese babe","chinese girl","chinese cutie","chinese amateur","chinese beauty"],"teenxy|search/japanese%20beautiful":["japanese beautiful","japanese babe","japanese beauty","japanese girl","japanese model","japanese amateur"],"teenxy|search/thai%20beautiful":["thai beautiful","thai babe","thai beauty","thai girl","may thai","thai amateur"],"teenxy|search/russian%20beautiful":["russian beautiful","russian babe","russian beauty","russian girl","russian model"],"teenxy|search/ukrainian%20beautiful":["ukrainian beautiful","ukrainian babe","ukrainian beauty","ukrainian girl","ukrainian model","ukrainian amateur"],"teenxy|search/czech%20beautiful":["czech beautiful","czech babe","czech beauty","czech girl","czech model","czech amateur"],"teenxy|search/british%20beautiful":["british beautiful","british babe","british beauty","british girl","british amateur"],"teenxy|search/french%20beautiful":["french beautiful","french babe","french beauty","french girl","french model","french amateur"],"teenxy|search/italian%20beautiful":["italian beautiful","italian babe","italian beauty","italian girl","italian model","italian amateur"],"teenxy|search/latina%20beautiful":["latina beautiful","latina babe","latina beauty","latina girl","latina model","latina amateur"],"teenxy|search/european%20beautiful":["european beautiful","european babe","european beauty","european girl","european model","european amateur"],"teenxy|search/vietnamese":["vietnamese","vietnam"],"teenxy|search/filipina":["filipina","philippines","filipina babe"],"teenxy|search/sri%20lankan":["sri lankan","sri lankan girl","sri lankan babe"],"teenxy|search/kazakh":["kazakh","kazakh girl","kazakh babe"],"teenxy|search/belarusian":["belarusian","belarusian girl","belarusian babe"],"teenxy|search/slovak":["slovak","slovak girl","slovak babe"],"teenxy|search/turkish":["turkish","turk","turkish girl"],"teenxy|search/danish":["danish","danish girl","danish babe"],"teenxy|search/afghan":["afghan","afghan girl","afghan babe"],"teenxy|search/australian":["australian","australia","australian babe"],"teenxy|search/swedish":["swedish","swedish babe","swedish girl"],"teenxy|search/irish":["irish","irish babe","irish girl"],"teenxy|search/cuban":["cuban","cuban babe","cuban girl"],"teenxy|search/dutch":["dutch","amsterdam","dutch girl"],"teenxy|search/venezuelan":["venezuelan","venezuelan babe","venezuelan girl"],"teenxy|search/puerto%20rican":["puerto rican","puerto rican babe","puerto rican girl"],"teenxy|search/south%20african":["south african","south african babe","south african girl"],"teenxy|search/mexican":["mexican","mexico","mexican babe"],"teenxy|search/colombian":["colombian","colombia","colombian babe"],"teenxy|search/arab":["arab","arabic","muslim","arab babe"],"teenxy|search/african":["african","africa","african babe"],"teenxy|search/european":["european","europe","european babe"],"teenxy|search/hungarian":["hungarian","hungarian babe","hungarian girl"],"teenxy|search/romanian":["romanian","romanian babe","romanian girl"],"teenxy|search/canadian":["canadian","canadian babe","canadian girl"],"teenxy|search/argentina":["argentina","argentina babe","argentinian"],"teenxy|search/korean":["korean","korean babe","korean girl","korea"]},"cold":{"teenxy|search/thai":["thai","thai|thailand|[\\u0e00-\\u0e7f]"],"teenxy|search/vietnamese":["vietnamese","vietnam"],"teenxy|search/filipina":["filipina","filipin|philippine"],"teenxy|search/sri%20lankan":["sri lankan","sri lank"],"teenxy|search/kazakh":["kazakh","kazakh"],"teenxy|search/belarusian":["belarusian","belarus"],"teenxy|search/slovak":["slovak","slovak"],"teenxy|search/turkish":["turkish","turkish|\\\\bturk\\\\b"],"teenxy|search/dutch":["dutch","dutch|netherlands|holland"],"teenxy|search/swedish":["swedish","swed"],"teenxy|search/danish":["danish","danish|denmark"],"teenxy|search/irish":["irish","irish|ireland"],"teenxy|search/mexican":["mexican","mexican|mexico"],"teenxy|search/venezuelan":["venezuelan","venezuel"],"teenxy|search/cuban":["cuban","cuban|\\\\bcuba\\\\b"],"teenxy|search/puerto%20rican":["puerto rican","puerto ric"],"teenxy|search/australian":["australian","australia"],"teenxy|search/south%20african":["south african","south africa"],"teenxy|search/afghan":["afghan","afghan"]},"teenxyCountry":{"teenxy|search/chinese%20beautiful":"chinese|china","teenxy|search/japanese%20beautiful":"japanese|japan","teenxy|search/thai%20beautiful":"thai|thailand","teenxy|search/russian%20beautiful":"russian|russia","teenxy|search/ukrainian%20beautiful":"ukrainian|ukraine","teenxy|search/czech%20beautiful":"czech","teenxy|search/british%20beautiful":"british|britain","teenxy|search/french%20beautiful":"french|france","teenxy|search/italian%20beautiful":"italian|italy","teenxy|search/latina%20beautiful":"latina|latino","teenxy|search/european%20beautiful":"european|europe","teenxy|search/chinese":"chinese|china","teenxy|search/thai":"thai|thailand","teenxy|search/korean":"korean|korea","teenxy|search/vietnamese":"vietnamese|vietnam","teenxy|search/filipina":"filipina|filipino|philippines","teenxy|search/sri%20lankan":"sri\\s?lankan|sri\\s?lanka","teenxy|search/kazakh":"kazakh","teenxy|search/ukrainian":"ukrainian|ukraine","teenxy|search/belarusian":"belarusian|belarus","teenxy|search/slovak":"slovak","teenxy|search/hungarian":"hungarian|hungary","teenxy|search/romanian":"romanian|romania","teenxy|search/turkish":"turkish|turkey|\\bturk\\b","teenxy|search/french":"french|france","teenxy|search/german":"german|germany","teenxy|search/italian":"italian|italy","teenxy|search/spanish":"spanish|spain","teenxy|search/dutch":"dutch|netherlands|holland|amsterdam","teenxy|search/swedish":"swedish|sweden","teenxy|search/danish":"danish|denmark","teenxy|search/irish":"irish|ireland","teenxy|search/canadian":"canadian|canada","teenxy|search/mexican":"mexican|mexico","teenxy|search/argentina":"argentina|argentinian","teenxy|search/colombian":"colombian|colombia","teenxy|search/venezuelan":"venezuelan|venezuela","teenxy|search/cuban":"cuban|cuba","teenxy|search/puerto%20rican":"puerto\\s?rican|puerto\\s?rico","teenxy|search/australian":"australian|australia","teenxy|search/south%20african":"south[\\s-]african|south\\s?africa","teenxy|search/afghan":"afghan","teenxy|search/arab":"arab|muslim","teenxy|search/african":"african|africa","teenxy|search/european":"european|europe"},"xvCountry":{"korean girl":"korean|korea|[가-힯]","japanese":"japanese|japan|jav|[぀-ヿ]","thai":"thai|thailand|[฀-๿]","vietnamese":"vietnamese|vietnam","indian girl":"indian|india|hindi|desi","taiwanese girl":"taiwan|台湾|台灣","hong kong girl":"hong\\s?kong|香港"},"scMirrors":["https://xlivesex.com","https://zh.xlivesex.com","https://zh.stripchats.io","https://stripchats.io","https://zh.stripol.com","https://stripchat.global","https://stripchat.cam","https://stripchat.com"],"scKeyMap":{"Zokee2OhPh9kugh4":"Quean4cai9boJa5a","Zeechoej4aleeshi":"ubahjae7goPoodi6","Ook7quaiNgiyuhai":"EQueeGh2kaewa3ch","Fq6m2TO2ZeBkRPm9":"xb6di1NF9EFXHUwb","GrRncsoByZmsiT6L":"NigHYyOD9l4rvAEb","1Dzcc6OjP73LKbtI":"Y64UVwX5RrIWnOLp","N2oLovTIXb0o28Uj":"ABE7Sj8jh3oPM2ae","NTK9aqcLmNFMWrpQ":"tOcYOap4Ty1l9Jzb","7uUnbD0jMCB9GH32":"lzCQ6QBTnLpB0zMF","Ohi7eTRBpkAuML0l":"kExe29N2sLFrHGqu","OLzu7QlySkG2fVRn":"CsovScFH9VirSJ4Z"},"tube":{"youporn":["YouPorn","https://www.youporn.com"],"redtube":["RedTube","https://www.redtube.com"],"tube8":["Tube8","https://www.tube8.com"],"thumbzilla":["Thumbzilla","https://www.thumbzilla.com"],"eporner":["Eporner","https://www.eporner.com"],"pornone":["PornOne","https://pornone.com"],"xhamster":["xHamster","https://xhamster.com"],"sunporno":["SunPorno","https://www.sunporno.com"],"empflix":["EmpFlix","https://www.empflix.com"],"pornzog":["PornZog","https://pornzog.com"],"rule34":["Rule34Video","https://rule34video.com"],"elitebabes":["EliteBabes","https://www.elitebabes.com"]}};
const HOST = 'https://teenxy.com';
const UA = 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1';
const DUA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36';
const BLOCK_WORDS = ['teen','school','college','18 year','18-year','young girl','little girl'];
let PORT = 9988;
const cache = new Map(); // key -> [ts, val]
function cacheGet(k, ttl){ const h=cache.get(k); if(h && Date.now()-h[0] < ttl*1000) return h[1]; return undefined; }
function cachePut(k,v){ if(cache.size>3000){ let i=0; for(const key of cache.keys()){ cache.delete(key); if(++i>500) break; } } cache.set(k,[Date.now(),v]); }
function clean(s){ return String(s||'').replace(/<[^>]+>/g,'').replace(/&amp;/g,'&').replace(/&quot;/g,'"').replace(/&#0?39;/g,"'").replace(/&lt;/g,'<').replace(/&gt;/g,'>').replace(/&nbsp;/g,' ').replace(/&#(\d+);/g,(m,n)=>String.fromCharCode(+n)).trim(); }
function blocked(t){ const l=String(t||'').toLowerCase(); return BLOCK_WORDS.some(w=>l.includes(w)); }
function quote(s){ return encodeURIComponent(String(s==null?'':s)); }
function b64e(s){ return Buffer.from(String(s),'utf8').toString('base64'); }
function b64d(s){ try{ return Buffer.from(String(s||''),'base64').toString('utf8'); }catch(e){ return ''; } }
function sleep(ms){ return new Promise(r=>setTimeout(r,ms)); }
function durSec(rem){ const r=String(rem||''); let m=r.match(/(\d+)\s*sec\b/i); if(m) return +m[1];
  m=r.match(/(\d+)\s*min\b/i); if(m) return +m[1]*60;
  m=r.match(/(\d+):(\d{2})(?::(\d{2}))?\s*$/); if(m) return m[3]? (+m[1]*3600+ +m[2]*60+ +m[3]) : (+m[1]*60+ +m[2]);
  return null; }
function isShort(v,tid){ tid=String(tid||''); const rem=v.vod_remarks||'';
  if(tid.startsWith('cb|')||tid.startsWith('sc|')||rem.includes('直播')) return false;
  const sec=durSec(rem); if(sec==null) return false;
  if(sec<=120) return true;
  if(!(sec>=478&&sec<=482)) return false;
  const vid=String(v.vod_id||'');
  return /^(hclips|upornia|hdzog|empflix|pornzog|porndig|txxx|teenxy|nikia|sexvid)\|/.test(tid)
    || ['hclips.com','upornia.com','hdzog.com','empflix.com','pornzog.com','porndig.com','txxx.com','teenxy.com','sexvid.xxx'].some(h=>vid.includes(h)); }
// ---- HTTP ----
const jars = new Map(); let jarSeq=0;
function newJar(){ const id='j'+(++jarSeq); jars.set(id,new Map()); if(jars.size>60){ const k=jars.keys().next().value; jars.delete(k);} return id; }
function reqRaw(url,opt,redirects){
  opt=opt||{}; redirects=redirects||0;
  return new Promise(resolve0=>{
    let settled=false;
    const resolve=v=>{ if(!settled){ settled=true; resolve0(v); } };
    let u; try{ u=new URL(url); }catch(e){ return resolve({text:'',buffer:Buffer.alloc(0),url,status:0,headers:{}}); }
    const watchdog=setTimeout(()=>resolve({text:'',buffer:Buffer.alloc(0),url,status:0,headers:{}}),((opt.timeout||4)+2.5)*1000);
    if(watchdog.unref) watchdog.unref();
    const resolveW=v=>{ clearTimeout(watchdog); resolve(v); };
    const jarId = opt.jar||'main'; if(!jars.has(jarId)) jars.set(jarId,new Map());
    const jar=jars.get(jarId);
    const headers=Object.assign({'User-Agent':opt.ua||UA,'Accept-Language':'en-US,en;q=0.9,zh-CN;q=0.8','Accept':'text/html,application/xhtml+xml,application/json,*/*;q=0.8','Accept-Encoding':'gzip, deflate','Connection':'keep-alive'},opt.headers||{});
    if(opt.referer) headers['Referer']=opt.referer;
    const ck=[...jar.entries()].map(([k,v])=>k+'='+v).join('; ');
    if(ck && !headers['Cookie']) headers['Cookie']=ck;
    let body=null;
    if(opt.data!=null){
      if(typeof opt.data==='string'){ body=Buffer.from(opt.data); }
      else if(opt.json){ body=Buffer.from(JSON.stringify(opt.data)); headers['Content-Type']=headers['Content-Type']||'application/json'; }
      else { body=Buffer.from(Object.entries(opt.data).map(([k,v])=>encodeURIComponent(k)+'='+encodeURIComponent(v)).join('&')); headers['Content-Type']=headers['Content-Type']||'application/x-www-form-urlencoded'; }
      headers['Content-Length']=body.length;
    }
    const lib = u.protocol==='http:'?http:https;
    const timeout=(opt.timeout||4)*1000;
    const reqOpts={hostname:u.hostname,port:u.port||(u.protocol==='http:'?80:443),path:u.pathname+u.search,method:opt.method||(body?'POST':'GET'),headers,timeout,rejectUnauthorized:false};
    const proxyEnv=(typeof process!=='undefined'&&process.env&&(process.env.https_proxy||process.env.HTTPS_PROXY||process.env.http_proxy||process.env.HTTP_PROXY))||'';
    if(proxyEnv){
      try{
        const pu=new URL(proxyEnv);
        const auth=pu.username?('Proxy-Authorization: Basic '+Buffer.from(decodeURIComponent(pu.username)+':'+decodeURIComponent(pu.password||'')).toString('base64')+'\r\n'):'';
        if(u.protocol==='http:'){
          reqOpts.hostname=pu.hostname; reqOpts.port=+pu.port||3128; reqOpts.path=u.toString();
          if(pu.username) headers['Proxy-Authorization']='Basic '+Buffer.from(decodeURIComponent(pu.username)+':'+decodeURIComponent(pu.password||'')).toString('base64');
        } else {
          reqOpts.agent=globalThis.__baoyuAgent||(globalThis.__baoyuAgent=new https.Agent({keepAlive:true,maxSockets:8}));  // tv165猫源:连接复用同出口IP,KVS令牌绑IP防403
          reqOpts.agent.createConnection=(o,cb)=>{
            let done=false;
            const sock=require('node:net').connect(+pu.port||3128,pu.hostname,()=>{
              sock.write('CONNECT '+u.hostname+':'+(u.port||443)+' HTTP/1.1\r\nHost: '+u.hostname+':'+(u.port||443)+'\r\n'+auth+'\r\n');
            });
            let buf=Buffer.alloc(0);
            sock.on('data',d=>{ if(done) return; buf=Buffer.concat([buf,d]);
              const idx=buf.indexOf('\r\n\r\n'); if(idx<0) return;
              done=true; sock.setTimeout(0);
              if(!/^HTTP\/1\.[01] 200/.test(buf.slice(0,idx).toString())){ sock.destroy(); return cb(new Error('proxy fail')); }
              sock.removeAllListeners('data'); sock.pause();
              const rest=buf.slice(idx+4); if(rest.length) sock.unshift(rest);
              const ts=require('node:tls').connect({socket:sock,servername:u.hostname,rejectUnauthorized:false},()=>cb(null,ts));
              ts.on('error',cb);
              sock.resume();
            });
            sock.on('error',e=>{ if(!done){ done=true; cb(e); } });
            sock.setTimeout(timeout,()=>{ sock.destroy(); if(!done){ done=true; cb(new Error('proxy timeout')); } });
          };
        }
      }catch(e){}
    }
    const rq=lib.request(reqOpts,res=>{
      const sc=res.headers['set-cookie'];
      if(sc) for(const c of sc){ const p=c.split(';')[0]; const i=p.indexOf('='); if(i>0) jar.set(p.slice(0,i).trim(),p.slice(i+1).trim()); }
      if(opt.redirect==='manual' || !(res.statusCode>=300&&res.statusCode<400&&res.headers.location) || redirects>=6){
        const chunks=[]; let total=0;
        res.on('data',d=>{ chunks.push(d); total+=d.length; if(total>8000000){ rq.destroy(); } });
        res.on('end',()=>{
          let buf=Buffer.concat(chunks);
          const enc=String(res.headers['content-encoding']||'');
          try{ if(enc.includes('gzip')) buf=require('zlib').gunzipSync(buf); else if(enc.includes('deflate')) buf=require('zlib').inflateSync(buf); else if(enc.includes('br')) buf=require('zlib').brotliDecompressSync(buf); }catch(e){}
          if(process.env.BAOYU_DEBUG) console.log('REQ done',url,res.statusCode,buf.length);
          resolveW({text:buf.toString('utf8'),buffer:buf,url,status:res.statusCode,headers:res.headers});
        });
        res.on('error',()=>resolveW({text:'',buffer:Buffer.alloc(0),url,status:res.statusCode||0,headers:res.headers}));
        res.on('aborted',()=>resolveW({text:'',buffer:Buffer.alloc(0),url,status:res.statusCode||0,headers:res.headers}));
        if(opt.head){ res.resume(); }
      } else {
        res.resume();
        const loc=new URL(res.headers.location,u).toString();
        resolve(reqRaw(loc,Object.assign({},opt,{method:'GET',data:null}),redirects+1));
      }
    });
    rq.on('timeout',()=>{ if(process.env.BAOYU_DEBUG) console.log('REQ timeout',url); rq.destroy(new Error('timeout')); });
    rq.on('error',e=>{ if(process.env.BAOYU_DEBUG) console.log('REQ error',url,e&&e.message); resolveW({text:'',buffer:Buffer.alloc(0),url,status:0,headers:{}}); });
    if(body) rq.write(body);
    rq.end();
  });
}
async function fetchFull(url,referer,opt){
  opt=opt||{};
  const r=await reqRaw(url,Object.assign({},opt,{referer:referer||opt.referer,jar:opt.newSession?newJar():(opt.jar||'main')}));
  return r;
}
async function fetchText(url,referer,opt){
  opt=opt||{};
  const nocache = opt.data!=null || url.includes('.m3u8') || url.includes('roomlist') || url.includes('get_edge') || url.includes('doppiocdn');
  const fk='fetch|'+url;
  if(!nocache){ const hit=cacheGet(fk,600); if(hit && (!opt.marker||hit.includes(opt.marker)) && hit.length>=(opt.minlen||0)) return hit; }
  let text='';
  const tries=Math.max(1,opt.tries||1);
  for(let i=0;i<tries;i++){
    const r=await fetchFull(url,referer,Object.assign({},opt,{newSession:i>0}));
    text=r.text||'';
    if(text && (!opt.marker||text.includes(opt.marker)) && text.length>=(opt.minlen||0)){
      const small=text.length<30000 && /^\s*(<!doctype|<html)/i.test(text);
      if(!nocache && text.length>2000 && !small) cachePut(fk,text);
      return text;
    }
  }
  return text;
}
async function fetchRace(url,referer,opt){
  opt=opt||{}; const n=opt.n||3, timeout=opt.timeout||4;
  const fk='fetch|'+url;
  const hit=cacheGet(fk,600);
  if(hit && (!opt.marker||hit.includes(opt.marker)) && hit.length>=(opt.minlen||0)) return hit;
  let best='';
  const jobs=[];
  for(let i=0;i<n;i++) jobs.push(fetchFull(url,referer,Object.assign({},opt,{timeout,newSession:i>0})).then(r=>r.text||'').catch(()=>''));
  const deadline=Date.now()+(timeout+1)*1000;
  const pending=new Set(jobs.map((p,i)=>i));
  const wrapped=jobs.map((p,i)=>p.then(t=>({i,t})));
  while(pending.size && Date.now()<deadline){
    const left=Math.max(50,deadline-Date.now());
    const r=await Promise.race([...pending].map(i=>wrapped[i]).concat([sleep(left).then(()=>null)]));
    if(!r) break;
    pending.delete(r.i);
    if(r.t.length>best.length) best=r.t;
    if(r.t && (!opt.marker||r.t.includes(opt.marker)) && r.t.length>=(opt.minlen||0)){
      if(r.t.includes('bl:40')) continue;
      if(r.t.length>2000) cachePut(fk,r.t);
      return r.t;
    }
  }
  if(best && (!opt.marker||best.includes(opt.marker))) return best;
  const t=await fetchText(url,referer,Object.assign({},opt,{timeout:Math.min(timeout,1.5),tries:1}));
  return t||best;
}
async function parallel(jobs,limit,deadlineMs,early){
  // jobs: [fn]; returns results array (undefined for unfinished)
  const out=new Array(jobs.length); let idx=0, done=0;
  const t0=Date.now();
  async function worker(){
    while(idx<jobs.length){
      if(deadlineMs && Date.now()-t0>deadlineMs) return;
      const i=idx++;
      try{ out[i]=await jobs[i](); }catch(e){ out[i]=undefined; }
      done++;
      if(early && early(out,done,Date.now()-t0)) return;
    }
  }
  const ws=[]; for(let i=0;i<Math.min(limit||8,jobs.length);i++) ws.push(worker());
  if(deadlineMs) await Promise.race([Promise.all(ws),sleep(deadlineMs+500)]);
  else await Promise.all(ws);
  return out;
}
// ---- 海报 ----
const titleCache=new Map(), picIdCache=new Map();
function shrinkPicOnce(url){
  let u=String(url||'').trim();
  if(u.startsWith('//')) u='https:'+u;
  if(u.includes('pornone.com')) return u.replace(/\/d(\d+\.jpg)(\?|$)/,'/b$1$2');
  if(u.includes('@Referer=')) u=u.split('@Referer=')[0];
  if(u.includes('externulls.com')) return u.replace(/size=\d+x\d+/,'size=800x450');
  if(u.includes('empflix')) return u.replace(/q\d+w\d+r/,'q85w800r');
  if(u.includes('eporner.com') && /_\d+\.(jpg|webp)$/.test(u)) return u.replace(/_\d+\.(jpg|webp)$/,'_360.jpg');
  if(u.includes('thumb.live.mmcdn.com/ri/')) return u.replace('/ri/','/riw/');
  if(u.includes('-thumb-small')) return u.replace('-thumb-small','-thumb-big');
  if(u.includes('teenxy.com') && u.endsWith('_1.webp')) return u.slice(0,-5)+'.jpg';
  if(u.includes('elitebabes.com') && u.includes('_masonry_')) return u.replace(/_masonry_\d+/,'_masonry_800');
  if(u.includes('sexvid.xxx')||u.includes('zbporn.com')) return u;
  const m=u.match(/^(https?:\/\/[^/]+\/contents\/videos_screenshots\/\d+\/\d+)\/(?:preview|\d{3,4}x\d{3,4}\/\d+)\.jpg/);
  if(m) return m[1]+'/preview.jpg';
  return u;
}
function proxyUrl(type,raw,extra){
  return 'http://127.0.0.1:'+PORT+'/spider/baoyu/3/proxy/'+type+'?u='+encodeURIComponent(b64e(raw))+(extra||'');
}
function picOut(raw,isImg){
  if(!raw) return '';
  // 预置里爱交图是旧py代理地址,解出原图
  if(raw.includes('127.0.0.1') && raw.includes('url=')){
    try{ const q=new URL(raw).searchParams; const inner=b64d(q.get('url')||''); if(inner) return proxyUrl(q.get('type')==='img'?'img':'pic',shrinkPicOnce(inner)); }catch(e){}
    return '';
  }
  const u=shrinkPicOnce(raw);
  if(!u.startsWith('http')) return u;
  return proxyUrl(isImg?'img':'pic',u);
}
const picBytes=new Map(), picInflight=new Map();
function picReferer(url){
  const map=[['pix-cdn77.',null],['tn.txxx.tube','https://txxx.com/'],['tn.upornia.com','https://upornia.com/'],['tn.hdzog.com','https://hdzog.com/'],['hctn.nv7s.com','https://hclips.com/'],['pornzog.com','https://pornzog.com/'],['teenxy.com','https://teenxy.com/'],['elitebabes.com','https://www.elitebabes.com/'],['externulls.com','https://beeg.com/'],['aijiaox','https://aijiaox.com/'],['xvideos-cdn','https://www.xvideos.com/'],['xnxx-cdn','https://www.xnxx.com/'],['phncdn','https://www.pornhub.com/'],['xhcdn','https://xhamster.com/'],['porntrex','https://www.porntrex.com/'],['eporner','https://www.eporner.com/'],['pornone','https://pornone.com/'],['empflix','https://www.empflix.com/'],['sunporno','https://www.sunporno.com/'],['rule34','https://rule34video.com/'],['mmcdn','https://chaturbate.com/'],['doppiocdn','https://stripchat.com/'],['ypncdn','https://www.youporn.com/'],['rdtcdn','https://www.redtube.com/'],['t8cdn','https://www.tube8.com/'],['cdntrex','https://www.porntrex.com/'],['nv7s.com','https://hclips.com/'],['strpst','https://stripchat.com/'],['javtiful.com','https://javtiful.com/'],['123av.me','https://123av.com/'],['123av.com','https://123av.com/'],['sexvid.xxx','https://www.sexvid.xxx/'],['zbporn.com','https://zbporn.com/'],['koreanpornmovie.com','https://koreanpornmovie.com/'],['porndig.com','https://www.porndig.com/']];
  for(const [h,r] of map) if(url.includes(h)){ if(r) return r; return url.includes('phncdn')?'https://www.pornhub.com/':url.includes('rdtcdn')?'https://www.redtube.com/':url.includes('t8cdn')?'https://www.tube8.com/':'https://www.youporn.com/'; }
  return null;
}
async function picFetch(url,isImg){
  const key=(isImg?'img:':'')+url;
  if(picBytes.has(key)) return picBytes.get(key);
  if(picInflight.has(key)) return picInflight.get(key);
  const p=(async()=>{
    let out=null;
    for(let t=0;t<2 && !out;t++){
      const headers={'User-Agent':t?DUA:UA,'Accept':'image/webp,image/jpeg,image/*,*/*'};
      const ref=t?null:(isImg?'https://aijiaox.com/':picReferer(url));
      if(ref) headers['Referer']=ref;
      const r=await reqRaw(url,{headers,timeout:3});
      if(r.status===404||r.status===410) break;
      let buf=r.buffer;
      if(isImg){
        try{ const dec=crypto.createDecipheriv('aes-128-cbc',Buffer.from('f5d965df75336270'),Buffer.from('97b60394abc2fbe1')); dec.setAutoPadding(false); buf=Buffer.concat([dec.update(buf.slice(0,Math.floor(buf.length/16)*16)),dec.final()]); }catch(e){ buf=Buffer.alloc(0); }
        if(buf[0]===0xff&&buf[1]===0xd8) out={status:200,type:'image/jpeg',buffer:buf};
        else if(buf.slice(0,4).toString()==='RIFF') out={status:200,type:'image/webp',buffer:buf};
      } else {
        const ct=String(r.headers['content-type']||'');
        if(r.status===200 && ct.startsWith('image/') && buf.length>500) out={status:200,type:ct.split(';')[0],buffer:buf};
      }
    }
    if(out){ if(picBytes.size>2500){ let i=0; for(const k of picBytes.keys()){ picBytes.delete(k); if(++i>500) break; } } picBytes.set(key,out); }
    picInflight.delete(key);
    return out||{status:502,type:'text/plain',buffer:Buffer.from('pic fail')};
  })();
  picInflight.set(key,p);
  return p;
}
function shrinkList(vids,waitMs){
  const out=(vids||[]).map(v=>{
    const isImg=!!v._img;
    const pic=picOut(v.vod_pic||'',isImg);
    if(v.vod_id&&pic) picIdCache.set(v.vod_id,pic);
    if(v.vod_id&&v.vod_name) titleCache.set(v.vod_id,String(v.vod_name).slice(0,80));
    return {vod_id:v.vod_id||'',vod_name:String(v.vod_name||'').slice(0,30),vod_pic:pic,vod_remarks:String(v.vod_remarks||'').slice(0,24)};
  });
  // 并行预取海报进缓存,壳子串行拿本地秒出
  const jobs=out.map(v=>{ try{ const q=new URL(v.vod_pic); return {raw:b64d(q.searchParams.get('u')||''),img:q.pathname.endsWith('/img')}; }catch(e){ return null; } }).filter(x=>x&&x.raw);
  const pre=parallel(jobs.map(j=>()=>picFetch(j.raw,j.img)),16,0);
  if(waitMs) return Promise.race([pre,sleep(waitMs)]).then(()=>out);
  return out;
}
// ---- 列表解析器 ----
function parseTeenxy(html){
  const items=[],seen=new Set(),seenPic=new Set(); const text=html||'';
  if(text.includes('404 Not Found')||text.includes('Best teens of the week')) return [];
  for(const bm of text.matchAll(/<p class="item[^"]*">([\s\S]*?)<\/p>/g)){
    const block=bm[1];
    const m=block.match(/href="(?:https:\/\/teenxy\.com)?(\/videos\/\d+\/[^"]+\/)"/);
    if(!m||seen.has(m[1])) continue; seen.add(m[1]);
    const tm=block.match(/class="title">\s*([\s\S]*?)\s*<\/span>/), am=block.match(/alt="([^"]+)"/);
    let title=clean(tm?tm[1]:(am?am[1]:''));
    if(!title) title=m[1].replace(/^\/|\/$/g,'').split('/').pop().replace(/-/g,' ');
    if(blocked(title)) continue;
    const pm=block.match(/data-src="([^"]+)"/); let pic=pm?pm[1]:'';
    const rel=pic.match(/^\/(\d+)\/(\d+)\/1$/);
    if(rel) pic='https://icdn04.teenxy.com/'+rel[1]+'/'+rel[2]+'/preview_360p.mp4.jpg';
    else if(pic.startsWith('/')) pic=HOST+pic;
    if(pic.includes('.svg')) pic='';
    if(pic&&seenPic.has(pic)) pic=''; if(pic) seenPic.add(pic);
    const dm=block.match(/class="duration">\s*([^<]+)<\/span>/);
    items.push({vod_id:HOST+m[1],vod_name:title,vod_pic:pic,vod_remarks:('TEENXY '+(dm?clean(dm[1]):'')).trim()});
    if(items.length>=60) break;
  }
  return items;
}
function parseXv(html,host,siteName){
  const items=[],seen=new Set(),seenPic=new Set();
  for(const raw of String(html||'').split('thumb-block').slice(1)){
    const block=raw.slice(0,6000);
    const m=block.match(/href="(\/video[.-][^"]+)"/);
    if(!m||seen.has(m[1])) continue; seen.add(m[1]);
    const tm=block.match(/class="title">\s*<a[^>]*title="([^"]+)"/)||block.match(/title="([^"]+)"/);
    const title=tm?clean(tm[1]):m[1].split('/').pop().replace(/_/g,' ');
    if(blocked(title)) continue;
    const pm=block.match(/data-src="(https?:\/\/[^"]+)"/);
    let pic=pm?pm[1].replace(/&amp;/g,'&'):'';
    if(pic&&seenPic.has(pic)) pic=''; if(pic) seenPic.add(pic);
    const dm=block.match(/class="duration">\s*([^<]+)<\/span>/);
    items.push({vod_id:host+m[1],vod_name:title,vod_pic:pic,vod_remarks:(siteName+' '+(dm?clean(dm[1]):'')).trim()});
    if(items.length>=60) break;
  }
  return items;
}
function parsePorntrex(html){
  const items=[],seen=new Set(),seenPic=new Set();
  for(const raw of String(html||'').split('video-item').slice(1)){
    const block=raw.slice(0,6000);
    const m=block.match(/href="(https:\/\/www\.porntrex\.com\/video\/\d+\/[^"]+)"/);
    if(!m||seen.has(m[1])) continue; seen.add(m[1]);
    const am=block.match(/alt="([^"]+)"/);
    const title=am?clean(am[1]):m[1].replace(/\/$/,'').split('/').pop().replace(/-/g,' ');
    if(blocked(title)) continue;
    const pm=block.match(/data-src="((?:\/\/|https?:\/\/)[^"]+\.(?:jpg|webp)[^"]*)"/);
    let pic=pm?pm[1]:''; if(pic.startsWith('//')) pic='https:'+pic;
    if(pic&&seenPic.has(pic)) pic=''; if(pic) seenPic.add(pic);
    const dm=block.match(/class="duration[^"]*">\s*([^<]+)</);
    items.push({vod_id:m[1],vod_name:title,vod_pic:pic,vod_remarks:('Porntrex '+(dm?clean(dm[1]):'')).trim()});
    if(items.length>=60) break;
  }
  return items;
}
function parsePh(html){
  const items=[],seen=new Set(),seenPic=new Set();
  for(const raw of String(html||'').split('pcVideoListItem').slice(1)){
    const block=raw.slice(0,6000);
    let path,title;
    const m=block.match(/href="(\/view_video\.php\?viewkey=[^"]+)"[^>]*title="([^"]+)"/);
    if(m){ path=m[1]; title=clean(m[2]); }
    else { const m2=block.match(/href="(\/view_video\.php\?viewkey=[^"]+)"/); if(!m2) continue; path=m2[1]; const am=block.match(/alt="([^"]+)"/); title=am?clean(am[1]):'Pornhub视频'; }
    if(seen.has(path)) continue; seen.add(path);
    if(blocked(title)) continue;
    const pm=block.match(/<img[^>]+(?:data-src|src)="(https?:\/\/[^"]+)"/);
    let pic=pm?pm[1].replace(/&amp;/g,'&'):'';
    if(pic.includes('.svg')) pic='';
    if(pic&&seenPic.has(pic)) pic=''; if(pic) seenPic.add(pic);
    const dm=block.match(/class="duration">\s*([^<]+)</);
    items.push({vod_id:'https://www.pornhub.com'+path.replace(/&amp;/g,'&'),vod_name:title,vod_pic:pic,vod_remarks:('Pornhub '+(dm?clean(dm[1]):'')).trim()});
    if(items.length>=60) break;
  }
  return items;
}
function cardPic(card){
  const cands=[];
  for(const ss of card.matchAll(/(?:data-srcset|srcset)=["']([^"']+)/g)){
    const parts=[...ss[1].matchAll(/(https?:\/\/[^\s,]+)\s*(\d+(?:\.\d+)?[xw])?/g)];
    if(parts.length) cands.push(parts.sort((a,b)=>(parseFloat(String(b[2]||'1').replace(/[^0-9.]/g,''))||1)-(parseFloat(String(a[2]||'1').replace(/[^0-9.]/g,''))||1))[0][1]);
  }
  for(const attr of ['data-original','data-src','data-poster','data-lazy-src','src'])
    for(const u of card.matchAll(new RegExp(attr+'=["\'](https?:\\/\\/[^"\']+)','g'))) cands.push(u[1]);
  const bad=['.svg','logo','avatar','placeholder','smartpop','addto','hd.svg','/ads/','banner'];
  const good=cands.map(u=>u.replace(/&amp;/g,'&')).filter(u=>!bad.some(b=>u.toLowerCase().includes(b)) && !/\.(mp4|webm)(\?|$)/.test(u.toLowerCase()));
  if(!good.length) return '';
  for(const u of good) if(['thumb','screenshots','/t/','masonry','externulls','xhcdn','ypncdn','rdtcdn','t8cdn','eporner','sunporno','empflix','pornzog','rule34','elitebabes'].some(k=>u.toLowerCase().includes(k))) return u;
  return good[0];
}
const TUBE=DATA.tube;
function tubeUrl(site,page,key){
  const q=quote(key||'');
  switch(site){
    case 'youporn': if(key==null) return 'https://www.youporn.com/?page='+page;
      if(key.startsWith('model/')) return 'https://www.youporn.com/pornstar/'+key.slice(6)+'/?page='+page;
      if(key.startsWith('channel/')) return 'https://www.youporn.com/channel/'+key.slice(8)+'/?page='+page;
      return 'https://www.youporn.com/search/?query='+q+'&page='+page;
    case 'redtube': if(key==null) return 'https://www.redtube.com/newest?page='+page;
      if(key.startsWith('model/')) return 'https://www.redtube.com/pornstar/'+key.slice(6)+'?page='+page;
      if(key.startsWith('channel/')) return 'https://www.redtube.com/channel/'+key.slice(8)+'?page='+page;
      return 'https://www.redtube.com/?search='+q+'&page='+page;
    case 'tube8': if(key==null) return 'https://www.tube8.com/newest/page/'+page+'/';
      if(key.startsWith('model/')) return 'https://www.tube8.com/pornstar/'+key.slice(6)+'/?page='+page;
      return 'https://www.tube8.com/searches.html?q='+q+'&page='+page;
    case 'thumbzilla': if(key==null) return 'https://www.thumbzilla.com/?page='+page;
      if(key.startsWith('model/')) return 'https://www.thumbzilla.com/pornstar/'+key.slice(6)+'/?page='+page;
      if(key.startsWith('channel/')) return 'https://www.thumbzilla.com/channel/'+key.slice(8)+'/?page='+page;
      return 'https://www.thumbzilla.com/search/?query='+q+'&page='+page;
    case 'eporner': if(key==null) return 'https://www.eporner.com/'+page+'/';
      if(key.startsWith('cat:')) return 'https://www.eporner.com/cat/'+quote(key.slice(4))+'/'+page+'/';
      if(key.startsWith('tag:')) return 'https://www.eporner.com/tag/'+quote(key.slice(4))+'/'+page+'/';
      return 'https://www.eporner.com/tag/'+quote(key.toLowerCase().replace(/\s+/g,'-'))+'/'+page+'/';
    case 'pornone': if(key==null) return 'https://pornone.com/'+page+'/';
      return 'https://pornone.com/search/?q='+q+'&page='+page;
    case 'xhamster': if(key==null) return 'https://xhamster.com/newest/'+page;
      return 'https://xhamster.com/search/'+q+'?page='+page;
    case 'sunporno': if(key==null) return 'https://www.sunporno.com/trending/'+page+'/';
      if(key.startsWith('model/')){ const b='https://www.sunporno.com/pornstars/'+key.slice(6)+'/'; return page<=1?b:b+page+'/'; }
      return 'https://www.sunporno.com/tags/'+quote(key)+'/'+page+'/';
    case 'empflix': if(key==null) return 'https://www.empflix.com/featured/'+page;
      return 'https://www.empflix.com/search?what='+q+'&page='+page;
    case 'pornzog': if(key==null) return 'https://pornzog.com/search/?o=recent&page='+page;
      if(key.startsWith('model/')){ const b='https://pornzog.com/pornstar/'+key.slice(6)+'/'; return page<=1?b:b+'?page='+page; }
      return 'https://pornzog.com/'+quote(key)+'/'+page+'/';
    case 'rule34': if(key==null) return 'https://rule34video.com/latest-updates/'+page+'/';
      if(key.startsWith('model/')) return 'https://rule34video.com/models/'+key.slice(6)+'/'+page+'/';
      return 'https://rule34video.com/search/'+q+'/'+page+'/';
    case 'elitebabes': if(key==null) return page<=1?'https://www.elitebabes.com/sort/videos/':'https://www.elitebabes.com/sort/videos/page/'+page+'/';
      if(key.startsWith('model/')){ const b='https://www.elitebabes.com/model/'+key.slice(6)+'/'; return page<=1?b:b+'mpage/'+page+'/'; }
      { const b='https://www.elitebabes.com/search/vid/'+quote(key)+'/'; return page<=1?b:b+'mpage/'+page+'/'; }
  }
  return '';
}
function parseTube(html,site){
  const [name,host]=TUBE[site];
  const text=String(html||'').replace(/\\\//g,'/');
  const items=[],seen=new Set(),seenPic=new Set();
  function add(url,title,pic,remarks){
    if(!url||seen.has(url)) return; seen.add(url);
    title=clean(title||'');
    if(!title||blocked(title)) return;
    if(title.length<=10 && /^[A-Za-z ]+$/.test(title)){ const im=url.match(/(\d{4,})/); if(im) title=title+' '+im[1]; }
    pic=String(pic||'').replace(/&amp;/g,'&');
    if(pic&&seenPic.has(pic)) pic=''; if(pic) seenPic.add(pic);
    items.push({vod_id:url,vod_name:title,vod_pic:pic,vod_remarks:remarks||name});
  }
  if(site==='xhamster'){
    for(const m of text.matchAll(/"title"\s*:\s*"([^"]+)"[^}]{0,600}?"pageURL"\s*:\s*"(https:\/\/xhamster\.com\/videos\/[A-Za-z0-9-]+)"[^}]{0,900}?"imageURL"\s*:\s*"([^"]+)"/g)) add(m[2],m[1],m[3]);
    if(items.length) return items;
    for(const m of text.matchAll(/"title"\s*:\s*"([^"]+)"[^}]{0,600}?"pageURL"\s*:\s*"(https:\/\/xhamster\.com\/videos\/[A-Za-z0-9-]+)"[^}]{0,400}?"thumbURL"\s*:\s*"([^"]+)"/g)){ add(m[2],m[1],m[3]); if(items.length>=60) break; }
    if(items.length) return items;
  }
  if(site==='elitebabes'){
    for(const m of text.matchAll(/src="(https:\/\/cdn\.elitebabes\.com\/content\/[^"]+_masonry_400\.jpg)"[^>]*>.*?<div class="img-overlay">\s*<p><a href="(https:\/\/www\.elitebabes\.com\/[^"]+\/)">([^<]+)<\/a>/gs)){
      add(m[2],m[3],m[1],'EliteBabes 预览4分钟'); if(items.length>=60) break;
    }
    return items;
  }
  if(site==='pornone'){
    const anchors=[...text.matchAll(/<a href="(https:\/\/pornone\.com\/[^/"]+\/[^/"]+\/\d+\/)" class="[^"]*videocard/g)];
    anchors.forEach((am,i)=>{
      const end=i+1<anchors.length?anchors[i+1].index:am.index+6000;
      const card=text.slice(am.index,end), url=am[1];
      const tm=card.match(/class="titlecont">\s*<div[^>]*>\s*([^<]+)/)||card.match(/<img[^>]*class="[^"]*thumbimg"[^>]*alt="([^"]+)"/)||card.match(/alt="([^"]{4,200})"/);
      let title=tm?clean(tm[1]):'';
      if(title.length<4){ const parts=url.replace(/\/$/,'').split('/').filter(x=>x&&!/^\d+$/.test(x)&&!x.includes('.')); title=parts.length?parts[parts.length-1].replace(/-/g,' ').replace(/\b\w/g,c=>c.toUpperCase()):'PornOne视频'; }
      const pm=card.match(/<img[^>]*class="[^"]*thumbimg"[^>]*src="(https?:\/\/[^"]+)"/)||card.match(/src="(https:\/\/th-[^"]+\/t\/\d+\/\d+\/[^"]+\.jpg)"/);
      let pic=pm?pm[1]:'';
      const vm=url.match(/\/(\d+)\/?$/);
      if(pic&&vm&&!pic.includes('/'+vm[1]+'/')) pic='';
      const dur=card.match(/class="durlabel">\s*(?:<[^>]+>\s*)*([\d:]+)/);
      add(url,title,pic,dur?('PornOne '+clean(dur[1])).trim():'PornOne');
    });
    return items.slice(0,60);
  }
  const markers={youporn:'data-testid="video-box',tube8:'data-testid="video-box',thumbzilla:'data-testid="video-box',redtube:'data-testid="video-box',eporner:'<div class="mb" data-id=',pornone:'videocard',sunporno:'class="item',empflix:'data-vid=',pornzog:'thumb-video lol2',rule34:'item thumb video_',xhamster:'itemContent-'};
  const linkPats={youporn:/href="(\/watch\/\d+\/[^"]*)"/,tube8:/href="(\/porn-video\/\d+\/)"/,thumbzilla:/href="(\/watch\/\d+\/[^"]*)"/,redtube:/href="(\/\d+)"/,eporner:/href="(\/video-[A-Za-z0-9]+\/[^"]+\/)"/,pornone:/href="(https:\/\/pornone\.com\/[^/"]+\/[^/"]+\/\d+\/)"/,sunporno:/href="(https:\/\/www\.sunporno\.com\/v\/\d+\/[^"]+\/)"/,empflix:/href="(https:\/\/www\.empflix\.com\/[^"]+\/video\d+)"/,pornzog:/href="((?:https:\/\/pornzog\.com)?\/video\/\d+\/[^"]+\/)"/,rule34:/href="(https:\/\/rule34video\.com\/video\/\d+\/[^"]+\/)"/,xhamster:/(https:\/\/xhamster\.com\/videos\/[A-Za-z0-9-]+)/};
  const marker=markers[site]||'';
  const cards=marker&&text.includes(marker)?text.split(marker).slice(1):[text];
  for(const rawCard of cards){
    const card=rawCard.slice(0,6000);
    const lm=card.match(linkPats[site]);
    if(!lm){
      if(site==='pornzog'){
        const pm=card.match(/id="preview-(\d+)-/), tm=card.match(/class="title" href="[^"]+\/video\/\d+\/([^/"]+)\//);
        if(pm&&tm){ const alt=card.match(/<img class="thumb"[^>]*alt="([^"]+)"/); add('https://pornzog.com/video/'+pm[1]+'/'+tm[1]+'/',alt?alt[1]:tm[1].replace(/-/g,' '),cardPic(card)); }
      }
      continue;
    }
    const path=lm[1], url=path.startsWith('http')?path:host+path;
    let title='';
    for(const pat of [/class="video-title-text[^"]*"[^>]*title="([^"]+)"/,/class="video-title[^"]*"[^>]*>\s*([^<]+)/,/class="mbtit"><a[^>]*>([^<]+)<\/a>/,/class="thumb_title">([^<]+)<\/div>/,/class="title"[^>]*>([^<]+)<\/a>/,/aria-label="([^"]{8,200})"/,/<a[^>]*class="th"[^>]*title="([^"]+)"/,/<img[^>]*class="[^"]*thumb[^"]*"[^>]*alt="([^"]+)"/,/alt="([^"]{8,200})"/]){
      const tm=card.match(pat);
      if(tm){ const cand=clean(tm[1]); if(cand&&!['quality','duration','watch','porn video','pagination navigation'].includes(cand.toLowerCase())){ title=cand; break; } }
    }
    if(title.length<4){
      const parts=url.replace(/\/$/,'').split('/').filter(x=>x&&!/^\d+$/.test(x)&&!x.includes('.')&&!['watch','porn-video','video','v'].includes(x));
      const slug=parts.length?parts[parts.length-1]:'';
      if(slug&&!/^video-[A-Za-z0-9]+$/.test(slug)) title=slug.replace(/[-_]/g,' ').trim().replace(/\b\w/g,c=>c.toUpperCase());
    }
    if(!title) title=name+'视频';
    let pic=cardPic(card);
    if(site==='pornone'&&pic){ const vm=url.match(/\/(\d+)\/?$/); if(vm&&!pic.includes('/'+vm[1]+'/')) pic=''; }
    if(site==='pornzog'&&pic){ const vm=url.match(/\/video\/(\d+)\//), tmb=pic.match(/tmb\/(\d+)\/(\d+)\/(\d+)\//);
      if(vm&&tmb&&(tmb[1]+tmb[2]+tmb[3]).replace(/^0+/,'')!==vm[1].replace(/^0+/,'')) pic=''; }
    const dur=card.match(/class="[^"]*duration[^"]*">\s*(?:<[^>]+>\s*)*([\d:]+)/)||card.match(/class="mbtim"[^>]*>([^<]+)</)||card.match(/class="time">([^<]+)</);
    add(url,title,pic,dur?(name+' '+clean(dur[1])).trim():name);
    if(items.length>=60) break;
  }
  return items;
}
async function tubeList(site,page,key){
  const [name,host]=TUBE[site];
  const url=tubeUrl(site,page,key===undefined?null:key);
  const ua=site==='xhamster'?DUA:UA;
  if(site==='eporner'){
    let text=await fetchRace(url,host+'/',{ua:UA,marker:'class="mb"',minlen:3000});
    let items=parseTube(text,site);
    if(!items.length){ const kw=String(key||'new').split(':').pop();
      text=await fetchRace('https://www.eporner.com/search/'+quote(kw)+'/'+page+'/',host+'/',{ua:UA,marker:'class="mb"',minlen:3000});
      items=parseTube(text,site); }
    return items;
  }
  const marker={xhamster:'pageURL',sunporno:'class="item',youporn:'data-testid="video-box',tube8:'data-testid="video-box',thumbzilla:'data-testid="video-box',redtube:'data-testid="video-box',empflix:'data-vid=',pornzog:'thumb-video',rule34:'item thumb video_',pornone:'videocard',elitebabes:'_masonry_'}[site];
  const t0=Date.now();
  let text=await fetchRace(url,host+'/',{ua,minlen:5000,marker});
  let items=parseTube(text,site);
  if(!items.length && Date.now()-t0<4000){
    text=await fetchRace(url,host+'/',{ua,minlen:5000,marker,timeout:2});
    items=parseTube(text,site);
  }
  return items;
}
// ---- 其他站列表 ----
async function aijiaoList(page,path){
  path=path||'';
  const base=path.startsWith('tag:')?'https://aijiaox.com/tag/'+quote(path.slice(4))+'/':'https://aijiaox.com/category/'+quote(path||'madouchuanmei')+'/';
  const url=page<=1?base:base+page+'/';
  const text=await fetchRace(url,'https://aijiaox.com/',{marker:'VideoObject',minlen:5000,n:2,timeout:5});
  let pics=[...String(text||'').matchAll(/[xz]-image-loader-url="(https:\/\/[^"]+)"/g)].map(m=>m[1]);
  if(!pics.length) pics=[...String(text||'').matchAll(/data-fallback-src="(https:\/\/pic\.[^"]+)"/g)].map(m=>m[1]);
  const out=[]; let i=0;
  for(const m of String(text||'').matchAll(/"@type":\s*"VideoObject".*?"name":\s*"([^"]+)".*?"url":\s*"(https:\/\/aijiaox\.com\/watch\/[^"]+)".*?"thumbnailUrl":\s*"([^"]+)".*?"duration":\s*"PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?"/gs)){
    const sec=(+m[4]||0)*3600+(+m[5]||0)*60+(+m[6]||0);
    const rawPic=((i<pics.length?pics[i]:m[3])||'').replace(/&amp;/g,'&'); i++;
    out.push({vod_id:m[2],vod_name:clean(m[1]),vod_pic:rawPic,_img:true,vod_remarks:sec?('爱交 '+Math.floor(sec/60)+':'+String(sec%60).padStart(2,'0')):'爱交'});
  }
  return out;
}
async function beegList(page,slug){
  slug=String(slug||'index').trim().toLowerCase();
  const url='https://store.externulls.com/tag/videos/'+quote(slug)+'?limit=32&offset='+((Math.max(1,page)-1)*32);
  const raw=await fetchText(url,'https://beeg.com/',{tries:2,headers:{Origin:'https://beeg.com'}});
  let data; try{ data=JSON.parse(raw); }catch(e){ return []; }
  if(!Array.isArray(data)) return [];
  const items=[];
  for(const f of data){
    if(!f||typeof f!=='object') continue;
    const fo=f.file||{}, fid=fo.id||f.id;
    if(!fid) continue;
    let title='';
    for(const d of (fo.data||[])) if(d&&d.cd_column==='sf_name'){ title=clean(d.cd_value||''); break; }
    if(!title) title='Beeg视频 '+fid;
    if(blocked(title)) continue;
    let offset=0;
    try{ const th=((f.fc_facts||[{}])[0].fc_thumbs)||[0]; offset=th[Math.floor(th.length/2)]; }catch(e){}
    const dur=fo.fl_duration||f.fl_duration||0;
    items.push({vod_id:'beeg|'+fid,vod_name:title,vod_pic:'https://thumbs.externulls.com/videos/'+fid+'/'+offset+'.webp?size=640x360',vod_remarks:dur?('Beeg '+Math.floor(dur/60)+':'+String(dur%60).padStart(2,'0')):'Beeg'});
  }
  return items;
}
async function cbRooms(params){
  for(const host of ['zh.chaturbate.com','chaturbate.global','cb.xxx','chaturbate.com']){
    const raw=await fetchText('https://'+host+'/api/ts/roomlist/room-list/?'+params,'https://'+host+'/',{tries:1,timeout:4,headers:{Accept:'application/json','X-Requested-With':'XMLHttpRequest'}});
    try{ const r=JSON.parse(raw).rooms||[]; if(r.length) return r; }catch(e){}
  }
  return [];
}
async function cbList(page,kind){
  kind=kind||'all';
  if(kind==='chinese'&&page>1) return [];
  let roomList=[];
  if(kind==='chinese'){
    const params=['limit=90&offset=0&keywords=chinese','limit=90&offset=0&keywords=chinese%20girl','limit=90&offset=0&regions=AS','limit=90&offset=90&regions=AS','limit=90&offset=180&regions=AS'];
    const all=await parallel(params.map(p=>()=>cbRooms(p)),5,8000);
    const seen=new Set();
    for(const lst of all) for(const room of (lst||[])){ const u=room.username||''; if(u&&!seen.has(u)){ seen.add(u); roomList.push(room); } }
  } else {
    let params='limit=90&offset='+((Math.max(1,page)-1)*90);
    if(kind==='asia') params+='&regions=AS';
    else if(kind==='asia_female') params+='&regions=AS&genders=f';
    else if(kind==='female') params+='&genders=f';
    else if(kind==='couple') params+='&genders=c';
    else if(kind==='trans') params+='&genders=t';
    else if(kind.startsWith('search:')) params+='&keywords='+quote(kind.slice(7));
    roomList=await cbRooms(params);
  }
  const items=[];
  for(const room of roomList){
    if(room.current_show!=='public'||room.has_password) continue;
    if(kind==='chinese'){
      const tags=(room.tags||[]).join(' ').toLowerCase();
      if(!(tags.includes('chinese')||tags.includes('china')||['CN','TW','HK'].includes(String(room.country||'').toUpperCase())||String(room.username||'').toLowerCase().includes('china'))) continue;
    }
    const user=room.username||''; if(!user) continue;
    const subject=clean(room.room_subject||'');
    items.push({vod_id:'cb|'+user,vod_name:user+(subject?' · '+subject:''),vod_pic:room.img||'',vod_remarks:'Chaturbate直播 '+(room.num_users||0)+'人'});
    if(items.length>=60) break;
  }
  return items;
}
async function scModels(offset,primary){
  primary=primary||'girls';
  const uniq=Array.from({length:16},()=>'abcdefghijklmnopqrstuvwxyz0123456789'[Math.floor(Math.random()*36)]).join('');
  async function one(mirror){
    const url=mirror+'/api/front/models?uniq='+uniq+'&limit=60&offset='+offset+'&primaryTag='+primary+'&sortBy=trending&parentTag='+primary;
    const raw=await fetchText(url,mirror+'/',{timeout:3});
    try{ return JSON.parse(raw).models||[]; }catch(e){ return []; }
  }
  const first=await parallel(DATA.scMirrors.slice(0,3).map(m=>()=>one(m)),3,4000,(out,done)=>out.some(x=>x&&x.length));
  for(const m of first) if(m&&m.length) return m;
  for(const mirror of DATA.scMirrors.slice(3)){ const m=await one(mirror); if(m.length) return m; }
  return [];
}
function scItem(m){
  if(!m||typeof m!=='object') return null;
  if(m.status!=null&&m.status!=='public') return null;
  const uid=m.id||m.streamName||'', user=m.username||String(uid);
  if(!uid) return null;
  return {vod_id:'sc|'+uid,vod_name:user,vod_pic:m.previewUrlThumbSmall||m.previewUrlThumbBig||'',vod_remarks:'Stripchat直播 '+(m.country||'')};
}
async function scList(page,kind){
  kind=kind||'all'; page=Math.max(1,page);
  if(kind==='all'||kind==='female'){ const models=await scModels((page-1)*60,'girls'); return models.map(scItem).filter(Boolean).slice(0,60); }
  if(kind==='couple'){ const models=await scModels((page-1)*60,'couples'); return models.map(scItem).filter(Boolean).slice(0,60); }
  if(kind==='trans'){ const models=await scModels((page-1)*60,'trans'); return models.map(scItem).filter(Boolean).slice(0,60); }
  const want={chinese:['cn','tw'],asia:['cn','tw','jp','kr','vn','th','ph','id','my']}[kind];
  const keyword=kind.startsWith('search:')?kind.slice(7).toLowerCase():'';
  const out=[],seen=new Set(),start=(page-1)*240;
  const batches=await parallel([0,1,2,3,4,5].map(i=>()=>scModels(start+i*60,'girls')),3,9000);
  for(const models of batches){
    for(const m of (models||[])){
      const item=scItem(m);
      if(!item||seen.has(item.vod_id)) continue;
      if(want&&!want.includes(String(m.country||'').toLowerCase())) continue;
      if(keyword){ const hay=((m.username||'')+' '+(m.tags||[]).join(' ')).toLowerCase(); if(!hay.includes(keyword)) continue; }
      seen.add(item.vod_id); out.push(item);
      if(out.length>=18) break;
    }
    if(out.length>=18) break;
  }
  return out.slice(0,60);
}
function parseJavtiful(html){
  const items=[],seen=new Set();
  for(const bm of String(html||'').matchAll(/<article class="video-card"[\s\S]*?<\/article>/g)){
    const block=bm[0];
    const m=block.match(/href="(\/video\/\d+\/[^"]+)"/);
    if(!m||seen.has(m[1])) continue; seen.add(m[1]);
    const am=block.match(/alt="Thumbnail for ([^"]+)"/)||block.match(/class="video-card__title" title="([^"]+)"/);
    const title=am?clean(am[1]):m[1].replace(/\/$/,'').split('/').pop().replace(/-/g,' ');
    if(blocked(title)) continue;
    const pm=block.match(/data-front-lazy-src="([^"]+)"/);
    let pic=pm?pm[1]:''; if(pic.startsWith('/')) pic='https://javtiful.com'+pic;
    const dm=block.match(/video-card__details"><strong>[^<]*<\/strong>\s*([\d:]+)/);
    items.push({vod_id:'https://javtiful.com'+m[1],vod_name:title,vod_pic:pic,vod_remarks:('Javtiful '+(dm?dm[1]:'')).trim()});
    if(items.length>=60) break;
  }
  return items;
}
async function javtifulList(page,path){
  path=String(path||'videos').replace(/^\/|\/$/g,'');
  let url='https://javtiful.com/'+path;
  if(page>1) url+=(url.includes('?')?'&':'?')+'page='+page;
  const text=await fetchText(url,'https://javtiful.com/',{ua:DUA,timeout:8,marker:'video-card',tries:2});
  return parseJavtiful(text);
}
function parseAv123(html){
  const items=[],seen=new Set();
  for(const raw of String(html||'').split('<div class="card"').slice(1)){
    const block=raw.slice(0,5000);
    const m=block.match(/href="(\/en\/v\/[^"]+)"/);
    if(!m||seen.has(m[1])) continue; seen.add(m[1]);
    const tm=block.match(/card__link" href="[^"]+">([\s\S]*?)<\/a>/);
    const title=tm?clean(tm[1]):m[1].replace(/\/$/,'').split('/').pop().toUpperCase();
    if(blocked(title)) continue;
    const pm=block.match(/(https:\/\/icdn\.123av\.me\/img2\/s\d+\/[^"]+\.jpg[^"]*)/);
    let pic=pm?pm[1].replace(/&amp;/g,'&'):''; pic=pic.replace(/\/img2\/s\d+\//,'/img2/s720/');
    const dm=block.match(/card__dur">\s*([\d:]+)/);
    items.push({vod_id:'https://123av.com'+m[1],vod_name:title,vod_pic:pic,vod_remarks:('123AV '+(dm?dm[1]:'')).trim()});
    if(items.length>=60) break;
  }
  return items;
}
async function av123List(page,path){
  path=String(path||'all').replace(/^\/|\/$/g,'');
  let url='https://123av.com/en/'+path;
  if(page>1) url+=(url.includes('?')?'&':'?')+'page='+page;
  const text=await fetchText(url,'https://123av.com/en',{ua:DUA,timeout:5,marker:'card__',tries:2});
  return parseAv123(text);
}
function parseKvs(html,site){
  const items=[],seen=new Set();
  const pat=site==='sexvid'?/<a href="(https:\/\/www\.sexvid\.xxx\/[^"]+\.html)" title="([^"]+)" class="thumb/g:/<a class="th-image-link" href="(https:\/\/zbporn\.com\/videos\/\d+\/[^"]+)" title="([^"]+)"/g;
  const label=site==='sexvid'?'Sexvid':'ZBPorn';
  const matches=[...String(html||'').matchAll(pat)];
  matches.forEach((m,i)=>{
    const url=m[1],title=clean(m[2]);
    if(seen.has(url)||blocked(title)) return; seen.add(url);
    const end=i+1<matches.length?matches[i+1].index:m.index+3000;
    const block=String(html||'').slice(m.index,Math.min(end,m.index+3000));
    const pics=[...block.matchAll(/(https:\/\/[^" ]+\/contents\/videos_screenshots\/[^" ]+\.jpg)/g)].map(x=>x[1]);
    let pic='';
    if(pics.length) pic=pics.sort((a,b)=>{ const w=u=>{const mm=u.match(/\/(\d+)x\d+\//);return mm?+mm[1]:0;}; return w(b)-w(a); })[0];
    const dm=block.match(/class="time"><i[^>]*><\/i><span>([\d:]+)<\/span>/)||block.match(/class="th-duration">([\d:]+)</);
    items.push({vod_id:url,vod_name:title,vod_pic:pic,vod_remarks:(label+' '+(dm?dm[1]:'')).trim()});
  });
  return items.slice(0,60);
}
async function sexvidList(page,path){
  path=String(path||'home').replace(/^\/|\/$/g,'');
  let url;
  if(path==='home') url=page<=1?'https://www.sexvid.xxx/':'https://www.sexvid.xxx/'+page+'/';
  else { url='https://www.sexvid.xxx/'+path+'/'; if(page>1) url+=page+'/'; }
  const text=await fetchRace(url,'https://www.sexvid.xxx/',{marker:'thumb th',ua:DUA,n:2,timeout:4});
  return parseKvs(text,'sexvid');
}
async function zbpornList(page,path){
  path=String(path||'latest-updates').replace(/^\/|\/$/g,'');
  let url='https://zbporn.com/'+path+'/';
  if(page>1) url+=page+'/';
  const text=await fetchRace(url,'https://zbporn.com/',{marker:'th-image-link',ua:DUA,n:2,timeout:4});
  return parseKvs(text,'zbporn');
}
function parseKorean(html){
  const items=[],seen=new Set();
  for(const bm of String(html||'').matchAll(/<article[^>]*>[\s\S]*?<\/article>/g)){
    const block=bm[0];
    const m=block.match(/href="(https:\/\/koreanpornmovie\.com\/(?!(?:tag|category|actors|page)\/)[^"]+\/)" title="([^"]+)"/);
    if(!m||seen.has(m[1])) continue;
    const title=clean(m[2]);
    if(blocked(title)) continue;
    seen.add(m[1]);
    const pm=block.match(/data-main-thumb="([^"]+)"/)||block.match(/<img[^>]+src="(https:\/\/koreanpornmovie\.com\/wp-content\/uploads\/[^"]+)"/);
    const pic=(pm?pm[1].trim():'').replace(/&amp;/g,'&');
    const dm=block.match(/class="duration">[\s\S]*?<\/i>\s*([\d:]+)/);
    items.push({vod_id:m[1],vod_name:title,vod_pic:pic,vod_remarks:('韩国粉嫩 '+(dm?dm[1]:'')).trim()});
    if(items.length>=80) break;
  }
  return items;
}
async function koreanList(page,path){
  path=String(path||'home').replace(/^\/|\/$/g,'');
  let url;
  if(path==='home') url=page<=1?'https://koreanpornmovie.com/':'https://koreanpornmovie.com/page/'+page+'/';
  else { url='https://koreanpornmovie.com/'+path+'/'; if(page>1) url+='page/'+page+'/'; }
  const text=await fetchText(url,'https://koreanpornmovie.com/',{ua:DUA,timeout:5,marker:'thumb-block',tries:2});
  return parseKorean(text);
}
async function koreanSearch(key){
  const slug=String(key||'').toLowerCase().replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'');
  const map={korean:'korean-erotic',asian:'asian-erotic',wife:'wife',sister:'sister',mother:'mother',milf:'milf',lesbian:'lesbian',massage:'massage',amateur:'amateur',young:'young',actress:'actress',romance:'romance',drama:'drama',nurse:'nurse',office:'office',uniform:'uniform',solo:'solo',masturbation:'masturbation'};
  const items=await koreanList(1,'tag/'+(map[slug]||slug));
  if(items.length) return items;
  const pool=(await koreanList(1,'home')).concat(await koreanList(1,'category/korean'));
  const kw=String(key||'').toLowerCase();
  const hit=pool.filter(v=>kw&&(v.vod_name||'').toLowerCase().includes(kw));
  return hit.length?hit:pool.slice(0,12);
}
function parsePorndig(html){
  const items=[],seen=new Set(); const text=html||'';
  const blocks=text.split(/<section id="[^"]*_videos?_/).slice(1).concat(text.split(/<section id="search_posts_/).slice(1));
  for(const raw of blocks){
    const block=raw.slice(0,6000);
    const m=block.match(/href="(\/videos\/\d+\/[^"]+\.html)"[^>]*>([^<]{3,})<\/a>/)||block.match(/href="(\/videos\/\d+\/[^"]+\.html)"[^>]*alt="([^"]+)"/);
    if(!m) continue;
    const url='https://www.porndig.com'+m[1];
    if(seen.has(url)) continue;
    const title=clean(m[2]);
    if(blocked(title)) continue;
    seen.add(url);
    const pics=[...block.matchAll(/(https:\/\/image-cdn\.porndig\.com\/thumbs\/[^" ]+\/\d+x\d+\/[^" ]+\.jpg)/g)].map(x=>x[1]);
    const pic=pics.length?pics[0].replace(/\/\d+x\d+\//,'/640x360/'):'';
    let durTxt='';
    const dm=block.match(/bubble_duration"><span>([\d:]+)<\/span>/);
    if(dm) durTxt=dm[1];
    else { const ds=block.match(/data-post_duration="(\d+)"/); if(ds){ const sec=+ds[1]; durTxt=sec>=3600?(Math.floor(sec/3600)+':'+String(Math.floor(sec%3600/60)).padStart(2,'0')+':'+String(sec%60).padStart(2,'0')):(Math.floor(sec/60)+':'+String(sec%60).padStart(2,'0')); } }
    items.push({vod_id:url,vod_name:title,vod_pic:pic,vod_remarks:('PornDig '+durTxt).trim()});
    if(items.length>=60) break;
  }
  return items;
}
async function porndigList(page,path){
  path=String(path||'home').replace(/^\/|\/$/g,'');
  let url;
  if(path==='home') url=page<=1?'https://www.porndig.com/':'https://www.porndig.com/page/'+page;
  else { url='https://www.porndig.com/'+path; if(page>1) url+='/page/'+page; }
  const text=await fetchRace(url,'https://www.porndig.com/',{marker:'video_item',ua:DUA,n:2,timeout:5});
  return parsePorndig(text);
}
async function txxxList(page,key,asian,host,label){
  host=host||'txxx.com'; label=label||'TXXX';
  const capped=['hclips.com','upornia.com','hdzog.com'].includes(host);
  let url;
  if(key) url='https://'+host+'/api/videos2.php?params=86400/str/relevance/60/search..'+page+'.all..&s='+quote(key);
  else if(asian) url='https://'+host+'/api/json/videos2/86400/str/latest-updates/60/categories.asian.'+page+'.all...jsond';
  else if(capped) url='https://'+host+'/api/json/videos2/86400/str/most-commented/60/..'+page+'.all...jsond';
  else url='https://'+host+'/api/json/videos2/86400/str/latest-updates/60/..'+page+'.all...jsond';
  const raw=await fetchRace(url,'https://'+host+'/',{marker:'videos',n:2,timeout:3});
  let data; try{ data=JSON.parse(raw); }catch(e){ return []; }
  const items=[],seenPic=new Set();
  for(const v of (data.videos||[])){
    const title=clean(v.title||'');
    if(!title||blocked(title)) continue;
    if(v.duration==='07:59'||v.duration==='08:00') continue;
    let pic=v.scr||'';
    if(pic&&seenPic.has(pic)) pic=''; if(pic) seenPic.add(pic);
    items.push({vod_id:'https://'+host+'/videos/'+v.video_id+'/'+(v.dir||'')+'/',vod_name:title,vod_pic:pic,vod_remarks:(label+' '+(v.duration||'')).trim()});
  }
  return items;
}
// ---- 筛选 ----
const MADOU_TIDS=new Set(['xv|麻豆','xnxx|madou','txxx|麻豆','upornia|麻豆','hdzog|麻豆','eporner|madou']);
const KEEP_MADOU=/madou|model\s?media|麻豆|\bMD[-WP]|\bMDCM\b|\bMDX[- ]|\bMDSR\b|\bMKY[- ]|\bMDHT\b|\bMAD[- ]\d|\bBLX[- ]\d/i;
const BRAND_KEEP={'xv|Jelly Media':/jelly\s?media|天美/i,'xnxx|Jelly Media':/jelly\s?media|天美/i,'eporner|糖心':/糖心/,'eporner|玩偶姐姐':/玩偶姐姐|hong\s?kong\s?doll/i};
const CN_TIDS=new Set(['xv|chinese webcam','xv|tanhua chinese','xv|chinese couple','xv|chinese pink','xv|91CM']);
const KEEP_CN=/chinese|china|mainland|domestic|jelly media|model\s?media|maitreya|中文|国产|探花|糖心|天美|蜜桃|网红|主播|华人|国模|91\s?cm|tangxin|tianmei|mitao|tanhua|madou|麻豆|beijing|shanghai|guangzhou|shenzhen|\bMD-\d|\bMDCM\b|\bGDCM\b|\bMLCM\b|[一-鿿]/i;
const DROP_NONCN=/japanese|japan|korean|korea|thai\b|thailand|vietnamese|vietnam|indian|india|taiwan|hong\s?kong|filipina|indonesian|malaysian|latina|colombia|brazilian|russian|ukrainian|american|british|french|german|italian|spanish|arab|turkish|ebony|african|mexican|czech|polish|romanian|[぀-ヿ가-힯฀-๿]/i;
function applyFilters(tid,site,path,vids){
  if(MADOU_TIDS.has(tid)||BRAND_KEEP[tid]){
    const keep=MADOU_TIDS.has(tid)?KEEP_MADOU:BRAND_KEEP[tid];
    const durOk=v=>{ const r=v.vod_remarks||''; let m=r.match(/(\d+)\s*min/); if(m) return +m[1]>=4;
      m=r.match(/(\d+):(\d{2})(?::(\d{2}))?\s*$/); if(m){ const sec=m[3]?+m[1]*3600+ +m[2]*60+ +m[3]:+m[1]*60+ +m[2]; return sec>=240; } return true; };
    return vids.filter(v=>keep.test(v.vod_name)&&!v.vod_name.toLowerCase().includes('trailer')&&!v.vod_name.includes('预告')&&durOk(v));
  }
  if(CN_TIDS.has(tid)){ const kept=vids.filter(v=>KEEP_CN.test(v.vod_name)&&!DROP_NONCN.test(v.vod_name)); return kept.length>=5?kept:vids; }
  if(DATA.teenxyCountry[tid]){ const pat=new RegExp(DATA.teenxyCountry[tid],'i'); return vids.filter(v=>pat.test(v.vod_name)); }
  if(site==='xv'&&DATA.xvCountry[path]){ const pat=new RegExp(DATA.xvCountry[path],'i'); const kept=vids.filter(v=>pat.test(v.vod_name)); return kept.length>=8?kept:vids; }
  if(tid.includes('masturbation')||tid==='teenxy|fingering'){
    const pat=/masturbat|fingering|dildo|vibrator|clit|solo|joi|rub(bing)? (her|my|pussy|clit)|touch(ing)? (her|my)self|pussy play|手淫|自慰|扣逼/i;
    const drop=/\bfuck|\bcock\b|sex with|blowjob|\bbj\b/i, strong=/masturbat|fingering|手淫|自慰|扣逼/i;
    return vids.filter(v=>pat.test(v.vod_name)&&(strong.test(v.vod_name)||!drop.test(v.vod_name)));
  }
  if(tid==='xv|black stockings') return vids.filter(v=>!v.vod_name.toLowerCase().includes('blacked'));
  return vids;
}
// ---- 分类上游 ----
async function lightTube(st,pg,key){
  const [name,host]=TUBE[st];
  let txt;
  if(st==='eporner') txt=await fetchText('https://www.eporner.com/search/'+quote(key)+'/'+pg+'/',host+'/',{timeout:4});
  else txt=await fetchText(tubeUrl(st,pg,key),host+'/',{timeout:4,ua:st==='xhamster'?DUA:UA});
  return parseTube(txt,st);
}
async function categoryOnce(tid,page){
  tid=tid||'teenxy|search/Nikia';
  const idx=tid.indexOf('|'), site=idx<0?tid:tid.slice(0,idx), path=idx<0?'':tid.slice(idx+1);
  let vids=[], end=false;
  try{
    if(site==='nikia'){
      const jobs=[
        ()=>fetchText(HOST+'/search/Nikia/',HOST+'/',{timeout:4}).then(t=>parseTeenxy(t)),
        ()=>fetchText(HOST+'/search/Nikia%20WOWGIRLS/',HOST+'/',{timeout:4}).then(t=>parseTeenxy(t)),
        ()=>fetchText(HOST+'/search/Nikia/new/',HOST+'/',{timeout:4}).then(t=>parseTeenxy(t)),
        ()=>fetchText('https://www.porntrex.com/search/Nikia/','https://www.porntrex.com/',{timeout:4}).then(t=>parsePorntrex(t)),
        ()=>fetchText('https://www.xvideos.com/?k=Nikia+WOWGIRLS&p=0','https://www.xvideos.com/',{timeout:4}).then(t=>parseXv(t,'https://www.xvideos.com','XVideos')),
        ()=>fetchText('https://www.xvideos.com/?k=Nikia&p=0','https://www.xvideos.com/',{timeout:4}).then(t=>parseXv(t,'https://www.xvideos.com','XVideos')),
        ()=>fetchText('https://www.xvideos.com/?k=Nikia&p=1','https://www.xvideos.com/',{timeout:4}).then(t=>parseXv(t,'https://www.xvideos.com','XVideos')),
        ()=>fetchText('https://www.xnxx.com/search/Nikia/0','https://www.xnxx.com/',{timeout:4}).then(t=>parseXv(t,'https://www.xnxx.com','XNXX')),
        ()=>fetchText('https://www.xnxx.com/search/Nikia+WOWGIRLS/0','https://www.xnxx.com/',{timeout:4}).then(t=>parseXv(t,'https://www.xnxx.com','XNXX')),
        ()=>fetchText('https://www.pornhub.com/video/search?search=Nikia&page=1','https://www.pornhub.com/',{ua:DUA,timeout:4}).then(t=>parsePh(t)),
        ()=>beegList(1,'nikia'),
      ].concat(Object.keys(TUBE).map(st=>()=>lightTube(st,1,'Nikia')))
       .concat([()=>lightTube('xhamster',2,'Nikia'),()=>lightTube('youporn',1,'Nikia Moore'),()=>lightTube('eporner',2,'Nikia')])
       .concat([['txxx.com','TXXX'],['hclips.com','HClips'],['upornia.com','Upornia'],['hdzog.com','HDZog']].map(([h,l])=>()=>txxxList(1,'Nikia',false,h,l)))
       .concat([()=>txxxList(2,'Nikia',false,'upornia.com','Upornia')]);
      const parts=await parallel(jobs,8,6000,(out,done,ms)=>{
        const n=out.reduce((s,x)=>s+(x?x.length:0),0);
        return (ms>3200&&n>350)||(ms>4500&&n>=40);
      });
      let pool=[]; for(const p of parts) if(p) pool=pool.concat(p);
      pool=pool.filter(v=>{ const name=v.vod_name||'', m=name.toLowerCase().match(/\bnikia\b/); return m&&v.vod_pic&&name.length<=95&&m.index<=70; });
      const norm=n=>n.toLowerCase().replace(/[^a-z0-9 ]/g,' ').replace(/\b(wowgirls|promo|hottest|goldie|baby|full|hd|18|the|a|an)\b/g,' ').replace(/\s+/g,' ').trim();
      const rank=v=>{ const l=v.vod_name.toLowerCase(); return l.includes('wowgirls')?0:(['metart','sexart','hegre','femjoy','rylsky'].some(w=>l.includes(w))?1:2); };
      pool.sort((a,b)=>rank(a)-rank(b));
      const seenName=new Set(), dedup=[];
      for(const v of pool){ const k=norm(v.vod_name); if(k&&seenName.has(k)) continue; seenName.add(k); dedup.push(v); }
      vids=dedup; end=true;
    } else if(site==='xv'){
      const url=path==='home'?(page<=1?'https://www.xvideos.com/':'https://www.xvideos.com/new/'+(page-1)):'https://www.xvideos.com/?k='+quote(path)+'&p='+(page-1);
      vids=parseXv(await fetchRace(url,'https://www.xvideos.com/',{marker:'thumb-block'}),'https://www.xvideos.com','XVideos');
    } else if(site==='xnxx'){
      let url;
      if(path==='all') url='https://www.xnxx.com/search/a/'+(page-1);
      else if(path==='home') url=page<=1?'https://www.xnxx.com/best/2026-12':'https://www.xnxx.com/search/asian/'+(page-1);
      else url='https://www.xnxx.com/search/'+quote(path)+'/'+(page-1);
      vids=parseXv(await fetchRace(url,'https://www.xnxx.com/',{marker:'thumb-block'}),'https://www.xnxx.com','XNXX');
    } else if(site==='porntrex'){
      const base='https://www.porntrex.com/'+path.replace(/^\/|\/$/g,'')+'/';
      const url=page<=1?base:base+page+'/';
      vids=parsePorntrex(await fetchRace(url,'https://www.porntrex.com/',{marker:'video-item'}));
    } else if(site==='ph'){
      let url;
      if(path==='new') url='https://www.pornhub.com/video?o=cm&page='+page;
      else if(path==='asian') url='https://www.pornhub.com/video?c=1&page='+page;
      else if(path.startsWith('search/')) url='https://www.pornhub.com/video/search?search='+quote(path.slice(7))+'&page='+page;
      else if(path.startsWith('channel/')) url='https://www.pornhub.com/channels/'+path.slice(8)+'?page='+page;
      else url='https://www.pornhub.com/video?o=mv&page='+page;
      vids=parsePh(await fetchRace(url,'https://www.pornhub.com/',{marker:'pcVideoListItem',ua:DUA}));
    } else if(['txxx','hclips','upornia','hdzog'].includes(site)){
      const hosts={txxx:['txxx.com','TXXX'],hclips:['hclips.com','HClips'],upornia:['upornia.com','Upornia'],hdzog:['hdzog.com','HDZog']};
      const [h,label]=hosts[site];
      if(path==='new') vids=await txxxList(page,null,false,h,label);
      else if(path==='asian') vids=await txxxList(page,null,true,h,label);
      else vids=await txxxList(page,path,false,h,label);
    } else if(site==='aijiao') vids=await aijiaoList(page,path);
    else if(site==='beeg') vids=await beegList(page,path||'index');
    else if(site==='cb') vids=await cbList(page,path||'all');
    else if(site==='sc') vids=await scList(page,path||'all');
    else if(TUBE[site]) vids=await tubeList(site,page,path==='new'?null:path);
    else if(site==='javtiful') vids=await javtifulList(page,path);
    else if(site==='av123') vids=await av123List(page,path);
    else if(site==='sexvid') vids=await sexvidList(page,path);
    else if(site==='zbporn') vids=await zbpornList(page,path);
    else if(site==='korean') vids=await koreanList(page,path);
    else if(site==='porndig') vids=await porndigList(page,path);
    else if(DATA.cold[tid]){
      const [term,pat]=DATA.cold[tid]; end=true;
      if(page<=1){
        const light=async(st,pg)=>{ const [n,h]=TUBE[st];
          const txt=st==='eporner'?await fetchText('https://www.eporner.com/search/'+quote(term)+'/'+pg+'/',h+'/',{timeout:5})
            :await fetchText(tubeUrl(st,pg,term),h+'/',{timeout:5,ua:st==='xhamster'?DUA:UA});
          return parseTube(txt,st); };
        const teenxyQ=async q=>{ const r=await fetchFull(HOST+'/search/'+quote(q)+'/',HOST+'/',{timeout:5});
          if(r.url.replace(/\/$/,'').endsWith('/404')||r.text.includes('404 Not Found')) return [];
          return parseTeenxy(r.text); };
        const jobs=(DATA.merge[tid]||[term]).map(q=>()=>teenxyQ(q)).concat([
          ()=>fetchText('https://www.xvideos.com/?k='+quote(term)+'&p=0','https://www.xvideos.com/',{timeout:5}).then(t=>parseXv(t,'https://www.xvideos.com','XVideos')),
          ()=>fetchText('https://www.xvideos.com/?k='+quote(term)+'&p=1','https://www.xvideos.com/',{timeout:5}).then(t=>parseXv(t,'https://www.xvideos.com','XVideos')),
          ()=>fetchText('https://www.xnxx.com/search/'+quote(term)+'/0','https://www.xnxx.com/',{timeout:5}).then(t=>parseXv(t,'https://www.xnxx.com','XNXX')),
          ()=>fetchText('https://www.pornhub.com/video/search?search='+quote(term)+'&page=1','https://www.pornhub.com/',{ua:DUA,timeout:5}).then(t=>parsePh(t)),
          ()=>beegList(1,term.replace(/ /g,'-')),
          ()=>txxxList(1,term,false,'txxx.com','TXXX'),
        ]).concat([['eporner',1],['eporner',2],['pornone',1],['youporn',1],['redtube',1],['tube8',1],['thumbzilla',1]].map(([st,pg])=>()=>light(st,pg)));
        const parts=await parallel(jobs,6,8000,(out,done,ms)=>ms>3500&&out.reduce((s,x)=>s+(x?x.length:0),0)>170);
        const patRe=new RegExp(pat,'i'), seenName=new Set();
        for(const part of parts) for(const v of (part||[])){
          if(!patRe.test(v.vod_name||'')) continue;
          const k=(v.vod_name||'').toLowerCase().replace(/[^a-z0-9 ]/g,' ').replace(/\s+/g,' ').trim();
          if(k&&seenName.has(k)) continue; seenName.add(k); vids.push(v);
        }
      }
    } else if(DATA.merge[tid]){
      end=true;
      if(page<=1){
        const q=async qq=>{ const r=await fetchFull(HOST+'/search/'+quote(qq)+'/',HOST+'/',{});
          if(r.url.replace(/\/$/,'').endsWith('/404')||r.text.includes('404 Not Found')||r.text.includes('Best teens of the week')) return [];
          return parseTeenxy(r.text); };
        const parts=await parallel(DATA.merge[tid].map(x=>()=>q(x)),8,6000);
        for(const p of parts) if(p) vids=vids.concat(p);
      }
    } else { // teenxy
      const p=String(path||'search/Nikia').replace(/^\/|\/$/g,'');
      const url=page<=1?HOST+'/'+p+'/':HOST+'/'+p+'/'+page+'/';
      const r=await fetchFull(url,HOST+'/',{});
      if(r.status===404||r.url.replace(/\/$/,'').endsWith('/404')||r.text.includes('404 Not Found')||r.text.includes('Best teens of the week')){ vids=[]; end=true; }
      else if(page>1&&!r.url.replace(/\/$/,'').endsWith('/'+p+'/'+page)){ vids=[]; end=true; }
      else vids=parseTeenxy(r.text);
    }
  }catch(e){ vids=[]; }
  const seen=new Set(),seenPic=new Set(),uniq=[];
  for(const v of vids){
    if(seen.has(v.vod_id)) continue; seen.add(v.vod_id);
    const pic=v.vod_pic||'';
    if(pic&&seenPic.has(pic)) continue;
    if(pic) seenPic.add(pic);
    uniq.push(v);
  }
  vids=applyFilters(tid,site,path,uniq);
  let pagecount=999;
  if(site==='nikia'||DATA.merge[tid]||DATA.cold[tid]||tid==='cb|chinese') pagecount=1;
  if(tid==='cb|chinese') end=true;
  if(!vids.length) pagecount=end?Math.max(1,page-1):999;
  else if(page>1){
    const prev=cacheGet('cat|'+tid+'|'+(page-1),100000);
    if(prev&&prev.list&&prev.list.length){
      const prevIds=new Set(prev.list.map(v=>v.vod_id));
      if(vids.every(v=>prevIds.has(v.vod_id))){ vids=[]; pagecount=page-1; end=true; }
    }
  }
  return {list:vids,page,pagecount,_end:end,limit:60,total:vids.length?999999:0};
}
const inflight=new Map();
async function catUpstream(tid,upstream,force){
  const live=/^(cb|sc)\|/.test(tid), ttl=live?90:1200, key='cat|'+tid+'|'+upstream;
  const hit=cache.get(key), now=Date.now();
  if(hit&&now-hit[0]<ttl*1000&&(hit[1].list.length||!force)) return hit[1];
  if(hit&&now-hit[0]<(ttl+1800)*1000&&hit[1].list.length){
    if(!inflight.has(key)){ const p=categoryOnce(tid,upstream).then(r=>{ if(r.list.length) cachePut(key,r); inflight.delete(key); }).catch(()=>inflight.delete(key)); inflight.set(key,p); }
    return hit[1];
  }
  if(inflight.has(key)){
    await Promise.race([inflight.get(key),sleep(3500)]);
    const h2=cache.get(key); if(h2&&h2[1].list.length) return h2[1];
  }
  const t0=Date.now();
  const p=(async()=>{ let r=await categoryOnce(tid,upstream);
    if(!r.list.length&&!live&&Date.now()-t0<1200) r=await categoryOnce(tid,upstream);
    return r; })();
  inflight.set(key,p);
  let r; try{ r=await p; }finally{ inflight.delete(key); }
  if(r.list.length) cachePut(key,r);
  else cache.set(key,[Date.now()-(ttl-8)*1000,r]);
  return r;
}
const poolCache=new Map(), poolLocks=new Map(), groupPick=new Map();
function resolveTid(tid,extend){
  if(!String(tid||'').startsWith('group|')) return tid;
  const g=DATA.groups.find(x=>x.id===tid);
  const cats=g?g.cats:null;
  if(!cats) return 'teenxy|asian-porn';
  let want='';
  if(extend&&typeof extend==='object') want=extend.cat||'';
  else if(typeof extend==='string'&&extend){ try{ want=JSON.parse(extend).cat||''; }catch(e){ want=extend; } }
  if(/^\d+$/.test(String(want))&&+want<cats.length) return cats[+want][0];
  return cats.some(c=>c[0]===want)?want:cats[0][0];
}
async function categoryPageLocked(tid,pg,extend){
  tid=resolveTid(tid,extend);
  const page=Math.max(1,parseInt(pg)||1), PAGE=8, start=(page-1)*PAGE;
  const live=/^(cb|sc)\|/.test(tid);
  let st=live?null:poolCache.get(tid);
  let pool,seen,upstream,exhausted;
  if(st&&st.pool.length&&Date.now()-st.ts<600000){ pool=st.pool; seen=st.seen; upstream=st.upstream; exhausted=st.exhausted; }
  else { pool=[]; seen=new Set(); upstream=1; exhausted=false; }
  const tStart=Date.now(); let emptyStreak=0, didForce=false;
  while(!exhausted&&pool.length<=start+PAGE&&upstream<=80){
    let r=await catUpstream(tid,upstream);
    let lst=r.list||[];
    if(!lst.length&&!didForce&&Date.now()-tStart<5000&&(!r._end||(!pool.length&&page===1))){
      didForce=true; r=await catUpstream(tid,upstream,true); lst=r.list||[];
    }
    let added=0;
    for(const v of lst) if(!seen.has(v.vod_id)&&!isShort(v,tid)){ seen.add(v.vod_id); pool.push(v); added++; }
    const pc=r.pagecount||999; upstream++;
    if(r._end||(lst.length&&pc<999&&upstream-1>=pc)){ exhausted=true; break; }
    if(!lst.length){ if(++emptyStreak>=3) break; }
    else if(added===0){ if(++emptyStreak>=4) break; }
    else emptyStreak=0;
    if(pool.length>start+PAGE) break;
    if(Date.now()-tStart>9000&&pool.length>start) break;
    if(Date.now()-tStart>13000) break;
  }
  if(!live&&pool.length){
    if(poolCache.size>90){ let i=0; for(const k of poolCache.keys()){ poolCache.delete(k); if(++i>30) break; } }
    poolCache.set(tid,{ts:Date.now(),pool,seen,upstream,exhausted});
  }
  const slice=pool.slice(start,start+PAGE);
  const out=await shrinkList(slice,900);
  // 预取下一页上游+海报
  if(!exhausted&&pool.length<=start+PAGE*3) catUpstream(tid,upstream).catch(()=>{});
  return {list:out,page,pagecount:exhausted?Math.max(1,Math.ceil(pool.length/PAGE)):999,limit:PAGE,total:exhausted?pool.length:999999};
}
async function categoryPage(tid,pg,extend){
  const rt=resolveTid(tid,extend);
  const prev=poolLocks.get(rt)||Promise.resolve();
  let release; const cur=new Promise(r=>release=r);
  poolLocks.set(rt,prev.then(()=>cur));
  await prev;
  try{ return await categoryPageLocked(tid,pg,extend); }finally{ release(); }
}
function presetItems(items){
  const vids=(items||[]).map(i=>({vod_id:i[0],vod_name:i[1],vod_pic:i[2],vod_remarks:String(i[0]).includes('elitebabes.com')?'EliteBabes 预览4分钟':i[3]}))
    .filter(v=>!isShort(v));
  return shrinkList(vids,2200);
}
const presetRefreshed=new Map();
function presetRefresh(key,tid){
  if(Date.now()-(presetRefreshed.get(key)||0)<120000) return;
  presetRefreshed.set(key,Date.now());
  setTimeout(()=>{ catUpstream(tid,1,true).catch(()=>{}); },4000);
}
async function categoryContent(tid,pg,extend){
  pg=pg||1;
  if(String(tid||'').startsWith('group|')){
    let want='';
    if(extend&&typeof extend==='object') want=String(extend.cat||'');
    else if(typeof extend==='string'&&extend){ try{ want=String(JSON.parse(extend).cat||''); }catch(e){ want=extend; } }
    if(want===''||want==='0'){
      const g=DATA.groups.find(x=>x.id===tid), cats=g?(g.cats||[]):[];
      let tryCats=(tid==='group|site:cb'||tid==='group|site:sc')?cats.slice(0,2):cats.slice(0,4);
      if(tid==='group|asian') tryCats=cats.filter(c=>c[0]==='teenxy|asian-porn').concat(tryCats);
      const pick=groupPick.get(tid);
      if(pick) tryCats=tryCats.filter(c=>c[0]===pick).concat(tryCats.filter(c=>c[0]!==pick));
      const page=Math.max(1,parseInt(pg)||1);
      if(page===1){
        const pitems=(DATA.preset.groups||{})[tid]||[];
        if(pitems.length){
          const rtid=pitems[0].length>4?pitems[0][4]:(cats.length?cats[0][0]:tid);
          groupPick.set(tid,rtid); presetRefresh(tid,rtid);
          const lst=await presetItems(pitems);
          preparseFirst(lst);
          return {list:lst,page:1,pagecount:999,limit:8,total:999999};
        }
      }
      const deadline=Date.now()+(page>1?14000:12000);
      for(const [ct] of tryCats){
        if(Date.now()>deadline) break;
        try{ const r=await categoryPage(ct,pg,{}); if(r.list.length){ groupPick.set(tid,ct); return r; } }catch(e){}
      }
      return {list:[],page,pagecount:page>1?Math.max(1,page-1):1,limit:8,total:0};
    }
  }
  try{
    if(parseInt(pg)===1){
      for(const [gid,items] of Object.entries(DATA.preset.groups||{})){
        if(items.length&&items[0].length>4&&items[0][4]===tid){
          presetRefresh(gid,tid);
          const lst=await presetItems(items);
          preparseFirst(lst);
          return {list:lst,page:1,pagecount:999,limit:8,total:999999};
        }
      }
    }
  }catch(e){}
  return categoryPage(tid,pg,extend);
}
// ---- 首页 ----
async function homeListBuild(){
  const jobs=[
    ()=>fetchText(HOST+'/search/Nikia/').then(t=>parseTeenxy(t).filter(v=>(v.vod_name||'').toLowerCase().includes('nikia'))),
    ()=>fetchText('https://www.xvideos.com/?k=Nikia+WOWGIRLS&p=0','https://www.xvideos.com/').then(t=>parseXv(t,'https://www.xvideos.com','XVideos').filter(v=>(v.vod_name||'').toLowerCase().includes('nikia'))),
    ()=>fetchText(HOST+'/search/Nikia%20WOWGIRLS/').then(t=>parseTeenxy(t).filter(v=>(v.vod_name||'').toLowerCase().includes('nikia'))),
    ()=>fetchText(HOST+'/search/Nikia/new/').then(t=>parseTeenxy(t).filter(v=>(v.vod_name||'').toLowerCase().includes('nikia'))),
    ()=>fetchText('https://www.xvideos.com/?k=Nikia&p=0','https://www.xvideos.com/').then(t=>parseXv(t,'https://www.xvideos.com','XVideos').filter(v=>(v.vod_name||'').toLowerCase().includes('nikia'))),
    ()=>fetchText('https://www.porntrex.com/search/Nikia/','https://www.porntrex.com/',{timeout:4}).then(t=>parsePorntrex(t).filter(v=>(v.vod_name||'').toLowerCase().includes('nikia'))),
  ];
  const parts=await parallel(jobs,6,2250,(out,done,ms)=>{
    const n=out.reduce((s,x)=>s+(x?x.length:0),0);
    return ms>850&&n>=16&&(out[0]||out[1]);
  });
  const homeOk=v=>{ const name=(v.vod_name||'').toLowerCase(), sec=durSec(v.vod_remarks);
    return name.includes('nikia')&&!name.includes('promo')&&sec!=null&&sec>120&&!(sec>=478&&sec<=482)
      &&!String(v.vod_id||'').toLowerCase().includes('elitebabes')&&!(v.vod_remarks||'').includes('预览'); };
  let pool=[];
  for(const p of parts) if(p) pool=pool.concat(p.filter(homeOk));
  pool.sort((a,b)=>((String(a.vod_pic||'').includes('preview_360p')?1:0)-(String(b.vod_pic||'').includes('preview_360p')?1:0))
    ||(((a.vod_name||'').toLowerCase().includes('wowgirls')?0:1)-((b.vod_name||'').toLowerCase().includes('wowgirls')?0:1)));
  const out=[],seen=new Set(),seenPic=new Set();
  for(const v of pool){
    if(out.length>=10) break;
    if(!seen.has(v.vod_id)&&v.vod_pic&&!seenPic.has(v.vod_pic)){ seen.add(v.vod_id); seenPic.add(v.vod_pic); out.push(v); }
  }
  if(out.length<6){
    const hit=cache.get('cat|nikia|recommend|1');
    if(hit&&hit[1].list) for(const v of hit[1].list){
      if(!seen.has(v.vod_id)&&v.vod_pic&&homeOk(v)){ seen.add(v.vod_id); out.push(v); }
      if(out.length>=10) break;
    }
  }
  const pw=v=>{ const pic=v.vod_pic||''; return pic.includes('preview_360p')?3:(pic.includes('xvideos-cdn')||pic.includes('xnxx-cdn'))?2:pic.includes('pix-cdn77')?1:0; };
  return out.slice(0,4).concat(out.slice(4,10).sort((a,b)=>pw(a)-pw(b)));
}
let homeBuilding=null;
async function homeList(){
  const hit=cache.get('home');
  if(hit&&hit[1]&&hit[1].length){
    if(Date.now()-hit[0]>=600000&&!homeBuilding){
      homeBuilding=homeListBuild().then(v=>{ if(v.length) cachePut('home',v); homeBuilding=null; }).catch(()=>homeBuilding=null);
    }
    return shrinkList(hit[1],2000);
  }
  if(homeBuilding){ await Promise.race([homeBuilding,sleep(1000)]); const h2=cache.get('home'); if(h2&&h2[1].length) return shrinkList(h2[1],2000); }
  homeBuilding=(async()=>{ const v=await homeListBuild(); if(v.length) cachePut('home',v); return v; })();
  let val=[]; try{ val=await homeBuilding; }finally{ homeBuilding=null; }
  return shrinkList(val,2000);
}
async function homeVideo(){
  const items=DATA.preset.home||[];
  if(items.length){
    setTimeout(()=>{ homeList().catch(()=>{}); preparseFirst(items.slice(0,4).map(i=>({vod_id:i[0]}))); },2500);
    return {list:await presetItems(items)};
  }
  return {list:await homeList()};
}
function homeContent(){
  const classes=[],filters={};
  for(const g of DATA.groups){
    classes.push({type_id:g.id,type_name:g.name});
    if(g.cats){
      const label=n=>(g.id.startsWith('group|site:')&&n.startsWith(g.name+'·'))?n.slice(g.name.length+1):n;
      filters[g.id]=[{key:'cat',name:'分类',value:g.cats.map((c,i)=>({n:label(c[1]),v:String(i)}))}];
    }
  }
  return homeVideo().then(h=>({class:classes,filters,list:h.list}));
}
// ---- 详情 ----
function qualityLines(page){
  const p=page||'';
  if(p.startsWith('cb|')||p.startsWith('sc|')) return [['720P','720'],['1080P','1080'],['480P','480']];
  if(p.includes('sunporno.com')) return [['480P','480']];
  if(p.includes('xvideos.com')||p.includes('xnxx.com')) return [['480P','480'],['360P省流','360']];
  if(['txxx.com','hclips.com','upornia.com','hdzog.com','pornzog.com'].some(h=>p.includes(h))) return [['720P','720']];
  if(p.includes('aijiaox.com')) return [['正片单档','720']];
  if(p.includes('teenxy.com')) return [['正片单档','720']];
  if(p.includes('elitebabes.com')) return [['720P预览4分钟','720'],['360P预览','360']];
  if(p.includes('javtiful.com')||p.includes('123av.com')) return [['720P','720']];
  if(p.includes('sexvid.xxx')) return [['720P','720'],['480P','480']];
  if(p.includes('zbporn.com')) return [['720P','720'],['360P省流','360']];
  if(p.includes('koreanpornmovie.com')) return [['正片单档','720']];
  if(p.includes('porndig.com')) return [['720P','720'],['1080P','1080'],['540P省流','540']];
  if(p.includes('eporner.com')) return [['720P','720'],['480P','480']];
  if(p.includes('porntrex.com')) return [['720P','720'],['1080P','1080']];
  if(p.includes('pornone.com')) return [['720P官网档','720'],['1080P有才真','1080']];
  if(p.includes('empflix.com')) return [['官网单档','720']];
  if(p.includes('xhamster.com')) return [['720P','720'],['1080P有才真','1080'],['480P','480']];
  return [['720P','720'],['1080P','1080'],['480P','480']];
}
async function detailContent(ids){
  const page=(ids&&ids[0])||HOST+'/search/Nikia/';
  const dk='detail|'+page;
  const hit=cacheGet(dk,1200);
  if(hit){
    if(!page.startsWith('cb|')&&!page.startsWith('sc|')){
      try{ const part=hit.list[0].vod_play_url.split('$$$')[0], flag=hit.list[0].vod_play_from.split('$$$')[0];
        setTimeout(()=>playerContent(flag,part.split('$').slice(1).join('$')).catch(()=>{}),10); }catch(e){}
    }
    return hit;
  }
  let title='',pic='';
  if(page.startsWith('beeg|')) title='Beeg视频 '+page.slice(5);
  else if(page.startsWith('cb|')) title=page.slice(3)+' 直播间';
  else if(page.startsWith('sc|')) title=page.slice(3)+' 直播间';
  else if(picIdCache.has(page)||titleCache.has(page)){
    title=titleCache.get(page)||page.replace(/\/$/,'').split('/').pop().replace(/[-_]/g,' ').trim()||'视频';
    pic=picIdCache.get(page)||'';
  } else {
    title=page.replace(/\/$/,'').split('/').pop().replace(/[-_]/g,' ').trim()||'视频';
    try{
      const ua=(page.includes('pornhub.com')||page.includes('xhamster.com'))?DUA:UA;
      const text=(page.includes('xvideos.com')||page.includes('xnxx.com'))
        ?await fetchText(page,page,{ua,tries:2,marker:'setVideoHLS',timeout:3})
        :await fetchText(page,page,{ua,tries:1,minlen:2000,timeout:3});
      const t=String(text||'').match(/property="og:title" content="([^"]+)"/);
      if(t&&!blocked(t[1])) title=clean(t[1]);
      const pm=String(text||'').match(/property="og:image" content="([^"]+)"/);
      if(pm&&!pm[1].includes('.svg')) pic=pm[1].replace(/&amp;/g,'&');
    }catch(e){}
  }
  const lines=qualityLines(page);
  let site='';
  for(const [h,n] of [['aijiaox.com','爱交'],['teenxy.com','TEENXY'],['xvideos.com','XVideos'],['xnxx.com','XNXX'],['pornhub.com','Pornhub'],['porntrex.com','Porntrex'],['youporn.com','YouPorn'],['redtube.com','RedTube'],['tube8.com','Tube8'],['thumbzilla.com','Thumbzilla'],['xhamster.com','xHamster'],['elitebabes.com','EliteBabes'],['eporner.com','Eporner'],['empflix.com','EmpFlix'],['pornone.com','PornOne'],['sunporno.com','SunPorno'],['pornzog.com','PornZog'],['rule34video.com','Rule34'],['txxx.com','TXXX'],['hclips.com','HClips'],['upornia.com','Upornia'],['hdzog.com','HDZog'],['javtiful.com','Javtiful'],['123av.com','123AV'],['sexvid.xxx','Sexvid'],['zbporn.com','ZBPorn'],['koreanpornmovie.com','韩国粉嫩'],['porndig.com','PornDig']])
    if(page.includes(h)){ site=n; break; }
  if(page.startsWith('beeg|')) site='Beeg';
  const lineNames=lines.map(l=>l[0]).join('/');
  let detailPic=pic;
  if(!(detailPic.includes('/spider/baoyu/3/proxy/'))) detailPic=picOut(pic);
  if(page.includes('pornone.com')&&detailPic) detailPic=detailPic; // 已在shrink里升b档
  const res={list:[{
    vod_id:page,vod_name:title.slice(0,80),vod_pic:detailPic,
    vod_remarks:(site?site+' ':'')+lineNames+'可选',vod_actor:'',
    vod_content:'画质线路：'+lineNames+'（默认第一条720P/最高档，点上方线路切换画质；官网有哪档给哪档）',
    vod_play_from:lines.map(l=>l[0]).join('$$$'),
    vod_play_url:lines.map(l=>l[0]+'$'+page+'|'+l[1]).join('$$$'),
  }]};
  cachePut(dk,res);
  if(!page.startsWith('cb|')&&!page.startsWith('sc|')){
    const parts=res.list[0].vod_play_url.split('$$$'), flags=res.list[0].vod_play_from.split('$$$');
    setTimeout(async()=>{ for(let i=0;i<Math.min(2,parts.length);i++){ try{ await playerContent(flags[i]||flags[0],parts[i].split('$').slice(1).join('$')); }catch(e){} } },10);
  }
  return res;
}
// ---- 搜索 ----
async function searchContent(key,pg){
  key=String(key||'').trim();
  if(!key) return {list:[],page:1,pagecount:1,limit:60,total:0};
  let spage=Math.max(1,parseInt(pg)||1);
  if(spage>1){
    const all=cacheGet('search|'+key.toLowerCase(),300);
    if(all) return {list:all.slice((spage-1)*10,spage*10),page:spage,pagecount:Math.max(spage,Math.ceil(all.length/10)),limit:10,total:all.length};
    spage=1;
  }
  const enMap={'中国':'chinese','亚洲':'asian','日本':'japanese','韩国':'korean','泰国':'thai','麻豆':'madou','天美':'tianmei','糖心':'tangxin','探花':'chinese','自慰':'masturbation','女同':'lesbian','人妖':'shemale','双人':'couple','孕妇':'pregnant','丝袜':'stockings','按摩':'massage','自拍':'amateur','黑人':'ebony','俄罗斯':'russian'};
  const ekey=enMap[key]||key;
  const aijiaoMap={'麻豆':'madouchuanmei','麻豆传媒':'madouchuanmei','天美':'tianmeichuanmei','糖心':'tangxin','糖心Vlog':'tangxin','饼干姐姐':'bingganjiejie','玩偶姐姐':'hongkongdoll','中国':'tag:中国','亚洲':'tag:亚洲'};
  const aijiaoPath=aijiaoMap[key]||('tag:'+key);
  const jobTeenxy=async()=>{ const r=await fetchFull(HOST+'/search/'+quote(ekey)+'/',HOST+'/',{timeout:5});
    if(r.status===404||r.url.replace(/\/$/,'').endsWith('/404')||r.text.includes('404 Not Found')||r.text.includes('Best teens of the week')) return [];
    return parseTeenxy(r.text); };
  const jobTube=async site=>{ const [name,host]=TUBE[site];
    let text=await fetchText(tubeUrl(site,1,ekey),host+'/',{timeout:5,ua:site==='xhamster'?DUA:UA});
    let items=parseTube(text,site);
    if(!items.length&&site==='eporner'){ text=await fetchText('https://www.eporner.com/search/'+quote(ekey)+'/1/',host+'/',{timeout:5}); items=parseTube(text,site); }
    return items; };
  const jobTxxx=async(host,label)=>{
    const raw=await fetchText('https://'+host+'/api/videos2.php?params=86400/str/relevance/60/search..1.all..&s='+quote(key),'https://'+host+'/',{timeout:5});
    let data; try{ data=JSON.parse(raw); }catch(e){ return []; }
    const items=[];
    for(const v of (data.videos||[])){
      const title=clean(v.title||'');
      if(v.duration==='07:59'||v.duration==='08:00') continue;
      if(title&&!blocked(title)) items.push({vod_id:'https://'+host+'/videos/'+v.video_id+'/'+(v.dir||'')+'/',vod_name:title,vod_pic:v.scr||'',vod_remarks:(label+' '+(v.duration||'')).trim()});
    }
    return items; };
  const jobs=[
    async()=>{ const a=await aijiaoList(1,aijiaoPath); return a.length?a:aijiaoList(1,aijiaoPath); },
    jobTeenxy,
    ()=>fetchText('https://www.xvideos.com/?k='+quote(key)+'&p=0','https://www.xvideos.com/',{timeout:5}).then(t=>parseXv(t,'https://www.xvideos.com','XVideos')),
    ()=>fetchText('https://www.xnxx.com/search/'+quote(key)+'/0','https://www.xnxx.com/',{timeout:5}).then(t=>parseXv(t,'https://www.xnxx.com','XNXX')),
    ()=>fetchText('https://www.porntrex.com/search/'+quote(ekey)+'/','https://www.porntrex.com/',{timeout:5}).then(t=>parsePorntrex(t)),
    ()=>fetchText('https://www.pornhub.com/video/search?search='+quote(key)+'&page=1','https://www.pornhub.com/',{ua:DUA,timeout:5}).then(t=>parsePh(t)),
    ()=>beegList(1,ekey.toLowerCase().replace(/\s+/g,'-')),
    ()=>cbList(1,'search:'+ekey),
    ()=>scList(1,'search:'+ekey),
    ()=>javtifulList(1,'search?q='+quote(ekey)),
    ()=>av123List(1,'search?keyword='+quote(ekey)),
    ()=>sexvidList(1,'s/'+quote(ekey)),
    ()=>zbpornList(1,'search/'+quote(ekey)),
    ()=>koreanSearch(ekey),
    ()=>porndigList(1,'videos/s='+quote(ekey)),
  ].concat(Object.keys(TUBE).map(s=>()=>jobTube(s)))
   .concat([['txxx.com','TXXX'],['hclips.com','HClips'],['upornia.com','Upornia'],['hdzog.com','HDZog']].map(([h,l])=>()=>jobTxxx(h,l)));
  const results=await parallel(jobs,12,10000,(out,done,ms)=>done>=27||(done>=20&&ms>=7000));
  const parts=Array.from(results,r=>(r||[]).slice(0,12));
  if(process.env.BAOYU_DEBUG) console.log('search parts',parts.map(p=>p.length).join(','));
  const vids=[],seen=new Set(),seenPic=new Set();
  for(let idx=0;idx<12;idx++) for(const part of parts){
    if(idx>=part.length) continue;
    const v=part[idx];
    if(seen.has(v.vod_id)||isShort(v)) continue;
    const pic=v.vod_pic||'';
    if(pic&&seenPic.has(pic)) continue;
    seen.add(v.vod_id); if(pic) seenPic.add(pic); vids.push(v);
  }
  const out=await shrinkList(vids,600);
  cachePut('search|'+key.toLowerCase(),out);
  return {list:out.slice(0,10),page:1,pagecount:Math.max(1,Math.ceil(out.length/10)),limit:10,total:out.length};
}
// ---- 播放 ----
function wantOrder(quality){
  let q=parseInt(quality)||720;
  const tiers=[1080,720,540,480,360,240];
  return [q].concat(tiers.filter(x=>x<q)).concat(tiers.filter(x=>x>q).reverse()).map(String);
}
function pickVariant(masterUrl,masterText,quality){
  const variants=[],lines=String(masterText||'').split('\n');
  for(let i=0;i<lines.length;i++){
    if(lines[i].startsWith('#EXT-X-STREAM-INF')){
      const res=lines[i].match(/RESOLUTION=(\d+)x(\d+)/), name=lines[i].match(/NAME="?([^",]+)/);
      let height=res?Math.min(+res[1],+res[2]):0;
      if(!height&&name){ const nm=name[1].match(/(\d+)/); height=nm?+nm[1]:0; }
      for(let j=i+1;j<Math.min(i+3,lines.length);j++){
        const u=lines[j].trim();
        if(u&&!u.startsWith('#')){
          if(!/h265|hevc/i.test(u)) variants.push([height,new URL(u.replace(/\.av1\./i,'.h264.'),masterUrl).toString()]);
          break;
        }
      }
    }
  }
  if(!variants.length) return masterUrl;
  const want=parseInt(quality)||720;
  const exact=variants.filter(v=>v[0]===want);
  if(exact.length) return exact[0][1];
  const below=variants.filter(v=>v[0]>0&&v[0]<want).sort((a,b)=>b[0]-a[0]);
  if(below.length) return below[0][1];
  const above=variants.filter(v=>v[0]>want).sort((a,b)=>a[0]-b[0]);
  if(above.length) return above[0][1];
  return variants[variants.length-1][1];
}
async function directUrl(pageUrl,quality){
  quality=quality||'720';
  if(/\.(mp4|m3u8)(\?|$)/i.test(pageUrl)) return pageUrl;
  let text=await fetchRace(pageUrl,pageUrl,{minlen:2000,n:2});
  text=String(text||'').replace(/\\\//g,'/').replace(/&amp;/g,'&');
  const found=[];
  for(const pat of [/(?:file|src|url|video_url|source)\s*[:=]\s*["']([^"']+\.(?:mp4|m3u8)[^"']*)["']/gi,/["'](https?:\/\/[^"']+\.(?:mp4|m3u8)[^"']*)["']/gi]){
    for(const m of text.matchAll(pat)){
      let u=m[1].split(' ')[0].replace(/^["']|["']$/g,'').replace(/&#038;/g,'&');
      const low=u.toLowerCase();
      if(low.includes('.mp4/')&&!low.includes('.mp4/?')&&!low.includes('get_file')) continue;
      if(['preview','trailer','thumb','_fb.mp4','gallery','plain/rs:fit','.mp4.jpg'].some(w=>low.includes(w))) continue;
      if(/\.(jpg|png|webp)$/.test(low.split('?')[0])) continue;
      if(!found.includes(u)) found.push(u);
    }
  }
  if(!found.length) return '';
  found.sort((a,b)=>{
    const score=u=>(u.toLowerCase().includes('.m3u8')?-10:0)+(u.includes(quality)?-5:0);
    return score(a)-score(b)||b.length-a.length;
  });
  return found[0];
}
async function resolveGetfile(page,extract){
  for(let t=0;t<2;t++){
    const jar=newJar();
    try{
      let text;
      if(t===0) text=await fetchRace(page,page,{marker:'get_file'});
      else { const r=await reqRaw(page,{referer:page,jar,timeout:4}); text=r.text||''; }
      text=String(text||'').replace(/\\\//g,'/').replace(/&amp;/g,'&');
      const url=extract(text);
      if(!url) continue;
      const rr=await reqRaw(url,{referer:page,jar,timeout:4,redirect:'manual'});
      const loc=rr.headers.location||'';
      if(loc) return new URL(loc,url).toString();
      if(rr.status===200||rr.status===206) return url;
    }catch(e){}
  }
  return '';
}
async function xvPlay(page){
  let text=await fetchRace(page,page,{marker:'setVideoHLS'});
  text=String(text||'').replace(/\\\//g,'/');
  let m=text.match(/setVideoHLS\('([^']+)'\)/);
  if(m) return m[1];
  m=text.match(/(https?:\/\/[^\s"'<>]+\.m3u8[^\s"'<>]*)/);
  return m?m[1]:'';
}
async function phPlay(page,quality){
  let text=await fetchRace(page,page,{marker:'.m3u8',ua:DUA});
  text=String(text||'').replace(/\\\//g,'/').replace(/&amp;/g,'&');
  let urls=[...new Set([...text.matchAll(/https?:\/\/[^\s"'<>]+\.m3u8[^\s"'<>]*/g)].map(m=>m[0]))].filter(u=>!u.toLowerCase().includes('preview'));
  if(!urls.length) return '';
  for(const want of wantOrder(quality)){ const pick=urls.filter(u=>u.toUpperCase().includes(want+'P')); if(pick.length) return pick[0]; }
  return urls[0];
}
async function mgPlay(page,quality){
  async function one(){
    try{
      const jar=newJar();
      const r=await reqRaw(page,{referer:page,jar,timeout:4});
      const text=String(r.text||'').replace(/\\\//g,'/').replace(/&amp;/g,'&');
      const m=text.match(/mediaDefinitions?"?\s*:\s*(\[[\s\S]*?\])\s*[,}]/);
      if(!m) return '';
      const defs=JSON.parse(m[1]);
      let hop='';
      for(const d of defs) if(d.format==='hls'&&d.videoUrl){ hop=d.videoUrl; break; }
      if(!hop) for(const d of defs) if(d.videoUrl){ hop=d.videoUrl; break; }
      if(!hop) return '';
      hop=new URL(hop,page).toString();
      const rr=await reqRaw(hop,{referer:page,jar,timeout:4});
      let arr=JSON.parse(String(rr.text||'').replace(/\\\//g,'/'));
      if(!Array.isArray(arr)) arr=[arr];
      const cands=arr.filter(d=>d&&d.videoUrl).map(d=>[String(d.quality||d.height||''),d.videoUrl]);
      if(!cands.length) return '';
      for(const want of wantOrder(quality)) for(const [q,u] of cands) if(q===want) return new URL(u,page).toString();
      return new URL(cands[0][1],page).toString();
    }catch(e){ return ''; }
  }
  const rs=await parallel([one,one,one],3,9000,out=>out.some(x=>x));
  for(const u of rs) if(u) return u;
  // 兜底
  const text=String(await fetchRace(page,page,{marker:'mediaDefinition'})||'').replace(/\\\//g,'/').replace(/&amp;/g,'&');
  const m=text.match(/mediaDefinitions?"?\s*:\s*(\[[\s\S]*?\])\s*[,}]/);
  if(!m) return '';
  try{
    const defs=JSON.parse(m[1]); let hop='';
    for(const d of defs) if(d.format==='hls'&&d.videoUrl){ hop=d.videoUrl; break; }
    if(!hop) for(const d of defs) if(d.videoUrl){ hop=d.videoUrl; break; }
    if(!hop) return '';
    hop=new URL(hop,page).toString();
    const raw=await fetchText(hop,page,{tries:2});
    let arr; try{ arr=JSON.parse(String(raw||'').replace(/\\\//g,'/')); }catch(e){ return hop.includes('.m3u8')?hop:''; }
    if(!Array.isArray(arr)) arr=[arr];
    const cands=arr.filter(d=>d&&d.videoUrl).map(d=>[String(d.quality||''),d.videoUrl]);
    if(!cands.length) return '';
    for(const want of wantOrder(quality)) for(const [q,u] of cands) if(q===want) return new URL(u,page).toString();
    return new URL(cands[0][1],page).toString();
  }catch(e){ return ''; }
}
async function xhamsterPlay(page,quality){
  let text=String(await fetchRace(page,page,{marker:'.m3u8',ua:DUA})||'').replace(/\\\//g,'/');
  let masters=[...text.matchAll(/https:\/\/video-nss[a-z-]*\.xhcdn\.com\/[^"']+\.m3u8[^"']*/g)].map(m=>m[0].split(' ')[0].replace(/^["']|["']$/g,''));
  if(masters.length) return masters[0];
  let mp4=[...text.matchAll(/https:\/\/video[^"']*\.xhcdn\.com\/[^"']+\.mp4[^"']*/g)].map(m=>m[0]).filter(u=>!u.toLowerCase().includes('trailer')&&!u.toLowerCase().includes('thumb'));
  if(!mp4.length) return '';
  const h=u=>{ const mm=u.match(/(\d+)p\.h264\.mp4|\/(\d+)p\.mp4/); return mm?+(mm[1]||mm[2]):0; };
  mp4=[...new Set(mp4)].sort((a,b)=>h(b)-h(a));
  const want=parseInt(quality)||1080;
  for(const u of mp4) if(h(u)<=want) return u;
  return mp4[mp4.length-1];
}
async function rule34Play(page,quality){
  const extract=text=>{
    const urls=[...String(text).matchAll(/https:\/\/rule34video\.com\/get_file\/[^"']+?\.mp4\/\?v-acctoken=[^"']+/g)].map(m=>m[0]).filter(u=>!u.includes('_preview')&&!u.includes('download=true'));
    for(const want of wantOrder(quality)){ const pick=urls.filter(u=>u.includes('_'+want+'p')); if(pick.length) return pick[0]; }
    return urls[0]||'';
  };
  let last='';
  async function one(){
    const u=await resolveGetfile(page,extract);
    if(!u) return '';
    last=u;
    const r=await reqRaw(u,{referer:page,timeout:3,headers:{Range:'bytes=0-32767'}});
    return (r.status===200||r.status===206)?u:'';
  }
  const rs=await parallel([one,one,one],3,12000,out=>out.some(x=>x));
  for(const u of rs) if(u) return u;
  return last;
}
async function elitePlay(page,quality){
  let text=await fetchRace(page,page,{marker:'media.elitebabes.com'});
  if(!String(text||'').includes('media.elitebabes.com'))
    text=await fetchText(page,page,{tries:2,timeout:5,marker:'media.elitebabes.com'})||text;
  const pairs=[...String(text||'').matchAll(/(https:\/\/media\.elitebabes\.com\/videos\/[^"']+\.mp4\?ri=(\d+)k[^"']*)/g)].map(m=>[+m[2],m[1]]);
  if(!pairs.length) return '';
  const wantRi=(quality==='1080'||quality==='720')?2000:(quality==='480'||quality==='360')?500:250;
  const exact=pairs.filter(p=>p[0]===wantRi);
  const pick=exact.length?exact[0][1]:(wantRi>=2000?pairs.sort((a,b)=>b[0]-a[0])[0][1]:pairs.sort((a,b)=>Math.abs(a[0]-wantRi)-Math.abs(b[0]-wantRi))[0][1]);
  return pick.replace(/&amp;/g,'&').replace(/&#038;/g,'&').replace(/&#38;/g,'&');
}
async function epornerPlay(page,quality){
  const text=await fetchRace(page,page,{marker:'EP.video.player',minlen:50000});
  const vm=String(text||'').match(/EP\.video\.player\.vid\s*=\s*'(\w+)'/), hm=String(text||'').match(/EP\.video\.player\.hash\s*=\s*'([0-9a-f]{32})'/);
  if(!vm||!hm) return '';
  const h=hm[1];
  const b36=n=>{ const digs='0123456789abcdefghijklmnopqrstuvwxyz'; let out=''; while(n){ out=digs[n%36]+out; n=Math.floor(n/36); } return out||'0'; };
  const hash36=[0,8,16,24].map(i=>b36(parseInt(h.slice(i,i+8),16))).join('');
  const api='https://www.eporner.com/xhr/video/'+vm[1]+'?hash='+hash36+'&domain=www.eporner.com&pixelRatio=1&playerWidth=1280&playerHeight=720&fallback=false&embed=false&supportedFormats=hls,mp4&_='+Date.now();
  const raw=await fetchText(api,page,{headers:{'X-Requested-With':'XMLHttpRequest'},tries:2});
  let data; try{ data=JSON.parse(raw); }catch(e){ return ''; }
  const sources=data.sources||{}, mp4=sources.mp4||{};
  for(const want of wantOrder(quality)) for(const v of Object.values(mp4)) if(v&&String(v.labelShort||'').startsWith(want)) return v.src||'';
  let best='';
  for(const v of Object.values(mp4)) if(v&&v.src) best=v.src;
  if(best) return best;
  return ((sources.hls||{}).auto||{}).src||'';
}
async function empflixPlay(page,quality){
  const text=String(await fetchRace(page,page,{marker:'.mp4'})||'').replace(/\\\//g,'/').replace(/&amp;/g,'&');
  const pairs=[];
  for(const m of text.matchAll(/(https:\/\/[^"']*empflix\.com\/[^"']*?-(\d+)p\.mp4\?[^"']+)/g)){
    const url=m[1].split(' ')[0].replace(/^["']|["']$/g,'');
    if(!url.toLowerCase().includes('trailer')) pairs.push([+m[2],url]);
  }
  if(!pairs.length) return '';
  const want=parseInt(quality)||720;
  const exact=pairs.filter(p=>p[0]===want); if(exact.length) return exact[0][1];
  const below=pairs.filter(p=>p[0]<want).sort((a,b)=>b[0]-a[0]); if(below.length) return below[0][1];
  return pairs.sort((a,b)=>a[0]-b[0])[0][1];
}
async function pornonePlay(page,quality){
  const text=String(await fetchRace(page,page,{marker:'vid2'})||'').replace(/\\\//g,'/').replace(/&amp;/g,'&');
  const urls=[...text.matchAll(/https:\/\/s\d+\.pornone\.com\/vid2\/[^"']+?\.mp4[^"']*/g)].map(m=>m[0].split(' ')[0].replace(/^["']|["']$/g,''));
  if(!urls.length) return '';
  for(const want of [(quality==='1080'?'1920x1080':'720x'),'1920x1080','720x']){
    const pick=urls.filter(u=>u.includes(want)); if(pick.length) return pick[0];
  }
  return urls[0];
}
async function sunpornoPlay(page){
  return resolveGetfile(page,text=>{
    const m=String(text).match(/video_url\s*:\s*'(https:\/\/www\.sunporno\.com\/get_file\/[^']+)'/);
    if(m) return m[1];
    const urls=[...String(text).matchAll(/https:\/\/www\.sunporno\.com\/get_file\/[^"']+/g)].map(x=>x[0]).filter(u=>!u.includes('_preview')&&!u.includes('login'));
    return urls[0]||'';
  });
}
async function embedDirect(host,vid){
  const raw=await fetchRace('https://'+host+'/api/videofile.php?video_id='+vid+'&lifetime=8640000','https://'+host+'/',{marker:'video_url',n:2});
  let data; try{ data=JSON.parse(raw); }catch(e){ return ''; }
  const look={'Ѕ':'S','І':'I','Ј':'J','А':'A','В':'B','Е':'E','К':'K','М':'M','Н':'H','О':'O','Р':'P','С':'C','Т':'T','Х':'X','а':'a','е':'e','о':'o','р':'p','с':'c','у':'y','х':'x','~':'=',',':'+'};
  for(const f of (data||[])){
    const enc=f.video_url||''; if(!enc) continue;
    let dec;
    try{ dec=Buffer.from([...enc].map(ch=>look[ch]||ch).join(''),'base64').toString('utf8'); }catch(e){ continue; }
    dec=dec.replace('.mp4/>','.mp4/?');
    if(dec.startsWith('/get_file/')){
      const url='https://'+host+dec;
      try{
        const rr=await reqRaw(url,{referer:'https://'+host+'/',timeout:3,redirect:'manual'});
        const loc=rr.headers.location||'';
        if(loc.startsWith('http')) return loc;
        if(rr.status===200||rr.status===206) return url;
      }catch(e){}
      return url;
    }
  }
  return '';
}
async function pornzogPlay(page){
  const text=await fetchRace(page,page,{marker:'/embed/'});
  const m=String(text||'').match(/https:\/\/([a-z0-9.-]+)\/\/\/?embed\/(\d+)/);
  if(!m) return '';
  return embedDirect(m[1],m[2]);
}
async function txxxDirect(page){
  const m=page.match(/\/videos\/(\d+)\//), hm=page.match(/https?:\/\/([^/]+)\//);
  if(!m||!hm) return '';
  return embedDirect(hm[1],m[1]);
}
async function porntrexPlay(page,quality){
  for(let t=0;t<1;t++){
    const jar='main';  // tv165猫源:与fetchRace同main jar,令牌绑session
    try{
      let text;
      if(t===0){ const _pr=await reqRaw(page,{referer:'https://www.porntrex.com/',jar,timeout:4}); text=_pr.text||''; if(!text.includes('get_file')) text=await fetchRace(page,'https://www.porntrex.com/',{marker:'get_file',minlen:2000,n:2}); }  // tv165猫源:同jar防403
      else { const r=await reqRaw(page,{referer:'https://www.porntrex.com/',jar,timeout:4}); text=r.text||''; }
      text=String(text||'').replace(/\\\//g,'/').replace(/&amp;/g,'&');
      const mp4=[...text.matchAll(/https?:\/\/[^\s"'<>]+\.mp4[^\s"'<>]*/g)].map(m=>m[0].split(' ')[0].replace(/^["']|["']$/g,'')).filter(u=>!u.toLowerCase().includes('preview')&&u.includes('get_file'));
      if(!mp4.length) continue;
      let pick='';
      for(const want of wantOrder(quality)){ const c=mp4.filter(u=>u.includes('_'+want+'p')); if(c.length){ pick=c[0]; break; } }
      if(!pick) pick=mp4[mp4.length-1];
      const rr=await reqRaw(pick,{referer:page,jar,timeout:4,headers:{Range:'bytes=0-1023'}});
      if((rr.status===200||rr.status===206)&&rr.url.startsWith('http')) return rr.url;
      return pick;  // tv165猫源:验证跳链失败也给get_file,播放器带header跟跳,不等21秒parse1
    }catch(e){}
  }
  return '';
}
async function teenxyPlay(page){
  for(let t=0;t<2;t++){
    try{
      const _pr=await reqRaw(page,{referer:page,jar:'main',timeout:4});
      let text=String(_pr.text||'');
      if(!text.includes('get_file')) text=String(await fetchRace(page,page,{marker:'get_file',timeout:3})||'');
      text=text.split('\\/').join('/').replace(/&amp;/g,'&');
      const cands=[...text.matchAll(/["']([^"']*get_file[^"']*)["']/g)].map(m=>new URL(m[1],HOST+'/').toString()).filter(u=>!u.toLowerCase().includes('preview'));
      if(!cands.length) continue;
      return proxyUrl('hls',cands[0],'&ref='+encodeURIComponent(b64e(page)));
    }catch(e){}
  }
  return '';
}
async function beegPlay(fid){
  let raw=await fetchRace('https://store.externulls.com/video/play_url/'+fid,'https://beeg.com/',{marker:'.m3u8',n:2});
  let path=String(raw||'').trim().replace(/^["']|["']$/g,'');
  if(!path||(!path.includes('.m3u8')&&!path.includes('media=hls'))){
    raw=await fetchText('https://store.externulls.com/video/play_url/'+fid,'https://beeg.com/',{tries:2,timeout:5});
    path=String(raw||'').trim().replace(/^["']|["']$/g,'');
  }
  if(!path||(!path.includes('.m3u8')&&!path.includes('media=hls'))) return '';
  return path.startsWith('http')?path:'https://video.beeg.com/'+path.replace(/^\//,'');
}
function cbFilterMaster(masterUrl,text,quality){
  const lines=String(text||'').split('\n'),variants=[];
  for(let i=0;i<lines.length;i++) if(lines[i].startsWith('#EXT-X-STREAM-INF')){
    const res=lines[i].match(/RESOLUTION=(\d+)x(\d+)/);
    const height=res?Math.min(+res[1],+res[2]):0;
    for(let j=i+1;j<Math.min(i+3,lines.length);j++){ const u=lines[j].trim(); if(u&&!u.startsWith('#')){ variants.push([height,lines[i],new URL(u,masterUrl).toString()]); break; } }
  }
  if(!variants.length) return text;
  const want=parseInt(quality)||720;
  const exact=variants.filter(v=>v[0]===want), below=variants.filter(v=>v[0]>0&&v[0]<want).sort((a,b)=>b[0]-a[0]), above=variants.filter(v=>v[0]>want).sort((a,b)=>a[0]-b[0]);
  const pick=exact[0]||below[0]||above[0]||variants[variants.length-1];
  const out=['#EXTM3U','#EXT-X-VERSION:6','#EXT-X-INDEPENDENT-SEGMENTS'];
  for(const line of lines) if(line.startsWith('#EXT-X-MEDIA')&&line.includes('TYPE=AUDIO'))
    out.push(line.replace(/URI="([^"]+)"/,(m,u)=>'URI="'+new URL(u,masterUrl).toString()+'"'));
  out.push(pick[1],pick[2]);
  return out.join('\n')+'\n';
}
async function cbPlay(user,quality){
  let raw=await fetchText('https://chaturbate.com/get_edge_hls_url_ajax/','https://chaturbate.com/'+user+'/',{tries:2,data:{room_slug:user},headers:{'X-Requested-With':'XMLHttpRequest'}});
  let data; try{ data=JSON.parse(raw); }catch(e){ data={}; }
  if(!data.url){
    raw=await fetchText('https://chaturbate.global/get_edge_hls_url_ajax/','https://chaturbate.global/'+user+'/',{tries:1,timeout:8,data:{room_slug:user},headers:{'X-Requested-With':'XMLHttpRequest'}});
    try{ data=JSON.parse(raw); }catch(e){ return ''; }
  }
  const master=data.url||'';
  if(master&&master.includes('.m3u8'))
    return proxyUrl('cb',master,'&q='+(['1080','720','480'].includes(quality)?quality:'720'));
  return master;
}
async function scVariant(uid,quality){
  for(const suffix of ['com','org','net','media']){
    const master='https://edge-hls.doppiocdn.'+suffix+'/hls/'+uid+'/master/'+uid+'_auto.m3u8';
    const mtext=await fetchText(master,'https://stripchat.com/',{timeout:4});
    const psch=[...String(mtext||'').matchAll(/#EXT-X-MOUFLON:PSCH:v2:([^\s]+)/g)].map(m=>m[1]).filter(p=>DATA.scKeyMap[p]);
    for(const pkey of psch){
      const mt2=await fetchText(master+'?psch=v2&pkey='+pkey,'https://stripchat.com/',{timeout:4});
      const variants=[],lines=String(mt2||'').split('\n');
      for(let i=0;i<lines.length;i++) if(lines[i].startsWith('#EXT-X-STREAM-INF')){
        for(let j=i+1;j<Math.min(i+3,lines.length);j++){ const u=lines[j].trim(); if(u&&!u.startsWith('#')){ variants.push([lines[i],new URL(u,master).toString()]); break; } }
      }
      let vars=variants;
      if(!vars.length) vars=lines.filter(l=>l.trim().startsWith('http')).map(l=>['',l.trim()]);
      if(!vars.length) continue;
      let pick='';
      if(['1080','720','480','240'].includes(quality)) pick=(vars.find(v=>v[1].includes('_'+quality+'p'))||[])[1]||'';
      if(!pick){
        const height=pair=>{ const mm=pair[0].match(/RESOLUTION=(\d+)x(\d+)/); return mm?Math.min(+mm[1],+mm[2]):0; };
        const hs=vars.map(v=>[height(v),v[1]]).filter(x=>x[0]);
        if(hs.length&&['1080','720','480','240'].includes(quality)){
          const want=+quality, below=hs.filter(x=>x[0]<=want).sort((a,b)=>b[0]-a[0]);
          pick=below.length?below[0][1]:hs.sort((a,b)=>a[0]-b[0])[0][1];
        } else if(hs.length) pick=quality==='source'?hs.sort((a,b)=>b[0]-a[0])[0][1]:vars[0][1];
        else pick=vars[0][1];
      }
      const vtext=await fetchText(pick,'https://stripchat.com/',{timeout:4});
      if(vtext.includes('ADVERT')||!vtext.includes('MOUFLON:URI')) continue;
      return [pick,pkey];
    }
  }
  return ['',''];
}
function scDecryptToken(token,pdkey){
  let rev=[...token].reverse().join('');
  rev+='='.repeat((4-rev.length%4)%4);
  const data=Buffer.from(rev,'base64');
  const kh=crypto.createHash('sha256').update(pdkey).digest();
  return Buffer.from([...data].map((b,i)=>b^kh[i%32])).toString('utf8');
}
function scRewrite(text,pdkey){
  const out=[];
  for(const line of String(text||'').split('\n')){
    if(line.startsWith('#EXT-X-MOUFLON:URI:')){
      let uri=line.slice('#EXT-X-MOUFLON:URI:'.length);
      const m=uri.match(/_(\d+)_([^_]+)_(\d+)/);
      if(m){ try{ uri=uri.replace('_'+m[2]+'_','_'+scDecryptToken(m[2],pdkey)+'_'); }catch(e){} }
      out.push(uri);
    } else if(line.startsWith('#EXT-X-MOUFLON')||line.trim().endsWith('/media.mp4')) continue;
    else out.push(line);
  }
  return out.join('\n')+'\n';
}
async function scPlay(uid,quality){
  const [variant,pkey]=await scVariant(uid,quality);
  if(!variant) return '';
  return proxyUrl('sc',variant,'&pkey='+encodeURIComponent(pkey));
}
async function javtifulPlay(page){
  const m=String(page||'').match(/\/video\/(\d+)\//);
  if(!m) return '';
  const vid=m[1];
  const text=await fetchText(page,'https://javtiful.com/',{ua:DUA,timeout:8,marker:'ticket',tries:2});
  const tm=String(text||'').match(/"playback":\{"ticket":"([^"]+)"/);
  if(!tm) return '';
  const raw=await fetchText('https://javtiful.com/video/'+vid+'/playback',page,{ua:DUA,timeout:5,data:{ticket:tm[1]},headers:{'X-Requested-With':'XMLHttpRequest',Accept:'application/json'}});
  let src=''; try{ src=((JSON.parse(raw).sources||[{}])[0].src)||''; }catch(e){ return ''; }
  if(!src) return '';
  const url=src.startsWith('http')?src:'https://javtiful.com'+src;
  try{
    const r=await reqRaw(url,{ua:DUA,referer:page,timeout:4,method:'HEAD',redirect:'manual'});
    const loc=r.headers.location||'';
    if(loc.startsWith('http')) return loc;
  }catch(e){}
  return url;
}
async function av123Play(page){
  let text=await fetchText(page,'https://123av.com/en',{ua:DUA,timeout:5,marker:'episodes',tries:2});
  text=String(text||'').replace(/\\\\\//g,'/').replace(/\\\//g,'/').replace(/\\u0022/g,'"');
  const m=text.match(/"url":"(https:\/\/[^"]+\/e\/[A-Za-z0-9_]+)[^"]*"/);
  if(!m) return ['','https://123av.com/'];
  const embed=m[1], origin=embed.match(/^(https:\/\/[^/]+)/)[1], code=embed.replace(/\/$/,'').split('/').pop();
  const raw=await fetchText(origin+'/stream?id='+code,embed,{ua:DUA,timeout:5});
  let stream=''; try{ stream=((JSON.parse(raw).media||{}).stream)||''; }catch(e){}
  return [stream,embed];
}
async function kvsPlay(page,quality,home){
  let text=String(await fetchRace(page,home,{marker:'get_file',ua:DUA,n:2,timeout:4})||'').replace(/\\\//g,'/').replace(/&amp;/g,'&');
  let files=[...new Set([...text.matchAll(/https?:\/\/[^"']+\/get_file\/[^"']+\.mp4\/\?v-acctoken=[^"']+/g)].map(m=>m[0]))].sort();
  if(!files.length) files=[...new Set([...text.matchAll(/https?:\/\/[^"']+\/get_file\/[^"']+\.mp4\/[^"']*/g)].map(m=>m[0]))].sort();
  if(!files.length) return '';
  let pick=(files.find(u=>u.includes('_'+quality+'p.mp4')))||'';
  if(!pick&&(quality==='720'||quality==='1080')) pick=files.find(u=>!/_\d+p\.mp4/.test(u))||'';
  if(!pick) for(const want of wantOrder(quality)){ const c=files.find(u=>u.includes('_'+want+'p.mp4')); if(c){ pick=c; break; } }
  pick=pick||files[0];
  try{
    const r=await reqRaw(pick,{ua:DUA,referer:page,timeout:4,redirect:'manual'});
    const loc=r.headers.location||'';
    if(loc.startsWith('http')) return loc;
  }catch(e){}
  return pick;
}
async function koreanPlay(page){
  for(let t=0;t<2;t++){
    let text=String(await fetchText(page,'https://koreanpornmovie.com/',{ua:DUA,timeout:5,marker:'koreanporn.stream',tries:2})||'')
      .replace(/\\\//g,'/').replace(/&amp;/g,'&').replace(/&quot;/g,'"');
    let cand=[...text.matchAll(/https?:\/\/koreanporn\.stream\/[^"'<> ]+\.mp4/g)].map(m=>m[0]);
    if(cand.length) return cand[0];
    cand=[...text.matchAll(/https?:\/\/[^"'<> ]+\.mp4/g)].map(m=>m[0]).filter(u=>!u.includes('videopreview')&&!u.toLowerCase().includes('preview'));
    if(cand.length) return cand[0];
  }
  return '';
}
async function porndigPlay(page,quality){
  const text=await fetchRace(page,'https://www.porndig.com/',{marker:'videos.porndig.com/player',ua:DUA,n:2,timeout:5});
  const m=String(text||'').match(/(https:\/\/videos\.porndig\.com\/player\/index\/[^"' ]+)/);
  if(!m) return '';
  const player=m[1].replace(/&amp;/g,'&');
  let raw=String(await fetchText(player,page,{ua:DUA,timeout:5,tries:2})||'').replace(/\\\//g,'/').replace(/&amp;/g,'&');
  let pairs=[...raw.matchAll(/"src":"(https:\/\/video-cdn\.porndig\.com\/[^"]+\.mp4[^"]*)"[^}]*?"label":"(\d+)p"/g)].map(x=>[x[1],x[2]]);
  if(!pairs.length) pairs=[...raw.matchAll(/"label":"(\d+)p"[^}]*?"src":"(https:\/\/video-cdn\.porndig\.com\/[^"]+\.mp4[^"]*)"/g)].map(x=>[x[2],x[1]]);
  const cand={};
  for(const [u,q] of pairs){ if(u.toLowerCase().includes('av1')) continue; if(!cand[q]) cand[q]=u; }
  if(!Object.keys(cand).length) return '';
  for(const want of wantOrder(quality)) if(cand[want]) return cand[want];
  return cand[Object.keys(cand).sort((a,b)=>+a-+b).pop()];
}
async function aijiaoPlay(page){
  const slug=page.replace(/\/$/,'').split('/').pop();
  let text=await fetchText('https://aijiaox.com/embed/'+slug+'/','https://aijiaox.com/',{timeout:8,minlen:500});
  let mm=String(text||'').match(/data-video_id="(\d+)"/);
  if(!mm){ text=await fetchText(page,'https://aijiaox.com/',{timeout:8,minlen:5000}); mm=String(text||'').match(/data-video_id="(\d+)"/); }
  if(!mm) return '';
  async function post(){
    const jar=newJar();
    const r=await reqRaw('https://aijiaox.com/videos/'+mm[1]+'/playback',{
      jar,timeout:10,data:'{}',headers:{'User-Agent':UA,Referer:page,'Content-Type':'application/json',Accept:'application/json',Origin:'https://aijiaox.com'}});
    try{ const data=(JSON.parse(r.text).data)||{}; return (data.streams||{}).main||''; }catch(e){ return ''; }
  }
  const rs=await parallel([post,post,post],3,11000,out=>out.some(x=>x));
  for(const u of rs) if(u) return u;
  return '';
}
const playRefreshing=new Set();
async function playerContent(flag,id){
  let page=String(id||''), quality='720';
  const li=page.lastIndexOf('|');
  if(li>=0&&/^\d+$/.test(page.slice(li+1))){ quality=page.slice(li+1); page=page.slice(0,li); }
  const ck='play|'+page+'|'+quality;
  let hit=cacheGet(ck,600);
  if(hit&&hit.url&&!page.startsWith('cb|')&&!page.startsWith('sc|')&&!page.includes('javtiful.com')&&!page.includes('elitebabes.com')){
    if(!playRefreshing.has(ck)){ playRefreshing.add(ck);
      setTimeout(()=>{ cache.delete(ck); playerContent(flag,id).catch(()=>{}).finally(()=>playRefreshing.delete(ck)); },10); }
    return hit;
  }
  let url='',referer=page,ua=UA;
  try{
    if(page.startsWith('beeg|')){ url=await beegPlay(page.slice(5)); referer='https://beeg.com/'; }
    else if(page.startsWith('cb|')){ url=await cbPlay(page.slice(3),quality); referer='https://chaturbate.com/'; }
    else if(page.startsWith('sc|')){ url=await scPlay(page.slice(3),quality); referer='https://stripchat.com/'; }
    else if(page.includes('xvideos.com')||page.includes('xnxx.com')){
      const master=await xvPlay(page);
      if(master){
        const mtext=cacheGet('master|'+master,3600)||await fetchText(master,page,{timeout:3});
        if(mtext&&mtext.includes('#EXTM3U')){ cachePut('master|'+master,mtext); url=pickVariant(master,mtext,quality); }
        else url=master;
      }
    }
    else if(page.includes('pornhub.com')){ url=await phPlay(page,quality); ua=DUA; }
    else if(['youporn.com','redtube.com','tube8.com','thumbzilla.com'].some(h=>page.includes(h))) url=await mgPlay(page,quality);
    else if(page.includes('xhamster.com')){ ua=DUA; const got=await xhamsterPlay(page,quality);
      if(got&&got.includes('.m3u8')){
        const mtext=cacheGet('master|'+got,3600)||await fetchText(got,page,{ua:DUA,timeout:3});
        if(mtext&&mtext.includes('#EXTM3U')){ cachePut('master|'+got,mtext); url=pickVariant(got,mtext,quality); }
        else url=got;
      } else url=got;
    }
    else if(page.includes('rule34video.com')) url=await rule34Play(page,quality);
    else if(page.includes('elitebabes.com')) url=await elitePlay(page,quality);
    else if(page.includes('eporner.com')) url=await epornerPlay(page,quality);
    else if(page.includes('empflix.com')) url=await empflixPlay(page,quality);
    else if(page.includes('pornone.com')) url=await pornonePlay(page,quality);
    else if(page.includes('sunporno.com')) url=await sunpornoPlay(page);
    else if(page.includes('pornzog.com')) url=await pornzogPlay(page);
    else if(['txxx.com','hclips.com','upornia.com','hdzog.com'].some(h=>page.includes(h))) url=await txxxDirect(page);
    else if(page.includes('porntrex.com')) url=await porntrexPlay(page,quality);
    else if(page.includes('teenxy.com')){ url=await teenxyPlay(page);
      if(url&&url.includes('.m3u8')){
        const mtext=cacheGet('master|'+url,3600);
        if(mtext&&mtext.includes('#EXT-X-STREAM-INF')) url=pickVariant(url,mtext,quality);
      }
    }
    else if(page.includes('javtiful.com')){ ua=DUA; url=await javtifulPlay(page); }
    else if(page.includes('123av.com')){ ua=DUA; const [u,ref]=await av123Play(page); url=u; referer=ref; }
    else if(page.includes('sexvid.xxx')){ ua=DUA; url=await kvsPlay(page,quality,'https://www.sexvid.xxx/'); }
    else if(page.includes('zbporn.com')){ ua=DUA; url=await kvsPlay(page,quality,'https://zbporn.com/'); }
    else if(page.includes('koreanpornmovie.com')){ ua=DUA; url=await koreanPlay(page); }
    else if(page.includes('porndig.com')){ ua=DUA; url=await porndigPlay(page,quality); }
    else if(page.includes('aijiaox.com')){ url=await aijiaoPlay(page); referer='https://aijiaox.com/'; }
    else if(page.startsWith('http')) url=await directUrl(page,quality);
  }catch(e){ url=''; }
  if(url){
    const _fmt=(url.includes('.m3u8')||url.includes('media=hls')||url.includes('get_file')||url.includes('/proxy/hls'))?'application/vnd.apple.mpegurl':(url.includes('.mp4')?'video/mp4':undefined); const out={parse:0,url,header:{'User-Agent':ua,Referer:referer},format:_fmt};  // tv165猫源:HLS伪装mp4后缀须标format否则播放器当mp4播不了
    cachePut(ck,out); return out;
  }
  if(page.startsWith('http'))
    return {parse:1,url:page,header:{'User-Agent':ua,Referer:referer}};
  return {parse:0,url:'',header:{'User-Agent':UA,Referer:HOST+'/'}};
}
let preparseIdx=0;
function preparseFirst(vids){
  const ids=(vids||[]).map(v=>v.vod_id).filter(x=>x&&!x.startsWith('cb|')&&!x.startsWith('sc|')).slice(0,4);
  if(!ids.length) return;
  const mine=++preparseIdx;
  setTimeout(async()=>{
    for(const id of ids){
      if(mine!==preparseIdx) break;
      if(!cacheGet('play|'+id+'|720',600)){ try{ await playerContent('720P',id+'|720'); }catch(e){} }
    }
  },30);
}
// ---- 猫源 HTTP 服务 ----
const SITE_KEY='baoyu', SITE_NAME='鲍鱼tv4.0';
function configJson(full){
  const cfg={video:{sites:[{key:SITE_KEY,name:SITE_NAME,type:3,api:'/spider/'+SITE_KEY+'/3',searchable:1,quickSearch:1,filterable:1,changeable:0}],danmuSearchUrl:''},read:{sites:[]},comic:{sites:[]},music:{sites:[]},pan:{sites:[],alist:[]}};
  return cfg;
}
function sendJson(res,obj,status){
  const body=Buffer.from(JSON.stringify(obj),'utf8');
  res.writeHead(status||200,{'Content-Type':'application/json; charset=utf-8','Content-Length':body.length,'Access-Control-Allow-Origin':'*'});
  res.end(body);
}
async function handleProxy(kind,params,res){
  let url=params.get('url')||'';
  if(!url&&params.get('u')){ try{ url=Buffer.from(params.get('u'),'base64').toString('utf8'); }catch(e){} }
  if(!url){ res.writeHead(404); return res.end(); }
  if(kind==='pic'||kind==='img'){
    const ct=await picFetch(url,kind==='img');
    if(ct&&ct.status===200){ res.writeHead(200,{'Content-Type':ct.type,'Content-Length':ct.buffer.length,'Cache-Control':'public, max-age=604800','Access-Control-Allow-Origin':'*'}); return res.end(ct.buffer); }
    res.writeHead(302,{Location:url}); return res.end();
  }
  if(kind==='hls'){
    let ref=''; try{ ref=Buffer.from(params.get('ref')||'','base64').toString('utf8'); }catch(e){}
    let mr=await reqRaw(url,{referer:ref||url,jar:'main',timeout:6});
    if(!(mr.text||'').includes('#EXTM3U')&&ref){
      const pr=await reqRaw(ref,{referer:ref,jar:'main',timeout:4});
      const pt=String(pr.text||'').split('\\/').join('/');
      const cands=[...pt.matchAll(/["']([^"']*get_file[^"']*)["']/g)].map(m=>new URL(m[1],'https://teenxy.com/').toString()).filter(u=>!u.toLowerCase().includes('preview'));
      if(cands.length) mr=await reqRaw(cands[0],{referer:ref,jar:'main',timeout:6});
    }
    const text=mr.text||'';
    if(text.includes('#EXTM3U')){
      const body=Buffer.from(text,'utf8');
      res.writeHead(200,{'Content-Type':'application/vnd.apple.mpegurl','Content-Length':body.length,'Access-Control-Allow-Origin':'*'});
      return res.end(body);
    }
    if(mr.url&&mr.url!==url){ res.writeHead(302,{Location:mr.url}); return res.end(); }
    res.writeHead(mr.status||502); return res.end();
  }
  if(kind==='cb'){
    const q=params.get('q')||'720';
    const text=await fetchText(url,'https://chaturbate.com/',{timeout:6});
    if(text&&text.includes('#EXTM3U')){
      const body=Buffer.from(cbFilterMaster(url,text,q),'utf8');
      res.writeHead(200,{'Content-Type':'application/vnd.apple.mpegurl','Content-Length':body.length,'Access-Control-Allow-Origin':'*'});
      return res.end(body);
    }
    res.writeHead(302,{Location:url}); return res.end();
  }
  if(kind==='sc'){
    const pkey=params.get('pkey')||'';
    const text=await fetchText(url,'https://stripchat.com/',{timeout:6});
    if(text&&text.includes('#EXTM3U')){
      const pdkey=DATA.scKeyMap[pkey]||'';
      const body=Buffer.from(pdkey?scRewrite(text,pdkey):text,'utf8');
      res.writeHead(200,{'Content-Type':'application/vnd.apple.mpegurl','Content-Length':body.length,'Access-Control-Allow-Origin':'*'});
      return res.end(body);
    }
    res.writeHead(302,{Location:url}); return res.end();
  }
  res.writeHead(404); res.end();
}
async function route(req,res){
  const u=new URL(req.url,'http://127.0.0.1');
  const path=u.pathname.replace(/\/+$/,'')||'/';
  let params=new URLSearchParams(u.search);
  if(req.method==='POST'){
    const chunks=[]; for await(const c of req) chunks.push(c);
    const body=Buffer.concat(chunks).toString('utf8');
    if(body){
      try{ const j=JSON.parse(body); for(const [k,v] of Object.entries(j)) params.set(k,typeof v==='object'?JSON.stringify(v):String(v)); }
      catch(e){ for(const [k,v] of new URLSearchParams(body)) params.set(k,v); }
    }
  }
  const get=(...names)=>{ for(const n of names){ const v=params.get(n); if(v!=null&&v!=='') return v; } return ''; };
  try{
    if(path==='/'||path==='/check') return sendJson(res,{run:true,msg:'鲍鱼tv4.0猫源运行中',port:PORT});
    if(path==='/config') return sendJson(res,configJson(false));
    if(path==='/full-config') return sendJson(res,configJson(true));
    const prefix='/spider/'+SITE_KEY+'/3';
    if(path.startsWith(prefix)){
      const sub=path.slice(prefix.length);
      if(sub==='/init') return sendJson(res,{});
      if(sub==='/home') return sendJson(res,await homeContent());
      if(sub==='/category'){
        let extend=get('filters','filter','extend','ext');
        try{ extend=JSON.parse(extend||'{}'); }catch(e){ extend={}; }
        return sendJson(res,await categoryContent(get('id','tid'),parseInt(get('page','pg'))||1,extend));
      }
      if(sub==='/detail'){
        let ids=get('id','ids');
        try{ const p=JSON.parse(ids); if(Array.isArray(p)) ids=p[0]; }catch(e){}
        return sendJson(res,await detailContent([String(ids)]));
      }
      if(sub==='/play') return sendJson(res,await playerContent(get('flag'),get('id')));
      if(sub==='/search') return sendJson(res,await searchContent(get('wd','key','keyword'),parseInt(get('page','pg'))||1));
      if(sub.startsWith('/proxy/')) return handleProxy(sub.slice(7),params,res);
    }
    return sendJson(res,{error:'not found',path},404);
  }catch(e){
    return sendJson(res,{error:String(e&&e.message||e)},500);
  }
}
const _handler=(req,res)=>{ route(req,res).catch(()=>{ try{ res.writeHead(500); res.end(); }catch(e){} }); };
const server=(typeof globalThis!=='undefined'&&typeof globalThis.catServerFactory==='function')?globalThis.catServerFactory(_handler):http.createServer(_handler);
// CatPaw/猫源标准接口: 客户端 require 本文件后调用 exports.start(config) / exports.stop()
// config 是 index.config.js 导出的对象(也兼容数字端口/JSON字符串/无参), 端口默认9988。
let startPromise=null;
function pickPort(config){
  if(typeof config==='number'&&config>0) return config;
  if(typeof config==='string'){ try{ return pickPort(JSON.parse(config)); }catch(e){ const n=parseInt(config); return n>0?n:9988; } }
  if(config&&typeof config==='object'){
    if(config.default&&typeof config.default==='object') config=config.default;
    const cands=[config.port,config.PORT,config.serverPort,config.listenPort,
      config.server&&config.server.port,config.http&&config.http.port];
    for(const c of cands){ const n=parseInt(c); if(n>0&&n<65536) return n; }
  }
  return parseInt(process.env.PORT)||9988;
}
async function start(config){
  if(server.listening) return server;
  if(startPromise) return startPromise;
  PORT=pickPort(config);
  startPromise=new Promise((resolve,reject)=>{
    const onError=e=>{
      if(e.code==='EADDRINUSE'&&PORT<10050){ PORT++; server.listen(PORT,'127.0.0.1'); return; }
      startPromise=null; reject(e);
    };
    server.once('error',onError);
    server.listen(PORT,'127.0.0.1',()=>{
      server.removeListener('error',onError);
      try{ console.log('鲍鱼tv4.0猫源 http://127.0.0.1:'+PORT+'/config'); }catch(e){}
      resolve(server);
    });
  });
  return startPromise;
}
async function stop(){
  startPromise=null;
  if(!server.listening) return true;
  return new Promise(resolve=>{ try{ if(server.closeAllConnections) server.closeAllConnections(); server.close(()=>resolve(true)); setTimeout(()=>resolve(true),2000).unref(); }catch(e){ resolve(true); } });
}
// 只有直接 node index.js 运行时才自动启动; 被客户端 require 时等 start(config) 调用
if(typeof require!=='undefined'&&typeof module!=='undefined'&&require.main===module)
  start(parseInt(process.env.PORT)||9988).catch(e=>{ console.error(e); process.exit(1); });
if(typeof module!=='undefined'&&module.exports)
  module.exports={start,stop};
