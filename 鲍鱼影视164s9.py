# tv164s9加站TeenPorn同类活站PornyTeen(基于164s8,其他不动):老板点名TeenPorn,实测teenporn.com已死跳fuckcams付费直播(无免费正片),teenporn.tv跳Jerkmate付费,换同类活站PornyTeen(年轻成年模特与TEENXY同路子,官网明示18/19成年)。实测免费正片:分类24条/页时长多10-39分钟,详情cdn直链mp4裸拉206/seek206,ffprobe抽3条2条真1280x720 h264+aac正片17-28分钟/1条老片512x384源低清如实,官网单文件无多档线路标正片单档不虚标1080。28分类排现有最后(924->952分类,36->37分组),左边小窗亚洲/日本/韩国/泰国在前,预置首屏8条亚洲进站必有片,懒加载不进后台预热不拉前面站,海报cdn整页等齐候选只本页8张。924旧分类/资源/画质/排序不动,164s8保留回退。
# tv164s8深攻123AV+PornDoe(基于164s7,其他不动):真机123AV组没有影片。根因:123AV/PornDoe等后排站无预置首屏(预置只到Stripchat),冷进站=上游抓取(tries2x5秒)+海报s720大图16候选等齐6秒,本地组页实测9.88秒,手机慢网超壳子耐心就空;前面站有预置秒出。修:两站补预置首屏8条进站必有片(后台刷新更新)、123AV海报s720改s540(实测64-85KB清晰档,720档101-136KB)、分类候选只抓本页8张等齐预算6->3.2秒、抓页改2路竞速3秒封顶、解析加兜底。PornDoe播放:CDN77令牌绑抽链IP,本地出口IP轮换裸拉403实锤,手机抽链与播放IP家族不一致也会403;改播放时先探HLS清单,通了走本地代理转发清单+分片(抽链与拉流同为spider同IP同Referer),不通回直给mp4;播放缓存600->180秒防IP变令牌失效。924分类36分组/资源/画质不动。
# tv164s7攻破5站播放(基于164s6,其他不动):EmpFlix解析超时无重试改竞速+单路重试;Rule34本地DDoS-Guard拦机房IP(wrongip503)+代理自签证书,抓页SSL失败对该站verify=False重试,播放改同session抓详情+跟302拿终址(旧竞速session与共享session错配令牌绑cookie裸拉403);123AV选档抓master误用详情页Referer被403改用embed Referer直出variant,解析失败重试一次;Sexvid/ZBPorn get_file令牌绑kt_acctoken cookie,旧版竞速抓页后换session跟跳403还把get_file裸链给壳子,改同session抓详情+跟302到CDN终址,403换新session重试,绝不裸给get_file;PornDoe service接口同URL被600秒页面缓存串片(不同视频出同一流)+令牌绑IP,改service不缓存现抽+校验link对版重试,改用mp4真档720/480直链(旧hls多一跳)。924分类36分组/资源/海报/画质不动。
# tv164s6海报黑框/逐张蹦/滑动转圈/起播压速(基于164s5):真机09:47 RedTube/PornZog/Pornhub整页黑框、RedTube后海报一个个蹦、滑动转圈慢。根因实测:预置首屏MG签名海报validto已过期(RedTube过期32.7h/Thumbzilla32.7h/PH9.8h/Tube8+YouPorn13.3h)裸拉410,未签名ei.phncdn200与截图只有个别出一致;等海报等满16候选才出(8张齐也等满预算);PornZog tn1图床https超时http0.6秒200;XVideos海报THUMBNUM占位404;KVS图床12路并发超时风暴。修:预置签名过期/临期不用预置改新鲜抓上游整页、候选8张齐即出整页、海报失败换UA/去Referer/备用主机重试、慢图床限4路、PornZog图走http、THUMBNUM换15号图、下一页预取提前+下页海报6路、后台备页不等满海报不堵滑动锁。起播:预解析延后缩短+详情/播放竞速超时收紧,逐站数字公告。924分类36分组/资源/画质不动。
# tv164s5 Lesbian8播放深修(基于164s4,其他站不动):老板真机反馈Lesbian8播放不了。根因实测:video_url是get_file令牌链,绑kt_acctoken cookie(IP),164s4直给壳子播放器无cookie裸拉403(实测3条全403,带cookie同session 302);修:同session抓详情+跟302到media*.lesbian8.com/remote_control.php终址再给壳子(终址裸拉无cookie/无Referer实测206 video/mp4,seek 8M 206,moov在头fMP4,ffprobe首2MB真1280x720 h264+aac正片约14分钟),终址加&x=.mp4后缀+format标video/mp4防壳子嗅探不认remote_control.php。详情不走600秒页面缓存防令牌与cookie错配,403换新session重试一次。924分类36分组/资源/海报/其他站全不动。
# -*- coding: utf-8 -*-
# tv164s4 Lesbian8海报+播放主修(基于164s3,其他站不动):老板反馈Lesbian8海报慢。根因实测:该站主机限并发,12路海报并行大面积超时(本地164s3分类等齐预算到海报0/8齐),4路约0.45-0.7秒/张;抓分类/详情3路竞速+预解析3路x竞速3=同主机9路抢,起播解析本地11.63秒失败parse1。修:Lesbian8海报调度限4路(其他站仍12路)、海报超时换无www主机重试一次、分类/搜索/详情单路抓不竞速、预解析Lesbian8串行1路、播放解析失败单路重试。924分类36分组/资源/画质单档HD/其他站全不动。
# tv164s3换站(基于164s2,老板定Elite换纯女同站Lesbian8放Elite原位置):去掉EliteBabes预览站(16分类官网只有3-6分钟预览正片付费),换Lesbian8女同站28分类含亚洲/日本/韩国/中国/泰国,左边小窗分类齐全,懒加载不进后台预热不拉其他站。海报优化:官网320x180小图约9KB整页8张并行预取一口气出,不走大图转换。标题过滤男女垃圾保女同。官网单档HD流(video_url实测可播),不虚标1080/多档。924分类36分组,其他站资源/打开/海报整页/滑动/起播保164s2。
# tv164s2海报整页齐+起播/滑动/打开深修(基于164s):真机海报逐张蹦/起播慢/下滑转圈/打开慢。根因实测:等海报预算1.6+0.8秒到就出列表且7/8齐0.9秒提前出,慢图没进缓存壳子逐张等;KVS preview大图82-197KB/xHamster1280档56-166KB/Elite800档45-107KB;24路海报+下页预取+预解析抢手机带宽(home2.47秒海报0/10);Nikia预置p1后p2冷建池7.4秒转圈。修:海报等齐才出+慢图与下页已齐图换位(慢图不丢挪下页),大图降清晰中档(xHamster640/Elite600/Beeg640/EmpFlix640),海报12路当前页独占下页/后台让路,预解析等海报齐再跑,翻页提前备下一页列表+海报,起播前景独占带宽。912分类36分组/资源/画质真档不动。
# tv164s加站PornDoe+YouJizz(老板点名po/yo,TNAFlix不要):两站各28分类排现有856最后共912分类,左边小窗同前,新站懒加载不进后台预热不拉前面站速度。PornDoe官网实测:分类30条/页海报390x219,详情service接口出hls真档720/480/240,1080是注册门槛(type=link)不给1080线不虚标,搜索本地被CF拦如实;YouJizz分类24条/页海报1280x720大图,详情dataEncodings真档720/480/360部分片1080,1080有才真。短片≤120剔除。内部拉文件不用慢线,直连走gh-proxy同164。
# tv164s起播深修(基于164同版292378字节):老板说164起播龟速。慢因实测:预解析只前4条且首页延后2.5+0.4秒才跑/分类翻页不预解析/预解析过永不重预解析播放缓存过期后冷解析/详情预解析两线串行/后台海报预热+首页6路刷新+预置刷新与点播抢带宽(本地首页点播17秒parse1,隔离同条1.25秒)/各站超时串行叠加(爱交8+8+11秒,MG竞速9秒+兜底,Rule34竞速12秒,韩国2x2x5秒)/master已抓不缓存variant重抓一跳/播放缓存与海报分类共用520条池被挤掉。修:预解析扩到整页8条+首页10条+搜索+翻页,最新批优先旧批让路,300秒强制刷新直链;详情打开即并行预解析全部画质线(默认720优先);点详情/播放前景优先暂停后台预热并撤下页/后台海报队列;各站起播超时封顶快速失败换路;竞速session复用保连接;播放直链独立缓存600秒;master/variant抓过入缓存不重抓。画质:可切换,官网真有哪档给哪档,720真720/1080真1080不虚标(未知站改单档,直播/xHamster/PornOne1080有才真如实标)。856分类32站/排序/首页10条Nikia/海报切换滑动分类资源/短片封顶剔除/Elite预览标注全不动。
# tv164首页换Nikia正片:老板选首页换成Nikia正片。只改首页/推荐:预置首屏10条全Nikia正片(9条TEENXY Nikia 12:27-16:32+Porntrex Nikia ffprobe实测3610秒720,小图靠前),首页池6路全Nikia源(TEENXY Nikia三搜+XVideos Nikia两搜+Porntrex Nikia),只收标题含Nikia/时长已知>120秒/非8:00封顶/非EliteBabes预览/非PROMO,小海报优先补满10条。856分类/32站/左边排序Nikia·推荐→TEENXY→亚洲/首页秒加载/切换秒加载/海报秒出/播放/起播预解析代码不动。付费不攻。
# tv163短片/封顶/直播声音/画质虚标/首页预览大修:老板定只修这些其他不动,首页秒加载/播放速度/切换海报秒出全保住。修:XVideos sec格式短片漏过滤+Rule34取消豁免,全站≤120秒剔除补正片;8:00封顶站(HClips/Upornia/HDZog/EmpFlix/PornZog/PornDig/TXXX/TEENXY/Nikia/Sexvid)ffprobe验流真720约8分钟非造假但按封顶短片剔除补长正片;Nikia池化页空因28路并发连接饱和,降8路+早出复测8/8/6;TEENXY冷门国家薄分类跨站补同国家正片标题含国家词不混;预置首屏短片/封顶换正片。直播:Chaturbate音频单独EXT-X-MEDIA轨旧版只给视频轨=没声音,改代理过滤master带音频轨ffprobe实测aac双声道+720;Stripchat流实测含AAC双声道。画质ffprobe逐站验虚标:Beeg master带错Referer被拦回自适应假档已修真720/1080/480;xHamster variant全av1被排除回master,换h264同档真720/480,1080部分片才有标有才真;EmpFlix官网单文件480x268/480x360旧三线同流虚标改官网单档;TEENXY 360线与720同流删假省流改正片单档;PornOne 720线=720x406官网档/1080部分片有标有才真。EliteBabes预览混首页推荐点开嗅探超时无法播放:首页预置+首页池移除Elite预览补TEENXY正片,分类里预览提取失败重试+嗅探失败结果不缓存防毒死420秒,实测分类预览parse0直出mp4;正片付费不攻如实标预览4分钟。起播再提速:预置首屏/首页前4条预解析(旧版预置首屏没预解析点开现抓),预解析延后1秒改0.4秒2路并行,TEENXY已抓master入缓存选档不重复抓,详情缓存命中也预解析默认线,实测预解析后点播0.0秒命中;首页/切换/海报速度不动。分类856左边排序/资源不动。
# tv162加站koreanpornmovie+porndig:老板选韩国站+porndig都加。实测韩国站WordPress结构首页75条/页海报1222x660大图、详情直出koreanporn.stream mp4真1280x720正片60-75分钟720单档、站内?s=搜索空故搜索绕tag/标题过滤、起播重试;porndig频道36条/页海报升640x360、详情二跳player页抽h264多档(360/540/720/1080,官网有哪档给哪档不虚标480)、搜索走/videos/s=kw。两站各28分类排现有800后面(站组排最后,亚洲/颜值筛选靠后),左边小窗分组筛选跟前面一样,韩国粉嫩/亚洲粉嫩优先。现有资源/排序/首页/滑动不动。
# tv161加站sexvid+zbporn+滑动优化:老板让剩下两个加上。实测sexvid分类40条/页海报428x241、get_file带v-acctoken分720p/480p真档(tkhd1280x720/853x480,mvhd时长对备注),官网多8分钟短片故分类走duration最长排序池(亚洲12-15分钟/日本9-12分钟起)时长备注如实;zbporn分类48条/页搜索60条/页海报396x297、get_file主档新片真1280x720老日本片源424x238如实、360p省流档。两站各28分类排现有744后面(站组排最后,亚洲/颜值筛选靠后),左边小窗分组筛选跟前面一样,搜索并入全站。滑动优化:海报缓存1500->2500/标题图缓存600->1200/分类池缓存60->90类不淘汰、下一页预取2页->3页且预取通道6->8路、补上游阈值剩6页->8页提前备货、列表等海报2.0秒封顶改7/8齐且等满0.9秒先出(缺图代理在飞加入不重抓不逐张蹦)、sexvid/zbporn海报不走KVS preview大图转换(sexvid preview实测700KB一张会拖滑动,保留428x241/396x297源图)。现有资源/排序/首页不动。
# tv160加站javtiful+123av:老板选加两站粉嫩日本女优正片。实测javtiful分类/女优/搜索页23-24条/页、海报512x288、POST /video/id/playback带ticket换720p单档mp4(302跳R2,ffprobe1280x720/7439秒正片);123av分类/女优/搜索12条/页、海报icdn s720档720x484、详情embed换/stream?id=出m3u8单档1280x720(分片总时长10518秒正片,播放须带embed Referer否则CF拦)。两站分类排现有688后面(站组排最后,亚洲/颜值筛选靠后),左边小窗分组+筛选跟前面站一样,画质720单档如实标,搜索并入全站搜索。现有资源/排序/首页秒进不动。
# tv159泰国补量+薄分类:老板截图问TEENXY泰国就这点视频吗。实测官网search/thai只有1页39条、标题含Thai过滤27条,第2页404;20个多关键词(thailand/thai girl/babe/beauty/may thai等)全是27子集零新增,官网泰国真总量就27。补:TEENXY泰国搜索改跨站泰国合并池(TEENXY27优先+XV/XNXX/PH/Beeg/Eporner/PornOne/TXXX/HClips/Upornia/HDZog/YouPorn/RedTube/Tube8/Thumbzilla/SunPorno/EmpFlix泰国搜索各1-3页,标题必须含thai/thailand/泰文才收不混其他国家,同名去重,备注标站名)。全688分类扫薄(低并发重扫假空):真一页薄=TEENXY冷门国家合并池1-15条(哈萨克/斯里兰卡/白俄/斯洛伐克/丹麦/阿富汗各1,土耳其/瑞典/古巴/爱尔兰/南非/波多黎各各2,菲律宾/越南/澳大利亚各3等,官网扩词实测零增益如实),精选搜索扩词补量:泰国精选12->23/中国精选12->16/英国精选11->22/日本精选25->48/俄罗斯精选16->37(加girl/model/amateur/may thai等词)。分类688左边排序/三档线/正片时长/海报整页齐/首页秒进不动。
# tv158假片换正片:老板反馈部分视频就4分钟+截图EliteBabes总时长4:00带SEXART水印。全站逐个抽样3条ffprobe实测:EliteBabes全237-241秒=官网4分钟预览(正片MetArt/SexArt付费,改档403攻不破)如实标预览4分钟不冒充;HClips/Upornia/HDZog最新池95%恰7:59-8:00封顶短片(官网API实测)换most-commented正片池+剔封顶条,亚洲/搜索剔封顶留正片;EmpFlix/PornZog个别8:00封顶剔除;2分钟内短上传剔除(Rule34/直播保留);时长备注截断12字改24字。其他站实测正片:TEENXY9:59-17:35/爱交25-46分/Porntrex24-46分/XV10-16分/XNXX13-23分/PH9-25分/YP12-15分/RedTube13-17分/Beeg25-34分/Eporner8-45分/SunPorno23-28分/PornOne8-30分/TXXX5-19分真时长/xHamster6-8分官网短上传。分类688左边排序/三档线/海报整页齐/首页秒进不动。
# tv157画质线路显示+Nikia海报单攻:老板真机156没看见画质选择(截图Nikia TEENXY只有720P一条,官网最高720单线本对)+Nikia海报慢。实测详情多线站格式在(Pornhub/Beeg/EmpFlix三线$$$),修:线路名简化纯720P/1080P/480P(去站名前缀·,防壳子不认),TEENXY加360P省流线(master360/720真档)、XVideos/XNXX加360P省流(最高480),详情remarks/content标明可选线路;单线站如实:KVS正片单档720/SunPorno480单档/爱交正片单档。Nikia慢因实锤:_preset_refresh后台28路抓合并池抢带宽/连接,海报预取饿死(冷测3.44秒0/8缓存,关刷新1.29秒8/8);修刷新延后4秒+降后台优先级,init同时预取首页+Nikia预置海报,海报首抓超时放宽(2,3)。分类688左边排序/资源/海报画质不动。
# tv156三档画质+海报大图+首页整齐:老板定下1080/720/480可选(默认720)。逐站官网实测档位:真1080有Pornhub/YouPorn/RedTube/Tube8/Thumbzilla/xHamster/Beeg/EmpFlix/Porntrex/Rule34/PornOne(1920x1080实测);Eporner最高720有480;TEENXY最高720(360/720 master);EliteBabes720/360;KVS系(TXXX/HClips/Upornia/HDZog/PornZog)正片单档真720;XVideos/XNXX最高480;SunPorno480单档;爱交正片单档;直播CB/SC按房间档选720/1080/480。没有的档不给线不虚标,选档中央解析+预解析720后顺带预解析1080。海报:xHamster改官网imageURL1280x720(旧thumbURL526x298签名改尺寸403)、EliteBabes masonry_800x450(旧600);PH320/MG384-416签名小图改尺寸403、TEENXY300/XV368源图上限如实。首页/预置等海报全齐再出(预算加长+缺图重排),整页齐不逐张蹦。分类688左边排序/资源不动。
# tv155画质深修:老板真机反馈模糊+定下播放固定720。慢因/糊因=tv153起播少一跳把master直给播放器自适应,壳子从最低档(240/360)起播显得像假720。改全站固定选720档(没有720选最高不超过720的真实档并如实标注480/单档,不虚标),master中央选档解析(小文件快抓+缓存,预解析照常),起播保持快。海报原图不动,分类688左边排序/打开立马出不动。
# tv154海报再深修:真机Nikia/颜值高海报单张86-118KB大图无小档(实测_1.jpg404),切换列表等海报1.3秒=骨架屏等gh-proxy1-2秒+黑占位逐张出;改列表等海报上限0.65秒够半数0.35秒就出(预取已最高优先在飞,壳子请求加入在飞不重抓),海报24路并行当前页独占/下页6/后台1,进站后台预热暂停20秒不抢带宽,前3分组(Nikia/TEENXY/颜值)启动即预热大图,图片超时放宽单次(1.2,3)防真机失败重试翻倍,海报缓存600扩1500/映射4000不清零,下两页海报一并预取。画质/分类688/排序/资源不动。
# tv153海报+起播深修:实测直连海报单张中位约1.5秒/一页墙钟1-4.9秒且tv152直连图根本没预取,壳子切换分类冷启动逐张等CDN=慢主因;改全站海报走本地代理16路并行预取(当前页>下页>后台),当前页等齐/等够6张再出列表壳子拿缓存秒出,原图字节不变画质不动。播放去掉选档多抓一跳直接给master播放器自适应,预解析延后4秒改1秒,播放缓存180改420秒。分类688左边排序/资源不动。
# tv152海报深修:优先级调度(当前页>下页>后台预热,旧预取无优先级+排满直接丢弃=下滑海报冷串行等)+当前页海报并行齐了再出列表(预算1.1秒,旧列表先出壳子串行首图等1-2.7秒)+爱交海报纳入预取解密(旧没预取串行6.16秒)+进站后台预热只暂停6秒后低优先续跑预热所有站海报(旧永久取消切换站海报全冷)+Referer补全fi1-ph/ei-ph等漏网CDN+403不重试。翻页不卡死/分类688左边排序/海报画质不动。
# tv151翻页海报大修:分组默认定死首选分类翻页(旧3分类竞速3.5秒封顶返回空页=下滑卡死,中间后面MG站全中招)+上游空页不标结束自动重试/跳页补货+池子剩<4页提前预取下上游页+同分类翻页加锁防并发串池;海报全走本地代理16路并行预取本页+下页(壳子串行拿缓存秒出,画质同源图不动)。分类688左边排序不动。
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
    variety = [c for c in cats if "综艺" in c[1]]  # 成人综艺/日本综艺放最后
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
        ('rule34|model/jackerman', 'Rule34Video·模特·Jackerman'),  # Lissa Key站内5条全图集播不了,换MetArt视频(实测60条可播)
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
        # tv160新站javtiful(粉嫩日本女优,排现有688后面)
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
        # tv160新站123av(粉嫩日本女优,排javtiful后面)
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
        # tv161新站sexvid(亚洲/日本粉嫩,排现有744后面;duration最长排序避8分钟短片池)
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
        # tv161新站zbporn(亚洲/日本,排sexvid后面)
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
        # tv162新站koreanpornmovie(韩国粉嫩电影正片,排现有800后面)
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
        # tv162新站porndig(亚洲频道多档,排韩国站后面)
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
        # tv164s新站PornDoe(排现有856最后,懒加载)
        ('porndoe|category/4/asian', 'PornDoe·亚洲粉嫩'),
        ('porndoe|category/32/hd-videos', 'PornDoe·高清HD'),
        ('porndoe|category/70/free-full-scenes', 'PornDoe·免费完整正片'),
        ('porndoe|category/5/babe', 'PornDoe·美女'),
        ('porndoe|category/13/blonde', 'PornDoe·金发美女'),
        ('porndoe|category/15/brunette-1', 'PornDoe·黑发美女'),
        ('porndoe|category/41/milf', 'PornDoe·熟女'),
        ('porndoe|category/40/mature', 'PornDoe·成熟女人'),
        ('porndoe|category/10/big-tits', 'PornDoe·大胸'),
        ('porndoe|category/8/big-ass-1', 'PornDoe·美臀'),
        ('porndoe|category/37/lesbian-1', 'PornDoe·女同'),
        ('porndoe|category/201/couple-sex', 'PornDoe·双人'),
        ('porndoe|category/2/amateur-1', 'PornDoe·素人'),
        ('porndoe|category/38/massage-1', 'PornDoe·按摩'),
        ('porndoe|category/45/pov-1', 'PornDoe·POV'),
        ('porndoe|category/24/creampie-1', 'PornDoe·中出'),
        ('porndoe|category/14/blowjob-1', 'PornDoe·口交'),
        ('porndoe|category/3/anal-1', 'PornDoe·肛交'),
        ('porndoe|category/65/hardcore', 'PornDoe·硬核'),
        ('porndoe|category/195/romance', 'PornDoe·浪漫'),
        ('porndoe|category/29/group-sex-1', 'PornDoe·群交'),
        ('porndoe|category/55/threesome', 'PornDoe·三人'),
        ('porndoe|category/93/casting', 'PornDoe·选角'),
        ('porndoe|category/225/cosplay', 'PornDoe·Cosplay'),
        ('porndoe|category/47/public-sex', 'PornDoe·公共'),
        ('porndoe|category/60/outdoor-sex-1', 'PornDoe·户外'),
        ('porndoe|category/46/pregnant', 'PornDoe·孕妇'),
        ('porndoe|category/213/compilation', 'PornDoe·精选合集'),
        # tv164s新站YouJizz(排PornDoe后面,懒加载)
        ('youjizz|categories/asian', 'YouJizz·亚洲粉嫩'),
        ('youjizz|categories/japanese', 'YouJizz·日本'),
        ('youjizz|categories/japanese-wife', 'YouJizz·日本人妻'),
        ('youjizz|categories/japanese-uncensored', 'YouJizz·日本无码'),
        ('youjizz|categories/pinay', 'YouJizz·菲律宾'),
        ('youjizz|highdefinition', 'YouJizz·高清HD'),
        ('youjizz|newest-clips', 'YouJizz·全部最新'),
        ('youjizz|most-popular', 'YouJizz·热门'),
        ('youjizz|top-rated', 'YouJizz·高分'),
        ('youjizz|trending', 'YouJizz·趋势'),
        ('youjizz|categories/milf', 'YouJizz·熟女'),
        ('youjizz|categories/mature', 'YouJizz·成熟女人'),
        ('youjizz|categories/big-tits', 'YouJizz·大胸'),
        ('youjizz|categories/big-ass', 'YouJizz·美臀'),
        ('youjizz|categories/amateur', 'YouJizz·素人'),
        ('youjizz|categories/massage', 'YouJizz·按摩'),
        ('youjizz|categories/pov', 'YouJizz·POV'),
        ('youjizz|categories/creampie', 'YouJizz·中出'),
        ('youjizz|categories/anal', 'YouJizz·肛交'),
        ('youjizz|categories/threesome', 'YouJizz·三人'),
        ('youjizz|categories/casting', 'YouJizz·选角'),
        ('youjizz|categories/latina', 'YouJizz·拉丁'),
        ('youjizz|categories/interracial', 'YouJizz·跨种族'),
        ('youjizz|categories/ebony', 'YouJizz·黑美女'),
        ('youjizz|categories/gangbang', 'YouJizz·群交'),
        ('youjizz|categories/stepmom', 'YouJizz·继母'),
        ('youjizz|categories/compilation', 'YouJizz·精选合集'),
        ('youjizz|categories/blacked', 'YouJizz·Blacked'),
        # tv164s3新站Lesbian8纯女同(换EliteBabes,排Elite原位置,懒加载)
        ('lesbian8|categories/asian', 'Lesbian8·亚洲女同'),
        ('lesbian8|categories/japanese', 'Lesbian8·日本女同'),
        ('lesbian8|categories/korean', 'Lesbian8·韩国女同'),
        ('lesbian8|categories/chinese', 'Lesbian8·中国女同'),
        ('lesbian8|categories/thai', 'Lesbian8·泰国女同'),
        ('lesbian8|categories/lesbian', 'Lesbian8·女同精选'),
        ('lesbian8|categories/scissoring', 'Lesbian8·磨逼女同'),
        ('lesbian8|categories/girlfriend', 'Lesbian8·女友女同'),
        ('lesbian8|categories/kissing', 'Lesbian8·接吻女同'),
        ('lesbian8|categories/fingering', 'Lesbian8·手指女同'),
        ('lesbian8|categories/massage', 'Lesbian8·按摩女同'),
        ('lesbian8|categories/softcore', 'Lesbian8·唯美女同'),
        ('lesbian8|categories/petite', 'Lesbian8·娇小女同'),
        ('lesbian8|categories/blonde', 'Lesbian8·金发女同'),
        ('lesbian8|categories/brunette', 'Lesbian8·黑发女同'),
        ('lesbian8|categories/redhead', 'Lesbian8·红发女同'),
        ('lesbian8|categories/milf', 'Lesbian8·熟女女同'),
        ('lesbian8|categories/mature', 'Lesbian8·成熟女同'),
        ('lesbian8|categories/big-tits', 'Lesbian8·大胸女同'),
        ('lesbian8|categories/ass', 'Lesbian8·美臀女同'),
        ('lesbian8|categories/lingerie', 'Lesbian8·内衣女同'),
        ('lesbian8|categories/stockings', 'Lesbian8·丝袜女同'),
        ('lesbian8|categories/strapon', 'Lesbian8·假鸡巴女同'),
        ('lesbian8|categories/sex-toys', 'Lesbian8·玩具女同'),
        ('lesbian8|categories/squirting', 'Lesbian8·喷水女同'),
        ('lesbian8|categories/orgasm', 'Lesbian8·高潮女同'),
        ('lesbian8|categories/amateur', 'Lesbian8·素人女同'),
        ('lesbian8|categories/russian', 'Lesbian8·俄罗斯女同'),
        # tv164s9新站PornyTeen(TeenPorn同类活站,排现有最后,懒加载)
        ('pornyteen|categories/asian', 'PornyTeen·亚洲粉嫩'),
        ('pornyteen|search/japanese', 'PornyTeen·日本搜索'),
        ('pornyteen|search/korean', 'PornyTeen·韩国搜索'),
        ('pornyteen|search/thai', 'PornyTeen·泰国搜索'),
        ('pornyteen|search/petite', 'PornyTeen·娇小搜索'),
        ('pornyteen|categories/teen', 'PornyTeen·年轻成年精选'),
        ('pornyteen|most-recent', 'PornyTeen·全部最新'),
        ('pornyteen|most-viewed', 'PornyTeen·热门'),
        ('pornyteen|top-rated', 'PornyTeen·高分'),
        ('pornyteen|categories/amateur', 'PornyTeen·素人'),
        ('pornyteen|categories/blonde', 'PornyTeen·金发美女'),
        ('pornyteen|categories/brunette', 'PornyTeen·黑发美女'),
        ('pornyteen|categories/redhead', 'PornyTeen·红发美女'),
        ('pornyteen|categories/small-tits', 'PornyTeen·小胸娇小'),
        ('pornyteen|categories/big-tits', 'PornyTeen·大胸'),
        ('pornyteen|categories/lesbian', 'PornyTeen·女同'),
        ('pornyteen|categories/masturbation', 'PornyTeen·自慰'),
        ('pornyteen|categories/casting', 'PornyTeen·选角试镜'),
        ('pornyteen|categories/milf', 'PornyTeen·熟女'),
        ('pornyteen|categories/anal', 'PornyTeen·肛交'),
        ('pornyteen|categories/blowjob', 'PornyTeen·口交'),
        ('pornyteen|search/creampie', 'PornyTeen·中出搜索'),  # tv164s9:官网creampie分类真空0条换搜索24条
        ('pornyteen|categories/squirt', 'PornyTeen·喷水'),
        ('pornyteen|categories/threesome', 'PornyTeen·三人'),
        ('pornyteen|categories/group-sex', 'PornyTeen·群交'),
        ('pornyteen|categories/public', 'PornyTeen·公共'),
        ('pornyteen|categories/interracial', 'PornyTeen·跨种族'),
        ('pornyteen|categories/ebony', 'PornyTeen·黑美女'),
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
    TEENXY_COLD_MERGE = {  # tv163:冷门国家薄分类跨站补正片,标题含国家词才收不混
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
                _home = (_preset.get("home") or [])  # tv156极速:init即预取首页海报,打开整页齐
                _nikia = ((_preset.get("groups") or {}).get("nikia|recommend") or [])  # tv157:Nikia第一分组海报一并预取,点开即齐
                _vids = [{"vod_id": i[0], "vod_name": i[1], "vod_pic": i[2], "vod_remarks": i[3]} for i in list(_home)]
                if _vids:
                    self._shrink_list(_vids, prio=0)  # tv164s2:打开只先抓首页海报,不与Nikia/预解析抢带宽
                _nv = [{"vod_id": i[0], "vod_name": i[1], "vod_pic": i[2], "vod_remarks": i[3]} for i in list(_nikia)]
                if _nv:
                    self._shrink_list(_nv, prio=1)
                    self._seed_pool("nikia|recommend", _nikia)
                    self._warm_next("nikia|recommend", 2)  # tv164s2:打开就备Nikia第2页,下滑不转圈
                import threading as _t
                _t.Event().wait(2.5)  # 首页海报独占带宽先齐,后台刷新/预热延后
                if time.time() < getattr(Spider, "_play_pause_until", 0):
                    _t.Event().wait(5)  # tv164s:用户已点详情/播放,后台刷新让路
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
    _race_sessions = []
    def _race_session(self, idx):
        # tv164s:竞速3路各用固定session复用连接(旧版每竞速新建session,TLS握手全重来拖起播);路间cookie隔离保年龄墙竞速
        while len(Spider._race_sessions) <= idx:
            Spider._race_sessions.append(self._session(new=True))
        return Spider._race_sessions[idx]
    def _cache_put(self, key, val):
        Spider._cache[key] = (time.time(), val)
        if len(Spider._cache) > 520:  # tv140:插入序淘汰不排序,滚动中put不再O(n log n)卡帧
            _prot = ("detail|", "master|", "fetch|")
            _victims = [k for k in list(Spider._cache) if not k.startswith(_prot)][:120]
            if len(_victims) < 60:  # tv164s:详情/master/页面缓存优先保,起播不被海报分类挤掉重抓
                _victims += [k for k in list(Spider._cache)
                             if k not in _victims and not k.startswith(("detail|", "master|"))][:120 - len(_victims)]
            for k in _victims:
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
    _PRESET_B64 = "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"  # tv154:预置首屏真数据(2026-12-27抓取,28分组各8条+首页10条),打开秒出后台刷新更新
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
    def _dur_sec(rem):  # tv163:统一时长解析,含XVideos的"52 sec"/"15 min"格式(旧正则只认冒号漏短片)
        r = str(rem or "")
        m = re.search(r"(\d+)\s*sec\b", r, re.I)
        if m:
            return int(m.group(1))
        m = re.search(r"(\d+)\s*min\b", r, re.I)
        if m:
            return int(m.group(1)) * 60
        m = re.search(r"(\d+):(\d{2})(?::(\d{2}))?\s*$", r)
        if m:
            return int(m.group(1)) * 3600 + int(m.group(2)) * 60 + int(m.group(3)) \
                if m.group(3) else int(m.group(1)) * 60 + int(m.group(2))
        return None
    @classmethod
    def _is_short(cls, v, tid=""):  # tv163:≤120秒短片全剔(Rule34取消豁免,直播保留);8:00封顶站剔封顶补正片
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
                                     "porndig|", "txxx|", "teenxy|", "nikia|", "sexvid|")) \
            or any(h in vid for h in ("hclips.com", "upornia.com", "hdzog.com", "empflix.com",
                                      "pornzog.com", "porndig.com", "txxx.com", "teenxy.com",
                                      "sexvid.xxx"))
    @staticmethod
    def _pic_expired(url):
        # tv164s6:MG签名海报validto过期裸拉410黑框,临期1小时内也当过期不用
        m = re.search(r"validto=(\d+)", url or "")
        return bool(m and int(m.group(1)) < time.time() + 3600)
    def _preset_expired(self, items):
        return any(self._pic_expired(i[2] if len(i) > 2 else "") for i in (items or []))
    def _preset_items(self, items):
        vids = [{"vod_id": i[0], "vod_name": i[1], "vod_pic": i[2],
                 "vod_remarks": i[3]} for i in (items or [])]  # tv164s3:Elite已换掉,预置备注原样
        for v in vids:  # tv164s4:Lesbian8预置空海报按id推导官网320x180图
            if not v.get("vod_pic") and "lesbian8.com/videos/" in (v.get("vod_id") or ""):
                _m = re.search(r"/videos/(\d+)/", v["vod_id"])
                if _m:
                    _id = int(_m.group(1))
                    v["vod_pic"] = "https://www.lesbian8.com/contents/videos_screenshots/%d/%d/320x180/1.jpg" % (_id // 1000 * 1000, _id)
        vids = [v for v in vids if not self._is_short(v)]  # tv163:预置首屏也剔短片/封顶(首页预置无短片不受影响)
        _l8 = any("lesbian8.com" in (v.get("vod_id") or "") for v in vids)
        _fast = any(h in (v.get("vod_id") or "") for v in vids for h in ("123av.com", "porndoe.com"))  # tv164s9:PornyTeen预置海报本地2.8秒等不齐0/8,等齐4.5秒整页出同其他站
        return self._shrink_list(vids, prio=0, wait=2.8 if _fast else (5.0 if _l8 else 4.5))  # tv164s8:123AV/PornDoe预置海报等齐2.8秒封顶,进站必出片不空等
    def _preset_refresh(self, key, tid):
        import threading as _t
        now = time.time()
        if now - Spider._preset_refreshed.get(key, 0) < 120:
            return
        Spider._preset_refreshed[key] = now
        def run():
            try:
                import threading as _t2
                _t2.Event().wait(4.0)  # tv157:后台刷新延后,当前页海报先齐(Nikia28路抓池曾饿死海报预取0/8)
                while time.time() < getattr(Spider, "_play_pause_until", 0):
                    _t2.Event().wait(0.5)  # tv164s:点播中预置刷新让路
                _r = self._cat_upstream(tid, 1, force=True)
                _lst = (_r or {}).get("list") or []
                if _lst:
                    self._shrink_list(_lst[:16], prio=2)  # tv157:刷新海报后台1路,不抢当前页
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
        # tv151:海报全走本地代理+并行预取。150分流直连后中间后面站海报慢:壳子串行加载
        # 直连CDN一张张等;代理这边16路并行先抓进缓存,壳子串行拿本地秒出。原图字节不变画质不动。
        if "type=img" in _raw:  # tv152:爱交加密海报登记原图,纳入并行预取解密
            try:
                from urllib.parse import parse_qs as _pq, urlparse as _up
                _u = base64.b64decode(_pq(_up(_raw).query).get("url", [""])[0]).decode()
                if len(Spider._pic_raw) > 4000:
                    for _k in list(Spider._pic_raw)[:500]:
                        Spider._pic_raw.pop(_k, None)
                Spider._pic_raw[_raw] = "img:" + _u
            except Exception:
                pass
        if _raw.startswith("http") and "127.0.0.1" not in _raw \
                and "type=img" not in _raw and "type=pic" not in _raw:  # tv153:全站海报走代理并行预取,壳子拿缓存秒出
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
    def _pic_referer(self, url):
        _map = (("pix-cdn77.", None), ("tn.txxx.tube", "https://txxx.com/"),
                ("tn.upornia.com", "https://upornia.com/"), ("tn.hdzog.com", "https://hdzog.com/"),
                ("hctn.nv7s.com", "https://hclips.com/"), ("pornzog.com", "https://pornzog.com/"),
                ("teenxy.com", "https://teenxy.com/"), ("lesbian8.com", "https://www.lesbian8.com/"),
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
                ("lesbian8", "https://www.lesbian8.com/"), ("externulls", "https://beeg.com/"),
                ("xhcdn", "https://xhamster.com/"), ("xvideos-cdn", "https://www.xvideos.com/"),
                ("xnxx-cdn", "https://www.xnxx.com/"), ("strpst", "https://stripchat.com/"),
                ("rule34video", "https://rule34video.com/"), ("javtiful.com", "https://javtiful.com/"),
                ("123av.me", "https://123av.com/"), ("123av.com", "https://123av.com/"),
                ("sexvid.xxx", "https://www.sexvid.xxx/"), ("zbporn.com", "https://zbporn.com/"),
                ("koreanpornmovie.com", "https://koreanpornmovie.com/"),
                ("porndig.com", "https://www.porndig.com/"), ("porndoe.com", "https://porndoe.com/"),
                ("youjizz.com", "https://www.youjizz.com/"), ("pornyteen.com", "https://pornyteen.com/"))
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
    _play_pause_until = 0  # tv164s2:起播暂停与进站后台暂停拆开,旧版进分类暂停20秒把下页海报/备页全冻住=下滑转圈逐张蹦
    def _fg_priority(self, pause=15):
        # tv164s:点详情/播放前景优先:后台预热暂停,未开跑的下页/后台海报撤队,带宽全给起播(旧版后台抢带宽点播17秒)
        Spider._bg_pause_until = max(getattr(Spider, "_bg_pause_until", 0), time.time() + pause); Spider._play_pause_until = max(getattr(Spider, "_play_pause_until", 0), time.time() + pause)
        # tv164s2:不清下页海报队列(清了下滑又冷逐张蹦),worker在暂停期内不启动低优先海报,带宽全给起播
    def _pic_dispatcher(self):
        # tv152:单调度器8路,优先级 当前页0>下页1>后台预热2;同图去重,已排队可升优先级,
        # 新当前页进来时未开跑的旧下页/后台任务让路(旧版各预取各开线程池+信号量无序抢,
        # 当前页海报排在下页/后台后面,排满>28直接丢弃预取,下滑就冷串行等)。
        import threading, heapq
        if Spider._pic_queue is None:
            Spider._pic_queue = []
            Spider._pic_cond = threading.Condition()
        if not Spider._pic_workers_on:
            Spider._pic_workers_on = True
            for _i in range(12):  # tv164s2:12路,24路把手机带宽打满每张都慢
                threading.Thread(target=self._pic_worker, daemon=True).start()
        return Spider._pic_cond
    _pic_running = {0: 0, 1: 0, 2: 0}
    _pic_running_l8 = 0  # tv164s4:Lesbian8主机限并发,海报最多4路(12路实测超时0/8齐)
    def _pic_worker(self):
        # tv152:后台预热最多2路、下页最多6路同时跑,当前页永远有空通道插队;
        # 不限流时后台224张预热占满8路,当前页反而排队更慢(实测Elite/Stripchat中招)。
        cond = Spider._pic_cond
        caps = {0: 8, 1: 6, 2: 1}  # tv164s6:当前页8路不打满带宽  # tv164s6:下页预取6路滑动不转圈,当前页12后台1
        while True:
            with cond:
                job = None; prio = 0
                while job is None:
                    if not Spider._pic_queue:
                        cond.wait(); continue
                    _fg_busy = Spider._pic_running[0] > 0 or any(q[0] == 0 for q in Spider._pic_queue)
                    _paused = time.time() < getattr(Spider, "_play_pause_until", 0)
                    for idx, q in enumerate(Spider._pic_queue):
                        if "lesbian8.com" in q[2] and _paused:
                            continue  # tv164s4:起播中Lesbian8海报全让路保播放
                        if q[0] > 0 and (_fg_busy or _paused):
                            continue  # tv164s2:当前页海报/起播期间下页后台海报不启动抢带宽
                        if "lesbian8.com" in q[2] and Spider._pic_running_l8 >= 4:
                            continue  # tv164s4:Lesbian8限4路,超了排队不打爆主机,其他站照常插队
                        if any(h in q[2] for h in ("tn.txxx.tube", "hctn.nv7s.com", "tn1.pornzog.com")) and sum(1 for _q in Spider._pic_queue if False) >= 0 and getattr(Spider, "_pic_running_slow", 0) >= 4:
                            continue  # tv164s6:KVS慢图床限4路,12路并发实测超时风暴整页黑
                        if Spider._pic_running[q[0]] < caps[q[0]]:
                            prio, _seq, job = Spider._pic_queue.pop(idx)
                            break
                    if job is None:
                        cond.wait(0.2)
                Spider._pic_queued.pop(job, None)
                Spider._pic_running[prio] += 1
                if "lesbian8.com" in job:
                    Spider._pic_running_l8 += 1
                if any(h in job for h in ("tn.txxx.tube", "hctn.nv7s.com", "tn1.pornzog.com")):
                    Spider._pic_running_slow = getattr(Spider, "_pic_running_slow", 0) + 1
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
                    if "lesbian8.com" in job:
                        Spider._pic_running_l8 = max(0, Spider._pic_running_l8 - 1)
                    if any(h in job for h in ("tn.txxx.tube", "hctn.nv7s.com", "tn1.pornzog.com")):
                        Spider._pic_running_slow = max(0, getattr(Spider, "_pic_running_slow", 0) - 1)
                    cond.notify_all()
    def _pic_enqueue(self, jobs, prio=0):
        import heapq
        cond = self._pic_dispatcher()
        with cond:
            if prio == 0:  # tv164s6:新当前页进来,旧站未开跑海报撤队不抢带宽(切换后逐张蹦主因)
                _keep = set(jobs)
                _drop = [q[2] for q in Spider._pic_queue if q[0] == 0 and q[2] not in _keep]
                if _drop:
                    Spider._pic_queue = [q for q in Spider._pic_queue if not (q[0] == 0 and q[2] not in _keep)]
                    heapq.heapify(Spider._pic_queue)
                    for _d in _drop:
                        Spider._pic_queued.pop(_d, None)
            # tv164s2:当前页进来不撤下页队列,worker调度让低优先等当前页齐了再跑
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
                if old is not None:  # 升优先级:旧条目作废重排
                    Spider._pic_queue = [q for q in Spider._pic_queue if q[2] != job]
                    heapq.heapify(Spider._pic_queue)
                Spider._pic_seq += 1
                heapq.heappush(Spider._pic_queue, (prio, Spider._pic_seq, job))
                Spider._pic_queued[job] = prio
            cond.notify_all()
    def _pic_wait(self, jobs, budget, target=None):
        # tv152:当前页海报并行抓,齐了(或预算到)再出列表,壳子拿到全是缓存秒出;
        # 旧版列表先出,壳子串行请求首图要等预取1-2.7秒,后面才陆续出。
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
            if done >= (target or len(want)):  # tv164s6:候选16张有8张齐即整页出,不等满16拖逐张蹦
                break
            # tv164s2:不再7/8齐提前出,缺的那张就是真机逐张蹦的那张
            # tv155:一页海报一次性整齐出,等全齐才出列表(预算封顶防骨架屏干等),不再够一半就出逐张蹦
            time.sleep(0.03)
    def _pic_fetch_now(self, url):
        import threading
        _hit = Spider._pic_bytes.get(url)
        if _hit:
            return _hit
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
            _l8 = "lesbian8.com" in url
            for _try in range(2):  # tv164s6:失败换路重试一次,不拖整页
                try:
                    _h = _hdrs if _try == 0 else {"User-Agent": self.DUA, "Accept": "image/*,*/*"}
                    _u = url
                    if _try == 2:
                        _u = (url.replace("https://tn1.pornzog.com", "http://tn1.pornzog.com")
                              .replace("www.lesbian8.com", "lesbian8.com")
                              .replace("THUMBNUM", "15"))
                    _r = self._session().get(_u, headers=_h, timeout=(1.5, 3))
                    _ct = _r.headers.get("content-type") or ""
                    if _r.status_code == 200 and _ct.startswith("image/") and len(_r.content) > 500:
                        _out = [200, _ct.split(";")[0], _r.content]
                        break
                    if _r.status_code in (404, 410) and _try >= 1:
                        break  # 过期签名/真404换UA也没用,快速失败靠候选换位补齐
                except Exception:
                    continue  # tv164s6:超时换UA/备用主机再试,不直接黑框
            if _out[0] == 200:
                if len(Spider._pic_bytes) > 2500:  # tv161滑动:海报缓存扩容,来回滑不重抓
                    for _k in list(Spider._pic_bytes)[:500]:
                        Spider._pic_bytes.pop(_k, None)
                Spider._pic_bytes[url] = _out
            return _out
        finally:
            Spider._pic_inflight.pop(url, None)
            _ev.set()
    def _img_fetch(self, url):
        # tv152:爱交加密海报统一抓取+解密+在飞合并,预取和壳子请求共用一份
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
        # 壳子串行请求入口:没缓存就插队到最高优先级等结果,不排在后台预热后面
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
            return re.sub(r"/d(\d+\.jpg)(\?|$)", r"/b\1\2", u)  # tv155:b档720x420实测,旧版降d档270x158糊
        if "@Referer=" in u:
            u = u.split("@Referer=")[0]
        if "externulls.com" in u:  # Beeg海报480x270实测16KB，400档放大一档不糊
            return re.sub(r"size=\d+x\d+", "size=400x225", u)  # tv164s6:Beeg400档实测10KB/0.69秒,480档本地3.5秒拖整页
        if "empflix" in u:
            return re.sub(r"q\d+w\d+r", "q85w640r", u)  # tv164s2:EmpFlix640档
        if "eporner.com" in u and re.search(r"_\d+\.(jpg|webp)$", u):
            return re.sub(r"_\d+\.(jpg|webp)$", "_360.jpg", u)  # tv155:Eporner_360=640x360实测27KB,旧_240=427x240糊
        if "thumb.live.mmcdn.com/ri/" in u:
            return u.replace("/ri/", "/riw/")  # CB直播480x270实测7KB，360档太小放大
        if "-thumb-small" in u:
            return u.replace("-thumb-small", "-thumb-big")  # SC直播400x300
        if "teenxy.com" in u and u.endswith("_1.webp"):
            return u[:-5] + ".jpg"  # TEENXY 300x170源图上限，jpg版10KB比webp5KB锐利不糊(老板截图反馈)
        if "lesbian8.com" in u:
            return u  # tv164s3:Lesbian8海报320x180约9KB小图整页快,不转大图拖速度
        if "THUMBNUM" in u:
            return u.replace("THUMBNUM", "15")  # tv164s6:XV占位图404黑框,换15号真图实测200
        if "tn1.pornzog.com" in u:
            return u.replace("https://tn1.pornzog.com", "http://tn1.pornzog.com")  # tv164s6:该图床https超时,http实测0.6秒200
        # tv164s2:xHamster海报签名改尺寸403实测,保留1280档靠等齐换位
        if "sexvid.xxx" in u or "zbporn.com" in u:
            return u  # tv161:两站保留428x241/396x297源图,preview大图sexvid实测700KB拖滑动
        m = re.match(r"(https?://([^/]+)/contents/videos_screenshots/\d+/\d+)/(?:preview|\d{3,4}x\d{3,4}/\d+)\.jpg", u)
        if m:
            # tv155:KVS系preview.jpg是官网大图原图(实测640x360-1920x1080),旧版小档240-360宽糊
            return m.group(1) + "/preview.jpg"
        return u
    def _shrink_list(self, vids, prio=0, wait=0, target=None):
        out = []
        for v in vids or []:
            if not v.get("vod_pic") and "lesbian8.com/videos/" in (v.get("vod_id") or ""):  # tv164s4:空海报推导
                _m = re.search(r"/videos/(\d+)/", v["vod_id"])
                if _m:
                    _id = int(_m.group(1)); v = dict(v)
                    v["vod_pic"] = "https://www.lesbian8.com/contents/videos_screenshots/%d/%d/320x180/1.jpg" % (_id // 1000 * 1000, _id)
            pic = self._shrink_pic(v.get("vod_pic") or "")
            if v.get("vod_id") and pic:
                Spider._pic_cache[v["vod_id"]] = pic  # 详情页复用已加载小图，点开秒出
            if v.get("vod_id") and v.get("vod_name"):
                Spider._title_cache[v["vod_id"]] = v["vod_name"][:80]  # 详情秒开不用抓页取标题
            out.append({
                "vod_id": v.get("vod_id", ""),
                "vod_name": (v.get("vod_name") or "")[:30],  # tv141:标题短一点布局轻
                "vod_pic": pic,
                "vod_remarks": (v.get("vod_remarks") or "")[:24],  # tv158:时长备注不截断
            })
        if len(Spider._pic_cache) > 1200:  # tv161滑动:详情图缓存扩容
            for k in list(Spider._pic_cache)[:300]:
                Spider._pic_cache.pop(k, None)
        if len(Spider._title_cache) > 1200:
            for k in list(Spider._title_cache)[:300]:
                Spider._title_cache.pop(k, None)
        _jobs = [Spider._pic_raw.get(v["vod_pic"], "") for v in out]
        self._pic_prefetch(_jobs, prio=prio)  # tv152:优先级调度预取
        if wait:
            self._pic_wait(_jobs, wait, target=target)  # tv164s6:等够整页张数立刻出
        return out
    def _pic_ready(self, vod_pic):
        j = Spider._pic_raw.get(vod_pic or "", "")
        if not j:
            return False
        if j.startswith("img:"):
            return j[4:] in getattr(Spider, "_img_cache", {})
        return j in Spider._pic_bytes
    _warm_next_set = set()
    def _warm_next(self, tid, page):
        # tv164s2:下一页提前备好列表+海报,滑到底直接出不转圈(旧版Nikia p2冷建池7.4秒)
        key = "%s|%s" % (tid, page)
        if key in Spider._warm_next_set:
            return
        Spider._warm_next_set.add(key)
        if len(Spider._warm_next_set) > 300:
            Spider._warm_next_set = set(list(Spider._warm_next_set)[-150:])
        def run():
            try:
                import threading as _t
                _t.Event().wait(0.15)  # tv164s6:下一页预取提前,滑动不转圈
                while time.time() < getattr(Spider, "_play_pause_until", 0):
                    _t.Event().wait(0.5)  # 起播中让路
                if getattr(Spider, "_cur_tid", None) not in (None, tid) and not str(getattr(Spider, "_cur_tid", "")).startswith("group|"):
                    return  # tv164s6:用户已切站,旧站备页取消不抢当前海报
                self._category_page(tid, page, False, {}, _bg_warm=True)
            except Exception:
                pass
            finally:
                Spider._warm_next_set.discard(key)
        try:
            import threading
            threading.Thread(target=run, daemon=True).start()
        except Exception:
            Spider._warm_next_set.discard(key)
    def _seed_pool(self, tid, items):
        # tv164s2:预置首屏条目种进池子,翻页不重复不冷建
        try:
            pc = getattr(Spider, "_pool_cache", None)
            if pc is None:
                pc = Spider._pool_cache = {}
            st = pc.get(tid)
            if st and st[1]:
                return
            pool = [{"vod_id": i[0], "vod_name": i[1], "vod_pic": i[2],
                     "vod_remarks": i[3]} for i in (items or []) if i and i[0]]
            if pool:
                pc[tid] = [time.time(), pool, {v["vod_id"] for v in pool}, 1, False]
        except Exception:
            pass
    def _clean(self, s):
        return html_lib.unescape(re.sub(r"<[^>]+>", "", s or "")).strip()
    def _fetch_full(self, url, referer=None, ua=None, timeout=4, headers=None,
                    data=None, new_session=False, session_idx=None):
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
            sess = self._race_session(session_idx) if session_idx is not None else self._session(new=new_session)
            if data is not None:
                r = sess.post(url, headers=h, data=data, timeout=(2, timeout))
            else:
                r = sess.get(url, headers=h, timeout=(2, timeout))
            return r.text or "", r.url or url, r.status_code
        except Exception:
            if "rule34video.com" in url:  # tv164s7:该站证书链在部分网络校验失败,仅此站降级重试不整站放弃
                try:
                    sess = self._race_session(session_idx) if session_idx is not None else self._session(new=new_session)
                    r = sess.get(url, headers=h, timeout=(2, timeout), verify=False)
                    return r.text or "", r.url or url, r.status_code
                except Exception:
                    pass
            return "", url, 0
    def _fetch(self, url, referer=None, ua=None, timeout=4, headers=None, data=None,
               marker=None, minlen=0, tries=1):
        """抓页；marker/minlen 不满足视为年龄墙/空壳，换新session重试。"""
        _nocache = data is not None or ".m3u8" in url or "roomlist" in url or "get_edge" in url or "doppiocdn" in url or "porndoe.com/service/" in url  # tv164s7:PornDoe service同URL靠Referer分视频,缓存必串片
        _fk = "fetch|" + url
        _hit = None if _nocache else Spider._cache.get(_fk)
        if _hit and time.time() - _hit[0] < 600 and _hit[1] \
                and (not marker or marker in _hit[1]) and len(_hit[1]) >= minlen:
            return _hit[1]
        text = ""
        for i in range(max(1, tries)):
            text, _final, _st = self._fetch_full(
                url, referer=referer, ua=ua, timeout=timeout, headers=headers,
                data=data, session_idx=(1 if i > 0 else None))
            if text and (not marker or marker in text) and len(text) >= minlen:
                _small_html = len(text) < 30000 and text.lstrip()[:15].lower().startswith(("<!doctype", "<html"))
                if not _nocache and len(text) > 2000 and not _small_html and (not marker or marker in text):
                    self._cache_put(_fk, text)  # 年龄墙/挑战小页不缓存，防毒死播放20分钟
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
            futs = [ex.submit(self._fetch_full, url, referer, ua, timeout, None, None, False,
                              (i if i > 0 else None))
                    for i in range(n)]
            try:
                for f in as_completed(futs, timeout=timeout + 0.6):  # tv164s:竞速封顶收紧,慢路不等满
                    try:
                        text = f.result()[0] or ""
                    except Exception:
                        text = ""
                    if len(text) > len(best[0]):
                        best[0] = text
                    if text and (not marker or marker in text) and len(text) >= minlen:
                        if "bl:40" in text:
                            continue  # MG模糊海报版，等等其他路的清晰版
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
            site_q = {"teenxy": 0, "lesbian8": 1, "beeg": 2, "porntrex": 3,
                      "xv": 4, "ph": 5, "xnxx": 6}.get(t.split("|")[0], 9)
            kw = 0 if any(k in n for k in ("WOWGIRLS", "MetArt", "SexArt", "Hegre",
                                           "Femjoy", "Playboy", "Vixen", "X-Art",
                                           "Joymii", "高画质", "粉", "馒头")) else \
                1 if any(k in n for k in ("美女", "精选", "女神", "身材", "大长腿",
                                          "白虎", "特写")) else 2
            return (kw, site_q)
        asian.sort(key=prio)
        beauty.sort(key=prio)
        _site_rank = {"aijiao": -1, "teenxy": 0, "lesbian8": 1, "beeg": 2, "porntrex": 3,
                      "xv": 4, "ph": 5, "xnxx": 6, "youporn": 7, "xhamster": 8,
                      "txxx": 9, "hclips": 10, "upornia": 11, "hdzog": 12,
                      "pornzog": 13, "redtube": 14, "tube8": 15, "thumbzilla": 16,
                      "eporner": 17, "pornone": 18, "empflix": 19, "sunporno": 20,
                      "rule34": 21, "cb": 22, "sc": 23, "javtiful": 24, "av123": 25,
                      "sexvid": 26, "zbporn": 27, "korean": 28, "porndig": 29,
                      "porndoe": 30, "youjizz": 31, "pornyteen": 32}
        _asian_order = ['XVideos·亚洲大长腿', 'XVideos·亚洲特写搜索', 'XVideos·亚洲主播女神搜索', 'TEENXY·亚洲', 'TEENXY·日本', 'TEENXY·中国搜索', 'TEENXY·泰国搜索', 'TEENXY·韩国搜索', 'Lesbian8·亚洲女同', 'Lesbian8·韩国女同', 'Lesbian8·中国女同', 'Beeg·亚洲', 'Beeg·日本', 'Beeg·韩国', 'Beeg·中国', 'Beeg·泰国', 'Porntrex·亚洲', 'Porntrex·日本', 'XVideos·中国网红搜索', 'XVideos·探花搜索', 'XVideos·糖心搜索', 'XVideos·天美免费搜索', 'XVideos·蜜桃搜索', 'XVideos·91制片厂搜索', 'XVideos·韩国', 'XVideos·日本', 'XVideos·泰国', 'XVideos·越南', 'XVideos·菲律宾', 'XVideos·印尼', 'XVideos·马来西亚', 'XVideos·台湾', 'XVideos·香港', 'XVideos·亚洲', 'Pornhub·亚洲', 'Pornhub·日本', 'Pornhub·韩国', 'Pornhub·中国', 'Pornhub·泰国', 'XNXX·亚洲', 'XNXX·日本', 'XNXX·韩国', 'XNXX·中国', 'XNXX·泰国', 'YouPorn·亚洲', 'RedTube·亚洲', 'Tube8·亚洲', 'Eporner·亚洲', 'PornOne·亚洲', 'xHamster·亚洲', 'TXXX·亚洲', 'SunPorno·亚洲', 'PornZog·亚洲', 'Rule34Video·亚洲', 'HClips·亚洲', 'Upornia·亚洲', 'HDZog·亚洲', 'YouPorn·日本', 'YouPorn·韩国', 'RedTube·日本', 'RedTube·韩国', 'Tube8·日本', 'Tube8·韩国', 'Eporner·日本', 'Eporner·韩国', 'PornOne·日本', 'PornOne·韩国', 'xHamster·日本', 'xHamster·韩国', 'TXXX·日本', 'TXXX·韩国', 'PornZog·日本', 'PornZog·韩国', 'Rule34Video·日本', 'Rule34Video·韩国', 'HClips·日本', 'HClips·韩国', 'Upornia·日本', 'Upornia·韩国', 'HDZog·日本', 'HDZog·韩国', 'Thumbzilla·亚洲', 'Thumbzilla·日本', 'Thumbzilla·韩国', 'SunPorno·日本', 'SunPorno·韩国', 'EmpFlix·亚洲', 'EmpFlix·日本', 'EmpFlix·韩国', 'Chaturbate·直播·亚洲', 'Chaturbate·直播·亚洲女', 'Chaturbate·直播·中国', 'Stripchat·直播·中国', 'Stripchat·直播·亚洲', 'YouPorn·泰国', 'RedTube·中国', 'RedTube·泰国', 'Tube8·中国', 'Tube8·泰国', 'Thumbzilla·中国', 'Thumbzilla·泰国', 'Eporner·中国', 'Eporner·泰国', 'Eporner·菲律宾', 'PornOne·中国', 'PornOne·泰国', 'xHamster·中国', 'SunPorno·中国', 'SunPorno·泰国', 'EmpFlix·中国', 'EmpFlix·泰国', 'PornZog·中国', 'PornZog·泰国', 'TXXX·中国', 'TXXX·泰国', 'HClips·中国', 'HClips·泰国', 'Upornia·中国', 'Upornia·泰国', 'HDZog·中国', 'HDZog·泰国']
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
            elif _pre == "pornyteen":  # tv164s9:左边小窗亚洲/日本/韩国/泰国在前定序
                _pt_order = ["pornyteen|"+_p for _p in ("categories/asian","search/japanese","search/korean","search/thai","search/petite","categories/teen","most-recent","most-viewed","top-rated","categories/amateur","categories/blonde","categories/brunette","categories/redhead","categories/small-tits","categories/big-tits","categories/lesbian","categories/masturbation","categories/casting","categories/milf","categories/anal","categories/blowjob","search/creampie","categories/squirt","categories/threesome","categories/group-sex","categories/public","categories/interracial","categories/ebony")]
                sites[_pre].sort(key=lambda c: _pt_order.index(c[0]) if c[0] in _pt_order else 99)
            elif _pre in ("aijiao", "lesbian8"):  # tv164s3:Lesbian8左边小窗按亚洲在前定序
                sites[_pre].sort(key=lambda c: _cat_order.get(c[0], 999))  # 麻豆传媒排筛选最前
            else:
                sites[_pre].sort(key=lambda c: (_type_rank(c), c[1]))
        site_order = ["aijiao", "teenxy", "lesbian8", "beeg", "porntrex", "xv", "ph",
                      "xnxx", "youporn", "xhamster", "txxx", "hclips", "upornia",
                      "hdzog", "pornzog", "redtube", "tube8", "thumbzilla",
                      "eporner", "pornone", "empflix", "sunporno", "rule34",
                      "cb", "sc", "javtiful", "av123", "sexvid", "zbporn", "korean", "porndig",
                      "porndoe", "youjizz", "pornyteen"]  # tv164s9新站排最后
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
        Spider._home_payload = (classes, filters)  # tv148:866筛选只建一次,打开不重算
        lst = self.homeVideoContent().get("list") or []
        return {"class": classes, "filters": filters, "list": lst}
    _bg_warm_on = False
    def _prefetch_top(self):
        # tv152:后台3路低优先预热所有顶层站列表+需代理海报;进站暂停6秒,当前页永远优先。
        if Spider._bg_warm_on:
            return
        Spider._bg_warm_on = True
        def run():
            try:
                import threading as _t
                _t.Event().wait(0.5)  # tv154:前排分组大图启动即预热
                tids = []
                for gid, _gname, cats in self._groups():
                    if gid in ("group|site:porndoe", "group|site:youjizz", "group|site:lesbian8", "group|site:pornyteen"):  # tv164s9新站懒加载
                        continue  # tv164s:新站懒加载,不进后台预热不拉前面站速度
                    tid = cats[0][0] if cats else gid
                    if tid not in tids:
                        tids.append(tid)
                _slow = ("hclips|", "sunporno|", "eporner|", "porntrex|", "ph|")
                _front = tids[:4]  # tv154:Nikia/TEENXY/亚洲/颜值高大图最先预热,打开不黑屏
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
                _ths = [_t.Thread(target=_warm_chunk, args=(tids[i::3],), daemon=True)
                        for i in range(3)]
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
                    _t.Event().wait(2.5)  # tv156:首页海报先独占带宽整页齐,后台刷新/预热延后不抢
                    if time.time() < getattr(Spider, "_play_pause_until", 0):
                        _t.Event().wait(5)  # tv164s:用户已点播,首页刷新让路不起播抢带宽
                    try:
                        self._home_list()
                    except Exception:
                        pass
                    self._prefetch_top()
                self._preparse_first([{"vod_id": i[0]} for i in _items[:10]], delay=1.8)  # tv164s2:首页海报先齐再预解析
                _t.Thread(target=_later, daemon=True).start()
            except Exception:
                pass
            return {"list": self._preset_items(_items)}
        return {"list": self._home_list()}
    def _home_list(self):
        def build():
            jobs = [  # tv164:首页推荐全Nikia正片,6路全Nikia源,路数/超时/早出不变保首页秒加载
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
                    for f in as_completed(fut_map, timeout=0.85):  # tv148  # tv145:货够早出,封顶不变防首页空
                        try:
                            parts[fut_map[f]] = f.result() or []
                        except Exception:
                            pass
                        if sum(len(x) for x in parts) >= 16 and (parts[0] or parts[1]):  # tv148:货够10条早出
                            break  # Nikia+轮转货够10条,慢站不等了海报先出
                except Exception:
                    pass
                if sum(len(x) for x in parts) < 16:  # tv150:货不够才多等,货够0.85秒早出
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
            def _home_ok(v):  # tv164:首页只收Nikia正片,时长已知>120秒,8:00封顶/Elite预览/PROMO不进
                _name = (v.get("vod_name") or "").lower()
                _sec = self._dur_sec(v.get("vod_remarks"))
                return ("nikia" in _name and "promo" not in _name
                        and _sec is not None and _sec > 120 and not (478 <= _sec <= 482)
                        and "lesbian8" not in str(v.get("vod_id") or "").lower()
                        and "预览" not in (v.get("vod_remarks") or ""))
            if parts:
                _pool = [v for _part in parts for v in _part if _home_ok(v)]
                _pool.sort(key=lambda v: (
                    1 if "preview_360p" in (v.get("vod_pic") or "") else 0,
                    0 if "wowgirls" in (v.get("vod_name") or "").lower() else 1))
                for v in _pool:
                    if len(out) >= 10:
                        break
                    if v.get("vod_id") not in seen and v.get("vod_pic") \
                            and v["vod_pic"] not in seen_pic:
                        seen.add(v["vod_id"]); seen_pic.add(v["vod_pic"]); out.append(v)
            def _pw(v):
                pic = v.get("vod_pic") or ""
                return (3 if "preview_360p" in pic else
                        2 if "xvideos-cdn" in pic or "xnxx-cdn" in pic else
                        1 if "pix-cdn77" in pic else 0)
            if len(out) < 6:  # tv164:兜底只用已缓存Nikia池,不再fresh抓一遍拖首页,不混非Nikia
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
            return out[:4] + sorted(out[4:10], key=_pw)  # 首页海报优先：小图快图靠前首屏秒出
        hit = Spider._cache.get("home")
        if not (hit and hit[1]):
            _ev = getattr(Spider, "_home_building", None)
            if _ev is not None:  # tv148:init预热中,等它不重复6路抓首页抢带宽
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
            return self._shrink_list(hit[1], prio=0, wait=2.6)  # tv164s2:首页海报全齐整页出
        import threading as _th
        _ev = _th.Event(); Spider._home_building = _ev
        try:
            val = build()
        finally:
            Spider._home_building = None; _ev.set()
        if val:
            self._cache_put("home", val)
        return self._shrink_list(val, prio=0, wait=2.6)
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
            return hit[1]  # tv151:force时空缓存不认,上游空页能当场重试破年龄墙/限流
        if hit and now - hit[0] < ttl + 1800 and hit[1].get("list"):
            self._bg_refresh(key, tid, upstream)  # 过期先返，后台刷新
            return hit[1]
        _ev = Spider._inflight.get(key)
        if _ev is not None:  # tv145:同分类后台预取中,等它出结果不重复抓一遍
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
        if not r.get("list") and not live and time.time() - t0 < 1.2:  # tv145:直播空不重试叠等
            r = self._category_once(tid, upstream)  # 快空才重试(限流假空)；慢空不叠加等待
        if r.get("list"):
            self._cache_put(key, r)
        else:
            Spider._cache[key] = (now - ttl + 8, r)  # tv148:负缓存只8秒,空分类很快能重抓不锁死
        return r
    def categoryContent(self, tid, pg, filter, extend):
        Spider._cur_tid = tid  # tv164s6:切站代际,旧站后台备页让路
        Spider._bg_pause_until = time.time() + 20  # tv154:进站后台预热暂停20秒,真机带宽全给当前页海报,之后1路续跑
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
                # tv151:分组默认定死一个分类翻页。旧版3分类竞速3.5秒封顶,中间后面站
                # 上游补页>3.5秒就返回无页码空页,壳子下滑卡死在加载中;且每页竞速赢家
                # 不同会串分类重复。现在首选分类等它出货(预取/池缓存命中时秒出),
                # 真空了才顺序换下一个分类兜底,记住赢家后续页跟它走。
                _try = cats[:2] if tid in ("group|site:cb", "group|site:sc") else cats[:4]
                if tid == "group|asian":  # 默认出快站TEENXY亚洲，筛选顺序照图不动
                    _try = [c for c in cats if c[0] == "teenxy|asian-porn"] + _try
                _pick = Spider._group_pick.get(tid)
                if _pick:
                    _try = [c for c in _try if c[0] == _pick] + [c for c in _try if c[0] != _pick]
                try:
                    _page = max(1, int(pg))
                except Exception:
                    _page = 1
                _deadline = time.time() + (14 if _page > 1 else 12)
                if _page == 1:
                    _pitems = ((self._preset().get("groups") or {}).get(tid) or [])
                    if _pitems and self._preset_expired(_pitems):
                        _pitems = []  # tv164s6:预置签名海报过期410黑框,改新鲜抓上游
                    if _pitems:
                        _rtid = _pitems[0][4] if len(_pitems[0]) > 4 else (cats[0][0] if cats else tid)
                        Spider._group_pick[tid] = _rtid
                        _lst = self._preset_items(_pitems)
                        self._seed_pool(_rtid if '_rtid' in dir() else tid, _pitems if '_pitems' in dir() else _items); self._warm_next(_rtid if '_rtid' in dir() else tid, 2); self._preparse_first(_lst, delay=0.5)  # tv164s6:预解析提前压起播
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
                    if _items and len(_items[0]) > 4 and _items[0][4] == tid and not self._preset_expired(_items):  # tv164s6:过期预置不用
                        _lst = self._preset_items(_items)
                        self._seed_pool(_rtid if '_rtid' in dir() else tid, _pitems if '_pitems' in dir() else _items); self._warm_next(_rtid if '_rtid' in dir() else tid, 2); self._preparse_first(_lst, delay=0.5)  # tv164s6:预解析提前压起播
                        return {"list": _lst, "page": 1,
                                "pagecount": 999, "limit": 8, "total": 999999}
        except Exception:
            pass
        return self._category_page(tid, pg, filter, extend)
    def _category_page(self, tid, pg, filter, extend, _bg_warm=False):
        # tv151:同分类翻页串行锁,壳子连滑并发请求不再串池/重复/丢页
        import threading as _th
        _tid = self._resolve_tid(tid, extend)
        _lock = Spider._pool_locks.get(_tid)
        if _lock is None:
            _lock = Spider._pool_locks[_tid] = _th.Lock()
        with _lock:
            return self._category_page_locked(_tid, pg, filter, extend, _bg_warm=_bg_warm)
    def _category_page_locked(self, tid, pg, filter, extend, _bg_warm=False):
        tid = self._resolve_tid(tid, extend)
        try:
            page = max(1, int(pg))
        except Exception:
            page = 1
        PAGE = 8  # tv141:每页8张海报,解码/加载突发-20%滑动跟手,资源翻页一条不少
        start = (page - 1) * PAGE
        _live = tid.startswith(("cb|", "sc|"))
        _pc = getattr(Spider, "_pool_cache", None)
        if _pc is None:
            _pc = Spider._pool_cache = {}
        _st = None if _live else _pc.get(tid)
        if _st and _st[1] and time.time() - _st[0] < 600:  # tv148:空池子不认,防空分类锁600秒
            pool, seen, upstream, exhausted = _st[1], _st[2], _st[3], _st[4]
        else:
            pool, seen, upstream, exhausted = [], set(), 1, False
        def _short(v):  # tv163:统一剔≤120秒(含XVideos sec格式,Rule34取消豁免)+封顶站剔8:00,池子自动补正片
            return self._is_short(v, tid)
        _t_start = time.time()
        _empty_streak = 0
        _did_force = False
        while not exhausted and len(pool) <= start + PAGE and upstream <= 80:
            r = self._cat_upstream(tid, upstream)
            lst = r.get("list") or []
            if not lst and not _did_force and time.time() - _t_start < 5 \
                    and (not r.get("_end") or (not pool and page == 1)):
                _did_force = True
                # tv151:上游空页多半年龄墙/限流假空,当场强制重试一次,不再标结束锁死下滑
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
                    break  # 连空3上游页先返现有货,不标exhausted下次下滑还能再补
            elif _added == 0:
                _empty_streak += 1
                if _empty_streak >= 4:
                    break  # 全重复/全短片连4页,防一页请求连抓几十秒卡死
            else:
                _empty_streak = 0
            if len(pool) > start + PAGE:
                break
            if time.time() - _t_start > 9 and len(pool) > start:
                break  # tv151:9秒预算,本页已有货就先出,不让下滑无限转圈
        if not _live and pool:  # tv148:空池子永不缓存
            if len(_pc) > 90:  # tv161滑动:分类池缓存扩到90类,切换来回不重抓
                for _k in list(_pc)[:30]:
                    _pc.pop(_k, None)
            _pc[tid] = [time.time(), pool, seen, upstream, exhausted]
        pool = list(pool)  # 副本做大海报后置,不污染缓存池顺序
        if any("preview_360p" in (v.get("vod_pic") or "") for v in pool):
            kept, deferred, big = [], [], 0
            for v in pool:
                if "preview_360p" in (v.get("vod_pic") or ""):
                    if big >= 1 and len(kept) % PAGE < PAGE - 1:  # 每页最多1张89KB大海报，其余后置不丢
                        deferred.append(v)
                        continue
                    big += 1
                    if len(kept) % PAGE == PAGE - 1:
                        big = 0
                kept.append(v)
            pool = kept + deferred
        # tv164s2:本页+下页候选一起抓海报等齐,已齐的先出整页,慢图挪下页不丢资源
        _is_l8 = tid.startswith("lesbian8|")  # tv164s4:该站限并发,候选只抓本页8张等齐(16张4路等不齐0/8),下页滑动预取
        _is_fast = tid.startswith(("av123|", "porndoe|", "pornyteen|"))  # tv164s9:海报35-48KB/张候选只本页8张等齐3.2秒  # tv164s8:两站冷进站等齐太久超壳子耐心显空,候选只本页8张+等齐封顶
        _cand = pool[start:start + (PAGE if (_is_l8 or _is_fast) else PAGE * 2)]
        _cand_sub = self._shrink_list(_cand, prio=(1 if _bg_warm else 0), wait=(1.2 if _bg_warm else (4.5 if tid.startswith("pornyteen|") else (3.2 if _is_fast else (5.0 if _is_l8 else (6.0 if page == 1 else 5.0))))), target=PAGE)  # tv164s9:PornyTeen海报等齐4.5秒整页出不逐张蹦,只本页8张不抢前面站
        _ready = [v for v in _cand_sub if self._pic_ready(v.get("vod_pic"))]
        _unready = [v for v in _cand_sub if not self._pic_ready(v.get("vod_pic"))]
        sub = (_ready + _unready)[:PAGE]
        _sel_ids = {v.get("vod_id") for v in sub}
        _deferred = [v for v in _cand if v.get("vod_id") not in _sel_ids]
        _deferred.sort(key=lambda v: 0 if v.get("vod_id") in {x.get("vod_id") for x in _unready} else 1)
        if _deferred or len(_ready) > PAGE:
            _by_id = {v.get("vod_id"): v for v in _cand}
            pool = pool[:start] + [_by_id[v.get("vod_id")] for v in sub if v.get("vod_id") in _by_id] + _deferred + pool[start + len(_cand):]
            if not _live and _pc.get(tid):
                _pc[tid][1] = pool
        if len(pool) > start + PAGE:
            self._shrink_list(pool[start + PAGE:start + PAGE * (2 if (_is_l8 or _is_fast) else 4)], prio=1)  # 下页海报预取(Lesbian8/123AV/PornDoe只备下1页),当前页齐后才跑
        if not exhausted and len(pool) - (start + PAGE) < PAGE * 8:  # tv161滑动:剩8页就备下上游  # tv152:剩<6页就备下上游,下滑不撞补页等待
            # tv151:池子剩不到4页就提前抓下上游页,滑到补页点时货已在缓存
            self._bg_refresh("cat|%s|%s" % (tid, upstream), tid, upstream)
        pagecount = max(1, (len(pool) + PAGE - 1) // PAGE) if exhausted else 999
        self._preparse_first(sub, delay=0.2 if page == 1 else 0.4)  # tv164s6:起播压速  # tv164s2:海报齐了再预解析,不抢海报带宽
        if not _bg_warm and not exhausted:
            self._warm_next(tid, page + 1)  # tv164s2:提前备下一页,滑到底不转圈
        return {"list": sub, "page": page, "pagecount": pagecount,
                "limit": PAGE, "total": len(pool) if exhausted else (999999 if pool else 0)}
    _preparsed = set()
    _preparsed_at = {}
    _preparse_gen = 0
    _preparse_sem = None
    def _preparse_first(self, vids, delay=0.05):
        # tv164s:整页预解析(首页10/分类搜索8条),最新批优先旧批让路防下滑风暴,300秒后强制刷新直链
        targets = []
        now = time.time()
        for v in (vids or [])[:10]:
            vid = v.get("vod_id") or ""
            if not vid or vid.startswith(("cb|", "sc|")):
                continue
            age = now - Spider._preparsed_at.get(vid, 0)
            if age < 300:
                continue
            Spider._preparsed_at[vid] = now
            Spider._preparsed.add(vid)
            targets.append((vid, age < 86400 and vid in Spider._preparsed and age >= 300))
        if not targets:
            return
        if len(Spider._preparsed_at) > 600:
            for k in list(Spider._preparsed_at)[:200]:
                Spider._preparsed_at.pop(k, None)
                Spider._preparsed.discard(k)
        Spider._preparse_gen += 1
        gen = Spider._preparse_gen
        def run():
            try:
                import threading as _t
                if delay:
                    _t.Event().wait(delay)
                if gen != Spider._preparse_gen:
                    return  # 用户已滑到新页,旧批让路不抢带宽
                _waited = 0.0
                while _waited < 1.5 and (Spider._pic_running.get(0, 0) > 0 or
                        any(q[0] == 0 for q in (Spider._pic_queue or []))):
                    _t.Event().wait(0.2); _waited += 0.2  # tv164s2:当前页海报没齐预解析不抢带宽
                if gen != Spider._preparse_gen:
                    return
                from concurrent.futures import ThreadPoolExecutor as _TPE
                _l8 = [vf for vf in targets if "lesbian8.com" in vf[0]]
                _oth = [vf for vf in targets if "lesbian8.com" not in vf[0]]
                if _oth:
                    _ex = _TPE(max_workers=3)
                    list(_ex.map(lambda vf: self.detailContent([vf[0]], _force_play=vf[1], _bg=True), _oth))
                    _ex.shutdown(wait=False)
                for vf in _l8:  # tv164s4:Lesbian8预解析串行1路,不与海报/起播抢限流主机
                    if gen != Spider._preparse_gen:
                        break
                    self.detailContent([vf[0]], _force_play=vf[1], _bg=True)
            except Exception:
                pass
        try:
            import threading
            threading.Thread(target=run, daemon=True).start()
        except Exception:
            pass
    def _preparse_lines(self, res, force=False, only_first=False):
        # tv164s:详情打开即并行预解析全部画质线,默认720优先,切档也命中缓存;全局4路限流不抢前景
        try:
            import threading
            if Spider._preparse_sem is None:
                Spider._preparse_sem = threading.BoundedSemaphore(4)
            parts = res["list"][0]["vod_play_url"].split("$$$")
            flags = res["list"][0]["vod_play_from"].split("$$$")
            def _one(i, part):
                try:
                    if i:
                        import threading as _t2
                        _t2.Event().wait(0.15 * i)  # 默认线先跑
                    with Spider._preparse_sem:
                        _f, _r = part.split("$", 1)
                        self.playerContent(flags[i] if i < len(flags) else flags[0], _r, [],
                                           _force=force, _bg=True)
                except Exception:
                    pass
            for i, part in enumerate(parts[:1] if only_first else parts):  # tv164s:后台预解析只默认线,详情打开才并行全部线防8条x3线风暴抢起播
                threading.Thread(target=_one, args=(i, part), daemon=True).start()
        except Exception:
            pass
    def _bg_refresh(self, key, tid, upstream):
        if getattr(Spider, "_refreshing", None) is None:
            Spider._refreshing = set()
        if key in Spider._refreshing or len(Spider._refreshing) >= 4:  # tv151:下页预取4路
            return
        Spider._refreshing.add(key)
        def run():
            try:
                import threading as _t
                while time.time() < getattr(Spider, "_play_pause_until", 0):
                    _t.Event().wait(0.5)  # tv164s:点播中下页预取让路
                r = self._category_once(tid, upstream)
                if r.get("list"):
                    self._cache_put(key, r)
                    self._shrink_list(r["list"][:16], prio=1)  # tv152:下批两页海报一并预热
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
                    sec = int(mm.group(1)) * 3600 + int(mm.group(2)) * 60 + int(mm.group(3)) \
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
        if ("masturbation" in tid and site != "pornyteen") or tid == "teenxy|fingering":  # tv164s9:PornyTeen官网自慰分类24条标题不带词,过滤后只剩3条故豁免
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
        pics = re.findall(r'[xz]-image-loader-url="(https://[^"]+)"', text or "") or \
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
        try:  # 壳子带pycryptodome时走C加速，纯Python逐块解密在手机上慢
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
                if rnd < 10:  # inv mix columns
                    for c in range(4):
                        a0, a1, a2, a3 = st[c * 4:c * 4 + 4]
                        st[c * 4:c * 4 + 4] = [
                            m14[a0] ^ m11[a1] ^ m13[a2] ^ m9[a3],
                            m9[a0] ^ m14[a1] ^ m11[a2] ^ m13[a3],
                            m13[a0] ^ m9[a1] ^ m14[a2] ^ m11[a3],
                            m11[a0] ^ m13[a1] ^ m9[a2] ^ m14[a3]]
                st = [st[((i // 4 - i % 4) % 4) * 4 + i % 4] for i in range(16)]  # inv shift rows
                st = [inv[b] for b in st]
            st = [st[i] ^ w[i] ^ prev[i] for i in range(16)]
            out += bytes(st)
            prev = list(data[off:off + 16])
        return bytes(out)
    def _aijiao_play(self, page):
        slug = page.rstrip("/").split("/")[-1]
        text = self._fetch("https://aijiaox.com/embed/%s/" % slug,
                           "https://aijiaox.com/", timeout=2, minlen=500)
        mm = re.search(r'data-video_id="(\d+)"', text or "")
        if not mm:
            text = self._fetch(page, "https://aijiaox.com/", timeout=2, minlen=5000)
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
                          data="{}", timeout=(1.5, 3))  # tv164s2:爱交playback封顶
            data = (r.json() or {}).get("data") or {}
            return (data.get("streams") or {}).get("main") or ""
        try:
            from concurrent.futures import ThreadPoolExecutor, as_completed
            ex = ThreadPoolExecutor(max_workers=3)
            futs = [ex.submit(_post) for _ in range(3)]
            try:
                for f in as_completed(futs, timeout=3.5):  # tv164s2:爱交竞速封顶3.5秒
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
        _end = False  # tv151:真没货才True;抓空/年龄墙False,池子会重试跳页不锁死下滑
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
                    ex = ThreadPoolExecutor(max_workers=8)  # tv163:28路并发连接超时全空(Nikia池空实锤),降8路核心站先跑
                    futs = [ex.submit(j) for j in jobs]
                    _t0 = time.time()
                    try:
                        for f in as_completed(futs, timeout=6):
                            try:
                                pool += f.result() or []
                            except Exception:
                                pass
                            if time.time() - _t0 > 2.2 and len(pool) > 200:
                                break  # tv145:货真够才早出,防只剩spam站9条
                            if time.time() - _t0 > 3.0 and len(pool) >= 40:
                                break  # tv163:货够5页早出,不等慢站拖空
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
                pool.sort(key=_rank)  # WOWGIRLS优先;大海报后置由分页层处理不埋没TEENXY
                _seen_name, _dedup = set(), []
                for v in pool:
                    _k = _norm(v["vod_name"])
                    if _k and _k in _seen_name:
                        continue  # 同一片跨站重复只留首条(优先序靠前者)
                    _seen_name.add(_k)
                    _dedup.append(v)
                vids = _dedup
                _end = True  # Nikia合并池一次出全
            elif site == "xv":
                if path == "home":
                    url = "https://www.xvideos.com/" if page <= 1 else \
                        "https://www.xvideos.com/new/%d" % (page - 1)
                else:
                    url = "https://www.xvideos.com/?k=%s&p=%d" % (quote(path), page - 1)
                vids = self._parse_xv(self._fetch_race(url, "https://www.xvideos.com/", marker="thumb-block"),
                                      "https://www.xvideos.com", "XVideos")
            elif site == "xnxx":
                if path == "all":
                    url = "https://www.xnxx.com/search/a/%d" % (page - 1)
                elif path == "home":
                    url = "https://www.xnxx.com/best/2026-12" if page <= 1 else \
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
            elif site == "porndoe":
                vids = self._porndoe_list(page, path)
            elif site == "youjizz":
                vids = self._youjizz_list(page, path)
            elif site == "lesbian8":
                vids = self._lesbian8_list(page, path)
            elif site == "pornyteen":
                vids = self._pornyteen_list(page, path)
            elif tid in self.TEENXY_COLD_MERGE:
                # tv159泰国/tv163冷门国家:官网搜索真薄(1-7条),跨站合并同国家真内容补量。
                # 标题必须含国家词才收,不混其他国家;TEENXY优先,备注标站名。
                # tv163:直抓轻量job不递归竞速(递归16路连接打爆全空),TEENXY扩词兜底不倒退。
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
                                    break  # 货够早出,不等慢站拖首载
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
                                continue  # 同一片跨站重复只留首条(TEENXY优先)
                            _seen_name.add(_k)
                            vids.append(v)
            elif tid in self.TEENXY_MERGE:
                _end = True  # 合并池一次出全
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
                        ex = ThreadPoolExecutor(max_workers=8)  # tv159:精选扩词6词并行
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
            else:  # teenxy
                path = (path or "search/Nikia").strip("/")
                url = "%s/%s/" % (self.HOST, path) if page <= 1 else \
                    "%s/%s/%d/" % (self.HOST, path, page)
                text, final, status = self._fetch_full(url, self.HOST + "/")
                if status == 404 or final.rstrip("/").endswith("/404") \
                        or "404 Not Found" in text or "Best teens of the week" in text:
                    vids = []
                    _end = True
                elif page > 1 and not final.rstrip("/").endswith("/%s/%d" % (path, page)):
                    vids = []  # 小分类第2页被重定向回第1页，锁页不冒充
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
        if site == "nikia" or tid in self.TEENXY_MERGE or tid in self.TEENXY_COLD_MERGE or tid == "cb|chinese":  # tv163冷门合并池
            pagecount = 1  # 合并池一次出全，靠切片翻页，total报真数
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
        # tv156:1080/720/480三档可选,默认720第一线。逐站官网实测有哪档给哪档,没有不虚标。
        p = page or ""
        if p.startswith(("cb|", "sc|")):
            return [("720P直播", "720"), ("1080P有才真", "1080"), ("480P", "480")]  # tv164s:直播按房间实际档,1080有才真不虚标
        if "sunporno.com" in p:
            return [("480P", "480")]  # SunPorno官网480单档,无720/1080不虚标
        if any(h in p for h in ("xvideos.com", "xnxx.com")):
            return [("480P", "480"), ("360P省流", "360")]  # 官网master实测最高854x480,无720/1080
        if any(h in p for h in ("txxx.com", "hclips.com", "upornia.com", "hdzog.com", "pornzog.com")):
            return [("720P", "720")]  # KVS正片单档HQ,ffprobe实测1280x720,无其他档
        if "aijiaox.com" in p:
            return [("正片单档", "720")]
        if "teenxy.com" in p:
            return [("正片单档", "720")]  # tv163:ffprobe实测360线与720线同流(官网get_file单档),删假360省流,源啥画质啥档
        if "lesbian8.com" in p:
            return [("高清", "720")]  # tv164s3:官网单档HD流,不虚标1080/多档切换
        if "javtiful.com" in p or "123av.com" in p:
            return [("720P", "720")]  # tv160:两站官网实测720单档正片,无1080/480不虚标
        if "sexvid.xxx" in p:
            return [("720P", "720"), ("480P", "480")]  # tv161:官网get_file实测720/480真档
        if "zbporn.com" in p:
            return [("720P", "720"), ("360P省流", "360")]  # tv161:主档新片真720(老片源低清如实),360省流档
        if "koreanpornmovie.com" in p:
            return [("正片单档", "720")]  # tv162:韩国站新片实测真1280x720正片60-75分钟,老片源480/360如实单档不虚标720
        if "porndoe.com" in p:
            return [("720P", "720"), ("480P", "480")]  # tv164s:PornDoe免费真档720/480,1080注册门槛不给线不虚标
        if "pornyteen.com" in p:
            return [("正片单档", "720")]  # tv164s9:官网单文件mp4,抽测新片真1280x720/老片源低清如实,无多档不虚标
        if "youjizz.com" in p:
            return [("720P", "720"), ("1080P有才真", "1080"), ("480P", "480")]  # tv164s:YouJizz真档720/480,1080部分片才有如实标
        if "porndig.com" in p:
            return [("720P", "720"), ("1080P有才真", "1080"), ("540P省流", "540")]  # tv162:player实测360/540/720/1080多档,无480不虚标
        if "eporner.com" in p:
            return [("720P", "720"), ("480P", "480")]  # 官网labels最高720p
        if "porntrex.com" in p:
            return [("720P", "720"), ("1080P有才真", "1080")]  # tv164s:ffprobe实测720=1280x720/1080=1920x1080,个别片无1080有才真
        if "pornone.com" in p:
            return [("官网高清档", "720"), ("官网超清档有才真", "1080")]  # tv164s:ffprobe实测高清线=720x406宽档非720高,不标720P虚标;超清部分片才有
        if "empflix.com" in p:
            return [("官网单档", "720")]  # tv163:ffprobe实测官网只给单文件(480x268/480x360),旧720/1080/480三线同流虚标全删
        if "xhamster.com" in p:
            return [("720P有才真", "720"), ("1080P有才真", "1080"), ("480P", "480")]  # tv164s:xHamster个别片源最高240,720有才真如实标不虚标
        if any(h in p for h in ("pornhub.com", "youporn.com", "redtube.com", "tube8.com",
                                "thumbzilla.com")):
            return [("720P", "720"), ("1080P有才真", "1080"), ("480P", "480")]  # tv164s:ffprobe抽样PH个别片无1080回720,1080有才真如实标
        if p.startswith("beeg|"):
            return [("720P", "720"), ("1080P有才真", "1080"), ("480P", "480")]  # tv164s:Beeg master真三档
        if "rule34video.com" in p:
            return [("720P", "720"), ("1080P有才真", "1080"), ("480P", "480")]  # tv164s:Rule34部分片才有1080,如实标
        return [("正片单档", "720")]  # tv164s:未知站不虚标三档,官网单档如实
    def _detail_pic(self, page, pic):
        cached = Spider._pic_cache.get(page) or ""
        u = cached or self._shrink_pic(pic)
        if "pornone.com" in (page or "") and u:
            return re.sub(r"/d(\d+\.jpg)", r"/b\1", u)
        if str(page).startswith("sc|") and "-thumb-big" in u:
            return u.replace("-thumb-big", "")
        return u
    def detailContent(self, ids, _force_play=False, _bg=False):
        page = ids[0] if ids else self.HOST + "/search/Nikia/"
        if not _bg:
            self._fg_priority()  # tv164s:用户点开详情即前景优先,后台让路保起播
        _dk = "detail|" + str(page)
        _hit = Spider._cache.get(_dk)
        if _hit and time.time() - _hit[0] < 1200:
            if not str(page).startswith(("cb|", "sc|")):
                self._preparse_lines(_hit[1], force=_force_play, only_first=_bg)  # tv164s:详情缓存命中预解析(前景全部线/后台只默认线)
            return _hit[1]
        title, pic, page_text = "", "", ""
        if page.startswith("beeg|"):
            title = "Beeg视频 " + page[5:]
        elif page.startswith("cb|"):
            title = page[3:] + " 直播间"
        elif page.startswith("sc|"):
            title = page[3:] + " 直播间"
        elif page in Spider._pic_cache:
            title = Spider._title_cache.get(page) or \
                page.rstrip("/").split("/")[-1].replace("-", " ").replace("_", " ").strip() or "视频"
            pic = Spider._pic_cache.get(page) or ""
        else:
            title = page.rstrip("/").split("/")[-1].replace("-", " ").replace("_", " ").strip() or "视频"
            try:
                ua = self.DUA if any(h in page for h in ("pornhub.com", "xhamster.com")) else self.UA
                if any(h in page for h in ("xvideos.com", "xnxx.com")):
                    text = self._fetch(page, page, ua=ua, tries=2, marker="setVideoHLS", timeout=2)
                else:
                    text = self._fetch(page, page, ua=ua, tries=1, minlen=2000, timeout=2.5)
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
                       ("lesbian8.com", "Lesbian8"), ("eporner.com", "Eporner"),
                       ("empflix.com", "EmpFlix"), ("pornone.com", "PornOne"),
                       ("sunporno.com", "SunPorno"), ("pornzog.com", "PornZog"),
                       ("rule34video.com", "Rule34"), ("txxx.com", "TXXX"),
                       ("hclips.com", "HClips"), ("upornia.com", "Upornia"),
                       ("hdzog.com", "HDZog"), ("javtiful.com", "Javtiful"),
                       ("123av.com", "123AV"), ("sexvid.xxx", "Sexvid"),
                       ("zbporn.com", "ZBPorn"), ("koreanpornmovie.com", "韩国粉嫩"),
                       ("porndig.com", "PornDig"), ("porndoe.com", "PornDoe"),
                       ("youjizz.com", "YouJizz"), ("pornyteen.com", "PornyTeen")):
            if _h in page:
                _site = _n
                break
        if page.startswith("beeg|"):
            _site = "Beeg"
        # tv157:线路名纯画质(720P/1080P/480P),去站名前缀·防壳子不认/看不见选择;站名进remarks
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
        self._cache_put(_dk, _res)  # tv148:详情全缓存,播放界面重复打开秒开
        if not str(page).startswith(("cb|", "sc|")):
            self._preparse_lines(_res, force=_force_play, only_first=_bg)  # tv164s:详情打开即并行预解析全部线(旧版两线串行),后台只默认线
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
                        "limit": 10, "total": len(_all)}  # tv141:搜索每页10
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
            if status == 404 or final.rstrip("/").endswith("/404") \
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
                    continue  # tv163:搜索也剔8分钟封顶(含TXXX)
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
            lambda: self._youjizz_list(1, "search/" + quote(ekey)),
            lambda: self._porndoe_search(ekey),
            lambda: self._lesbian8_search(ekey),
            lambda: self._pornyteen_search(ekey),  # tv164s9
        ] + [(lambda s=site: job_tube(s)) for site in self.TUBE] \
            + [(lambda h=h, l=l: job_txxx(h, l))
               for h, l in (("txxx.com", "TXXX"), ("hclips.com", "HClips"),
                            ("upornia.com", "Upornia"), ("hdzog.com", "HDZog"))]
        results = [[] for _ in jobs]
        try:
            from concurrent.futures import ThreadPoolExecutor, as_completed
            ex = ThreadPoolExecutor(max_workers=12)  # tv164s:搜索并发25->12,防一搜打满连接全超时出0条(猫源版同修)
            fut_map = {ex.submit(j): i for i, j in enumerate(jobs)}
            _done, _t0 = 0, time.time()
            try:
                for f in as_completed(fut_map, timeout=8):
                    try:
                        results[fut_map[f]] = (f.result() or [])[:12]
                    except Exception:
                        results[fut_map[f]] = []
                    _done += 1
                    if _done >= 30 or (_done >= 27 and time.time() - _t0 >= 6):  # tv164s9搜索加PornyTeen等齐数同步  # tv164s:搜索加PornDoe/YouJizz等齐数同步
                        break  # 等齐大半站就出,不等最慢2站拖满8秒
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
                if v.get("vod_id") in seen or self._is_short(v):  # tv163:搜索结果剔短片/封顶,直播保留
                    continue
                pic = v.get("vod_pic") or ""
                if pic and pic in seen_pic:
                    continue
                seen.add(v.get("vod_id"))
                if pic:
                    seen_pic.add(pic)
                vids.append(v)
        _cand = self._shrink_list(vids[:20], prio=0, wait=2.2)  # tv164s2:搜索海报等齐,已齐先出
        _rdy = [v for v in _cand if self._pic_ready(v.get("vod_pic"))]
        _unr = [v for v in _cand if not self._pic_ready(v.get("vod_pic"))]
        vids = (_rdy + _unr)[:10] + [v for v in self._shrink_list(vids[20:], prio=1)]
        self._cache_put("search|%s" % key.lower(), vids)
        self._preparse_first(vids[:8], delay=1.2)  # tv164s2:搜索海报齐再预解析
        return {"list": vids[:10], "page": 1,
                "pagecount": max(1, (len(vids) + 9) // 10),
                "limit": 10, "total": len(vids)}  # tv141:搜索每页10
    def _direct_url(self, page_url, quality="720"):
        if self.isVideoFormat(page_url):
            return page_url
        _cached_page = Spider._cache.get("fetch|" + page_url)
        if _cached_page and _cached_page[1] and len(_cached_page[1]) >= 2000:
            text = _cached_page[1]  # tv164s:主解析已抓过页,兜底不再重抓一遍拖起播
        else:
            text = self._fetch_race(page_url, page_url, minlen=2000, n=2, timeout=2)  # tv164s:兜底竞速封顶2秒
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
                height = min(int(res.group(1)), int(res.group(2))) if res else 0  # tv155:竖屏720x1280按720档
                if not height and name:
                    nm = re.search(r"(\d+)", name.group(1))
                    height = int(nm.group(1)) if nm else 0
                for j in range(i + 1, min(i + 3, len(lines))):
                    u = lines[j].strip()
                    if u and not u.startswith("#"):
                        if "h265" not in u.lower() and "hevc" not in u.lower():
                            # tv163:xHamster variant全av1旧版全排除回master自适应假档;换h264同档真播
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
    _play_cache = {}
    def playerContent(self, flag, id, vipFlags, _force=False, _bg=False):
        _pk = "play|%s|%s" % (flag, id)
        live = str(id).startswith(("cb|", "sc|"))
        if not _bg:
            self._fg_priority()  # tv164s:前景点播暂停后台抢带宽
        _own_lock = None
        if not live:
            _hit = Spider._play_cache.get(_pk)
            _pttl = 180 if "porndoe.com" in str(id) else 600  # tv164s8:PornDoe令牌绑IP,缓存太久IP变了403
            if _hit and time.time() - _hit[0] < _pttl and not _force:  # tv164s:直链独立缓存,不被海报分类挤掉
                return _hit[1]
            _ev = Spider._play_locks.get(_pk)
            if _ev is not None and not _force:
                _ev.wait(3)  # tv164s:预解析在跑等它3秒,超时自己竞速解析不等龟速
                _hit = Spider._play_cache.get(_pk)
                if _hit and time.time() - _hit[0] < _pttl:
                    return _hit[1]
            if Spider._play_locks.get(_pk) is None:
                import threading
                _own_lock = threading.Event()
                Spider._play_locks[_pk] = _own_lock
        try:
            _res = self._player_once(flag, id, vipFlags)
        finally:
            if _own_lock is not None:
                Spider._play_locks.pop(_pk, None)
                _own_lock.set()
        if _res.get("url") and not live and _res.get("parse") != 1:
            if len(Spider._play_cache) > 300:
                for _k in list(Spider._play_cache)[:80]:
                    Spider._play_cache.pop(_k, None)
            Spider._play_cache[_pk] = (time.time(), _res)  # tv163:嗅探失败不缓存防毒死
        return _res
    def _player_once(self, flag, id, vipFlags):
        page = id or self.HOST
        quality = "720"
        if "|" in page and not page.startswith(("beeg|", "cb|", "sc|")):
            page, quality = page.rsplit("|", 1)
        elif page.startswith(("beeg|", "cb|", "sc|")) and page.count("|") >= 2:
            page, quality = page.rsplit("|", 1)
        if quality not in ("1080", "720", "540", "480", "360"):
            quality = "720"  # tv156:三档可选默认720,线路id带档位
        headers = {"User-Agent": self.UA, "Referer": page if page.startswith("http") else self.HOST + "/"}
        def ok(url, hdr=None, fmt=None):
            # tv156:master中央选所选档,不直给播放器自适应从低档起播(假720糊因)
            if url and (".m3u8" in url or "_TPL_" in url or "media=hls" in url) and not page.startswith(("cb|", "sc|")):  # tv163:Beeg master无.m3u8后缀漏选档  # tv157:TEENXY_TPL_模板master无.m3u8后缀,旧版漏选档播放器自适应360假720
                try:
                    _mk = "master|" + url
                    _hit = Spider._cache.get(_mk)
                    if _hit and time.time() - _hit[0] < 600:
                        _mt = _hit[1]
                    else:
                        _ref = (hdr or {}).get("Referer") or (page if page.startswith("http") else ("https://beeg.com/" if page.startswith("beeg|") else self.HOST + "/"))  # tv164s7:123AV等master只认embed Referer,用详情页Referer抓必403选不了档
                        _mt = self._fetch(url, _ref, ua=(hdr or {}).get("User-Agent") or self.DUA, tries=1, timeout=1.2) or ""  # tv164s2:master选档只抓一跳封顶1.2秒
                        if "#EXTM3U" in _mt:
                            self._cache_put(_mk, _mt)  # tv164s:variant单档playlist也缓存,不重抓一跳
                    if "#EXT-X-STREAM-INF" in _mt:
                        url = self._pick_variant(url, _mt, quality)
                except Exception:
                    pass
            _r = {"parse": 0, "jx": 0, "playUrl": "", "url": url, "header": hdr or headers}
            if fmt:
                _r["format"] = fmt  # tv164s5:终址是remote_control.php,标明mp4防壳子嗅探不认
            return _r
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
            elif "lesbian8.com" in page:
                u = self._lesbian8_play(page, quality)
                if u:
                    return ok(u, {"User-Agent": self.UA, "Referer": page}, fmt="video/mp4")  # tv164s5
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
                    return ok(u, {"User-Agent": self.UA})  # 关键：不带Referer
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
            elif "porndoe.com" in page:
                u, _fmt = self._porndoe_play(page, quality)
                if u:
                    return ok(u, {"User-Agent": self.UA, "Referer": page}, fmt=_fmt)  # tv164s8:代理HLS/直mp4
            elif "youjizz.com" in page:
                u = self._youjizz_play(page, quality)
                if u:
                    return ok(u, {"User-Agent": self.DUA, "Referer": page})
            elif "pornyteen.com" in page:
                u = self._pornyteen_play(page, quality)
                if u:
                    return ok(u, {"User-Agent": self.DUA, "Referer": page}, fmt="video/mp4")  # tv164s9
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
        text = self._fetch_race(page, page, marker="setVideoHLS", timeout=2)
        text = (text or "").replace("\\/", "/")
        m = re.search(r"setVideoHLS\('([^']+)'\)", text)
        if not m:
            m = re.search(r'(https?://[^\s"\'<>]+\.m3u8[^\s"\'<>]*)', text)
            if not m:
                return ""
            master = m.group(1)
        else:
            master = m.group(1)  # 含逗号token完整保留
        return master  # tv153:少抓一跳选档,master给播放器自适应起播快
    def _ph_play(self, page, quality):
        text = self._fetch_race(page, page, marker=".m3u8", ua=self.DUA, timeout=2)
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
        return master  # tv153:少抓一跳选档,master给播放器自适应起播快
    def _mg_play(self, page, quality):
        """RedTube/YouPorn/Tube8/Thumbzilla：mediaDefinitions 差一跳取真HLS。
        tv140:令牌绑页面session cookie,同session抓页+跳链;
        tv144:3个新session并行竞速破年龄墙随机版(串行重试最慢12秒),先通先播。"""
        def _one():
            try:
                sess = self._session(new=True)
                r = sess.get(page, headers={"User-Agent": self.UA, "Referer": page}, timeout=(1.5, 3))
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
                rr = sess.get(hop, headers={"User-Agent": self.UA, "Referer": page}, timeout=(1.5, 3))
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
                return master  # tv153:少抓一跳选档起播快
            except Exception:
                return ""
        try:
            from concurrent.futures import ThreadPoolExecutor, as_completed
            ex = ThreadPoolExecutor(max_workers=3)
            futs = [ex.submit(_one) for _ in range(3)]
            try:
                for f in as_completed(futs, timeout=3.5):  # tv164s2:MG竞速封顶3.5秒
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
        text = self._fetch_race(page, page, marker="mediaDefinition", timeout=2.5)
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
        raw = self._fetch(hop, page, tries=1, timeout=2.5)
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
        return master  # tv153:少抓一跳选档起播快
    def _xhamster_play(self, page, quality):
        text = self._fetch_race(page, page, marker=".m3u8", ua=self.DUA, timeout=2)
        text = (text or "").replace("\\/", "/")
        masters = re.findall(r"https://video-nss[a-z-]*\.xhcdn\.com/[^\"']+\.m3u8[^\"']*", text)
        masters = [u.split(" ")[0].strip("\"'") for u in masters]  # 逗号保留
        if masters:
            return masters[0]  # tv153:少抓一跳选档起播快
        mp4 = re.findall(r"https://video[^\"']*\.xhcdn\.com/[^\"']+\.mp4[^\"']*", text)
        mp4 = [u for u in mp4 if "trailer" not in u.lower() and "thumb" not in u.lower()]
        if not mp4:
            return ""
        def _h(u):
            mm = re.search(r"(\d+)p\.h264\.mp4|/(\d+)p\.mp4", u)
            return int(mm.group(1) or mm.group(2)) if mm else 0
        mp4 = sorted(set(mp4), key=_h, reverse=True)  # 回退取最高档，不拿144p冒充1080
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
                    text = self._fetch_race(page, page, marker="get_file", timeout=2.5)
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
        # tv164s7:get_file令牌绑kt_acctoken cookie,同session抓详情+跟302拿终址,绝不裸给get_file(裸拉403)
        for _try in range(3):
            try:
                sess = self._session(new=True)
                kw = {"verify": False} if _try == 2 else {}
                r = sess.get(page, headers={"User-Agent": self.DUA, "Referer": "https://rule34video.com/"},
                             timeout=(2, 4), **kw)
                text = (r.text or "").replace("\\/", "/").replace("&amp;", "&")
                urls = re.findall(r"https://rule34video\.com/get_file/[^\"']+?\.mp4/\?v-acctoken=[^\"']+", text)
                urls = [u for u in urls if "_preview" not in u and "download=true" not in u]
                if not urls:
                    continue
                pick = ""
                for want in self._want_order(quality):
                    cand = [u for u in urls if "_%sp" % want in u]
                    if cand:
                        pick = cand[0]
                        break
                pick = pick or urls[0]
                rr = sess.get(pick, headers={"User-Agent": self.DUA, "Referer": page},
                              timeout=(2, 4), stream=True, allow_redirects=False, **kw)
                loc, status = rr.headers.get("Location") or "", rr.status_code
                rr.close()
                if loc.startswith("http"):
                    return loc
                if status in (200, 206):
                    return pick
            except Exception:
                continue
        return ""
    _LESBIAN8_MALE = ("stepson", "stepdad", "step-son", "step-dad", "cock", "dick",
                      "bbc", "creampie", "blowjob", "deepthroat", "his ", " husband",
                      "spouse", "teacher", "shemale", "she-male", "transsexual",
                      "fucked by", "banged by", "drilled", "throat hard", "cum in",
                      "facial", "swallow", "gangbang", "cuckold", "hotwife")
    def _parse_lesbian8(self, page_html):
        # tv164s3:Lesbian8卡片23条/页,海报320x180小图整页快;标题过滤男女垃圾保女同
        items, seen = [], set()
        for block in (page_html or "").split('class="item')[1:]:
            block = block[:4000]
            m = re.search(r'href="(https://www\.lesbian8\.com/videos/\d+/[^"]+/)" title="([^"]+)"', block)
            if not m or m.group(1) in seen:
                continue
            seen.add(m.group(1))
            title = self._clean(m.group(2))
            low = title.lower()
            if not title or any(w in low for w in self.BLOCK_WORDS) \
                    or any(w in low for w in self._LESBIAN8_MALE):
                continue
            pic_m = re.search(r'(?:src|data-original)="(https://www\.lesbian8\.com/contents/videos_screenshots/[^"]+\.jpg)"', block)
            dur_m = re.search(r'class="duration">([\d:]+)</div>', block)
            items.append({"vod_id": m.group(1), "vod_name": title,
                          "vod_pic": pic_m.group(1) if pic_m else "",
                          "vod_remarks": ("Lesbian8 " + (dur_m.group(1) if dur_m else "")).strip()})
            if len(items) >= 60:
                break
        return items
    def _lesbian8_list(self, page, path):
        path = (path or "categories/asian").strip("/")
        url = "https://www.lesbian8.com/%s/" % path
        if page > 1:
            url += "%d/" % page
        # tv164s4:单路抓不竞速,3路同主机抢限流拖海报/起播(单路实测0.49-1.6秒)
        text = self._fetch(url, "https://www.lesbian8.com/", marker="/videos/",
                           ua=self.DUA, timeout=3.5, tries=2)
        return self._parse_lesbian8(text)
    def _lesbian8_search(self, key):
        text = self._fetch("https://www.lesbian8.com/search/%s/" % quote(key),
                           "https://www.lesbian8.com/", marker="/videos/",
                           ua=self.DUA, timeout=3, tries=2)  # tv164s4:单路不竞速
        return self._parse_lesbian8(text)
    def _lesbian8_play(self, page, quality):
        # tv164s5:video_url的get_file绑kt_acctoken cookie,直给壳子无cookie裸拉403=真机播不了。
        # 同session抓详情(不走页面缓存防令牌/cookie错配)+跟302到media终址,终址裸拉206真720。
        for _try in range(2):
            try:
                sess = self._session() if _try == 0 else self._session(new=True)
                r = sess.get(page, headers={"User-Agent": self.DUA,
                             "Referer": "https://www.lesbian8.com/"}, timeout=(2, 4))
                m = re.search(r"video_url:\s*'([^']+\.mp4/[^']*)'", r.text or "")
                if not m:
                    continue
                rr = sess.get(m.group(1), headers={"User-Agent": self.DUA,
                              "Referer": page}, timeout=(2, 4), allow_redirects=False)
                loc = rr.headers.get("Location") or ""
                if loc.startswith("http"):
                    return loc + ("&x=.mp4" if "?" in loc else "?x=.mp4")
                if rr.status_code in (200, 206):
                    return m.group(1)
            except Exception:
                continue
        return ""
    def _eporner_play(self, page, quality):
        text = self._fetch_race(page, page, marker="EP.video.player", minlen=50000, timeout=3)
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
        raw = self._fetch(api, page, headers={"X-Requested-With": "XMLHttpRequest"}, tries=1, timeout=3)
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
        text = self._fetch_race(page, page, marker=".mp4", timeout=2.5)
        if ".mp4" not in (text or ""):  # tv164s7:竞速超时/年龄墙无重试=解析失败,单路桌面UA再抓一次
            text = self._fetch(page, page, ua=self.DUA, marker=".mp4", timeout=4, tries=2) or text
        text = (text or "").replace("\\/", "/").replace("&amp;", "&")
        pairs = []
        for m in re.finditer(r"(https://[^\"']*empflix\.com/[^\"']*?-(\d+)p\.mp4\?[^\"']+)", text):
            url = m.group(1).split(" ")[0].strip("\"'")
            if "trailer" not in url.lower():
                pairs.append((int(m.group(2)), url))  # secure=...,timestamp 完整保留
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
        text = self._fetch_race(page, page, marker="vid2", timeout=2.5)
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
        text = self._fetch_race(page, page, marker="/embed/", timeout=2.5)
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
                    text = self._fetch_race(page, "https://www.porntrex.com/", marker="get_file", minlen=2000, n=2, timeout=2)  # tv164s2:Porntrex竞速2秒,失败有第二轮同session兜底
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
                                             "Range": "bytes=0-1023"}, timeout=(1, 1.5), stream=True)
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
                mr = sess.get(cands[0], headers=headers, timeout=(1.5, 3))
                master_url, master_text = mr.url, mr.text or ""
                if "#EXTM3U" in master_text:
                    self._cache_put("master|" + master_url, master_text)  # tv164s:master/variant都入缓存,选档不重复抓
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
                               "https://beeg.com/", marker=".m3u8", n=2, timeout=2)  # tv164s2:Beeg竞速2秒
        path = (raw or "").strip().strip("\"'")
        if not path or (".m3u8" not in path and "media=hls" not in path):
            raw = self._fetch("https://store.externulls.com/video/play_url/%s" % fid,
                              "https://beeg.com/", tries=1, timeout=1.5)  # tv164s2:Beeg重试封顶
            path = (raw or "").strip().strip("\"'")
        if not path or (".m3u8" not in path and "media=hls" not in path):
            return ""
        master = path if path.startswith("http") else "https://video.beeg.com/" + path.lstrip("/")
        return master  # tv153:少抓一跳选档起播快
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
            return []  # 合并池在第1页，靠切片翻页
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
                              "https://chaturbate.global/%s/" % user, tries=1, timeout=4,
                              data={"room_slug": user},
                              headers={"X-Requested-With": "XMLHttpRequest"})
            try:
                data = json.loads(raw)
            except Exception:
                return ""
        master = data.get("url") or ""
        if master and ".m3u8" in master:
            # tv163:CB音频是单独EXT-X-MEDIA轨,旧版只给视频variant=没声音。
            # 走本地代理过滤master:只留所选档视频+音频轨,起播跳数不变(代理抓master替旧版选档抓)
            proxy = self._proxy_base()
            sep = "&" if "?" in proxy else "?"
            return "%s%surl=%s&type=cb&quality=%s" % (
                proxy, sep, quote(base64.b64encode(master.encode()).decode()),
                quality if quality in ("1080", "720", "480") else "720")
        return master
    def _cb_filter_master(self, master_url, text, quality):
        # 只留所选档variant+全部音频MEDIA轨,URI补全绝对地址,播放器拿到带声音的master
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
            mtext = self._fetch(master, "https://stripchat.com/", timeout=2.5)
            psch = re.findall(r"#EXT-X-MOUFLON:PSCH:v2:([^\s]+)", mtext or "")
            usable = [p for p in psch if p in self.SC_KEY_MAP]
            for pkey in usable:
                mt2 = self._fetch(master + "?psch=v2&pkey=" + pkey,
                                  "https://stripchat.com/", timeout=2.5)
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
                        pick = max(_below)[1] if _below else min(_hs)[1]  # tv156:直播按房间档选最接近真实档
                    elif _hs:
                        pick = max(_hs)[1] if quality == "source" else variants[0][1]
                    else:
                        pick = variants[0][1]
                vtext = self._fetch(pick, "https://stripchat.com/", timeout=2.5)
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
            proxy, sep, quote(base64.b64encode(variant.encode()).decode()), pkey)  # 无localProxy的壳子回退直给variant（广告/加密分片风险，公告已注明）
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
            if param.get("type") == "pic":  # tv149:海报代理,带Referer抓取+缓存,壳子串行拿本地秒出
                return self._pic_fetch(url)
            if param.get("type") == "img":  # tv152:爱交海报走统一预取/解密缓存
                if url in getattr(Spider, "_img_cache", {}):
                    return Spider._img_cache[url]
                self._pic_enqueue(["img:" + url], prio=0)
                self._pic_wait(["img:" + url], 2.0)
                return getattr(Spider, "_img_cache", {}).get(url) or self._img_fetch(url)
            if param.get("type") in ("pd", "pdseg"):  # tv164s8:PornDoe代理HLS,拉流与抽链同IP同Referer保CDN77令牌对版
                _ref = base64.b64decode(param.get("ref") or "").decode() or "https://porndoe.com/"
                if param.get("type") == "pd":
                    text = self._fetch(url, _ref, timeout=4)
                    if "#EXTM3U" not in (text or ""):
                        return [502, "text/plain", "pd playlist fail"]
                    _proxy = self._proxy_base()
                    _sep = "&" if "?" in _proxy else "?"
                    def _seg(u):
                        _t = "pd" if ".m3u8" in u.split("?")[0] else "pdseg"  # master清单的子清单继续走pd改写,分片走pdseg
                        return "%s%surl=%s&type=%s&ref=%s" % (
                            _proxy, _sep, quote(base64.b64encode(urljoin(url, u).encode()).decode()), _t,
                            quote(base64.b64encode(_ref.encode()).decode()))
                    out = []
                    for line in text.splitlines():
                        ls = line.strip()
                        if ls and not ls.startswith("#"):
                            out.append(_seg(ls))
                        elif 'URI="' in line:
                            out.append(re.sub(r'URI="([^"]+)"', lambda m: 'URI="%s"' % _seg(m.group(1)), line))
                        else:
                            out.append(line)
                    return [200, "application/vnd.apple.mpegurl", "\n".join(out)]
                _cache = getattr(Spider, "_pd_seg_cache", None)
                if _cache is None:
                    _cache = Spider._pd_seg_cache = {}
                if url in _cache:
                    return _cache[url]
                _r = self._session().get(url, headers={"User-Agent": self.UA, "Referer": _ref},
                                         timeout=(2, 10))
                if _r.status_code != 200 or len(_r.content) < 1000:
                    return [502, "text/plain", "pd seg fail"]
                _out = [200, (_r.headers.get("content-type") or "video/MP2T").split(";")[0], _r.content]
                if len(_cache) > 12:
                    for _k in list(_cache)[:6]:
                        _cache.pop(_k, None)
                _cache[url] = _out
                return _out
            if param.get("type") == "cb":  # tv163:CB带音频轨master过滤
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
                  }.get(site)
        _tt0 = time.time()
        text = self._fetch_race(url, host + "/", ua=ua, minlen=5000, marker=marker)
        items = self._parse_tube(text, site)
        if not items and time.time() - _tt0 < 4:  # tv151:第二轮竞速只在首轮快空时跑,慢空不叠等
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
                                            "pornzog", "rule34", "lesbian8")):
                return u
        return good[0]
    def _parse_tube(self, page_html, site):
        name, host = self.TUBE[site]
        text = (page_html or "").replace("\\/", "/")
        items, seen, seen_pic = [], set(), set()
        def add(url, title, pic, remarks=None):
            if not url or url in seen:
                return
            seen.add(url)  # seen在过滤前add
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
                add(m.group(2), m.group(1), m.group(3))  # tv156:官网imageURL1280x720,旧thumbURL526x298糊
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
        if site == "pornone":
            anchors = list(re.finditer(
                r'<a href="(https://pornone\.com/[^/"]+/[^/"]+/\d+/)" class="[^"]*videocard', text))
            for i, am in enumerate(anchors):
                end = anchors[i + 1].start() if i + 1 < len(anchors) else am.start() + 6000
                card = text[am.start():end]
                url = am.group(1)
                tm = re.search(r'class="titlecont">\s*<div[^>]*>\s*([^<]+)', card) or \
                    re.search(r'<img[^>]*class="[^"]*thumbimg"[^>]*alt="([^"]+)"', card) or \
                    re.search(r'alt="([^"]{4,200})"', card)
                title = self._clean(tm.group(1)) if tm else ""
                if len(title) < 4:
                    parts = [x for x in url.rstrip("/").split("/") if x and not x.isdigit() and "." not in x]
                    title = (parts[-1].replace("-", " ").title() if parts else "PornOne视频")
                pic_m = re.search(r'<img[^>]*class="[^"]*thumbimg"[^>]*src="(https?://[^"]+)"', card) or \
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
            "thumbzilla": 'data-testid="video-box', "redtube": 'data-testid="video-box',  # 模特页属性后带换行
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
            dur = re.search(r'class="[^"]*duration[^"]*">\s*(?:<[^>]+>\s*)*([\d:]+)', card) or \
                re.search(r'class="mbtim"[^>]*>([^<]+)<', card) or \
                re.search(r'class="time">([^<]+)<', card)
            remarks = (name + " " + self._clean(dur.group(1))).strip() if dur else name
            add(url, title, pic, remarks)
            if len(items) >= 60:
                break
        return items
    # tv160新站javtiful+123av:粉嫩日本女优正片,720单档如实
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
            alt = re.search(r'alt="Thumbnail for ([^"]+)"', block) or \
                re.search(r'class="video-card__title" title="([^"]+)"', block)
            title = self._clean(alt.group(1)) if alt else \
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
        text = self._fetch(page, "https://javtiful.com/", ua=self.DUA, timeout=3.5,
                           marker="ticket", tries=2)
        tm = re.search(r'"playback":\{"ticket":"([^"]+)"', text or "")
        if not tm:
            return ""
        raw = self._fetch("https://javtiful.com/video/%s/playback" % vid, page,
                          ua=self.DUA, timeout=3.5, data={"ticket": tm.group(1)},
                          headers={"X-Requested-With": "XMLHttpRequest",
                                   "Accept": "application/json"})
        try:
            src = (json.loads(raw).get("sources") or [{}])[0].get("src") or ""
        except Exception:
            return ""
        if not src:
            return ""
        url = src if src.startswith("http") else "https://javtiful.com" + src
        try:  # 302跳R2直链,解析出最终地址给播放器少一跳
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
        text = self._fetch_race(url, "https://123av.com/en", ua=self.DUA, timeout=3,
                                marker="card__", n=2)  # tv164s8:2路竞速3秒封顶,旧串行2x5秒手机慢网超壳子耐心显空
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
            title = self._clean(tm.group(1)) if tm else \
                m.group(1).rstrip("/").split("/")[-1].upper()
            if any(w in title.lower() for w in self.BLOCK_WORDS):
                continue
            pic_m = re.search(r'(https://icdn\.123av\.me/img2/s\d+/[^"]+\.jpg[^"]*)', block)
            pic = pic_m.group(1).replace("&amp;", "&") if pic_m else ""
            pic = re.sub(r"/img2/s\d+/", "/img2/s540/", pic)  # tv164s8:s540清晰档实测64-85KB,s720档101-136KB整页等齐拖空
            dur = re.search(r'card__dur">\s*([\d:]+)', block)
            items.append({"vod_id": "https://123av.com" + m.group(1),
                          "vod_name": title, "vod_pic": pic,
                          "vod_remarks": ("123AV " + (dur.group(1) if dur else "")).strip()})
            if len(items) >= 60:
                break
        if not items:  # tv164s8:卡片结构变体兜底,按详情链接+就近海报抓,不整站空
            for m in re.finditer(r'href="(/en/v/[^"]+)"', page_html or ""):
                if m.group(1) in seen:
                    continue
                seen.add(m.group(1))
                block = (page_html or "")[max(0, m.start() - 2000):m.start() + 2000]
                pic_m = re.search(r'(https://icdn\.123av\.me/img2/s\d+/[^"]+\.jpg[^"]*)', block)
                pic = pic_m.group(1).replace("&amp;", "&") if pic_m else ""
                pic = re.sub(r"/img2/s\d+/", "/img2/s540/", pic)
                dur = re.search(r'card__dur">\s*([\d:]+)', block)
                items.append({"vod_id": "https://123av.com" + m.group(1),
                              "vod_name": m.group(1).rstrip("/").split("/")[-1].upper(),
                              "vod_pic": pic,
                              "vod_remarks": ("123AV " + (dur.group(1) if dur else "")).strip()})
                if len(items) >= 60:
                    break
        return items
    def _av123_play(self, page):
        for _try in range(2):  # tv164s7:embed/stream偶发空或令牌失效,整链重试一次不直接parse1
            text = self._fetch_race(page, "https://123av.com/en", ua=self.DUA, timeout=2.5,
                                    marker="episodes", n=2)  # tv164s8:详情2路竞速封顶起播
            text = (text or "").replace("\\\\/", "/").replace("\\/", "/").replace("\\u0022", '"')
            m = re.search(r'"url":"(https://[^"]+/e/[A-Za-z0-9_]+)[^"]*"', text) or \
                re.search(r"(https://[^\s\"']+/e/[A-Za-z0-9_]+)", text)
            if not m:
                continue
            embed = m.group(1)
            origin = re.match(r"(https://[^/]+)", embed).group(1)
            code = embed.rstrip("/").split("/")[-1]
            raw = self._fetch("%s/stream?id=%s" % (origin, code), embed,
                              ua=self.DUA, timeout=3.5)
            try:
                stream = (json.loads(raw).get("media") or {}).get("stream") or ""
            except Exception:
                stream = ""
            if stream:
                return stream, embed  # 播放须带embed Referer,否则CDN 403(实测,详情页Referer也不行)
        return "", "https://123av.com/"
    # tv161新站sexvid+zbporn:KVS结构,亚洲/日本粉嫩优先,画质如实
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
                pic = max(pics, key=_w)  # srcset最大档:sexvid428x241/zbporn396x297
            dur = re.search(r'class="time"><i[^>]*></i><span>([\d:]+)</span>', block) or \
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
        # tv164s7:get_file令牌绑kt_acctoken cookie,同session抓详情+跟302到CDN终址;
        # 旧版竞速抓页后换共享session跟跳403,还把get_file裸链给壳子=播放403。403换新session重试,绝不裸给
        for _try in range(3):
            try:
                sess = self._session(new=True)
                r = sess.get(page, headers={"User-Agent": self.DUA, "Referer": home},
                             timeout=(2, 4))
                text = (r.text or "").replace("\\/", "/").replace("&amp;", "&")
                files = sorted(set(re.findall(
                    r'https?://[^"\']+/get_file/[^"\']+\.mp4/\?v-acctoken=[^"\']+', text)))
                if not files:
                    files = sorted(set(re.findall(
                        r'https?://[^"\']+/get_file/[^"\']+\.mp4/[^"\']*', text)))
                files = [u for u in files if "_preview" not in u]
                if not files:
                    continue
                pick = ""
                cand = [u for u in files if "_%sp.mp4" % quality in u]
                if cand:
                    pick = cand[0]
                if not pick and quality in ("720", "1080"):
                    cand = [u for u in files if not re.search(r'_\d+p\.mp4', u)]
                    pick = cand[0] if cand else ""  # zbporn主档无后缀=720档,优先于360省流
                if not pick:
                    for want in self._want_order(quality):
                        cand = [u for u in files if "_%sp.mp4" % want in u]
                        if cand:
                            pick = cand[0]
                            break
                pick = pick or files[0]
                rr = sess.get(pick, headers={"User-Agent": self.DUA, "Referer": page},
                              timeout=(2, 4), stream=True, allow_redirects=False)
                loc, status = rr.headers.get("Location") or "", rr.status_code
                rr.close()
                if loc.startswith("http"):
                    return loc
                if status in (200, 206):
                    return pick
            except Exception:
                continue
        return ""
    # tv162新站koreanpornmovie+porndig:韩国粉嫩正片720单档/porndig亚洲多档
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
            pic_m = re.search(r'data-main-thumb="([^"]+)"', block) or \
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
            url = "https://koreanpornmovie.com/" if page <= 1 else \
                "https://koreanpornmovie.com/page/%d/" % page
        else:
            url = "https://koreanpornmovie.com/%s/" % path
            if page > 1:
                url += "page/%d/" % page
        text = self._fetch(url, "https://koreanpornmovie.com/", ua=self.DUA,
                           timeout=5, marker="thumb-block", tries=2)
        return self._parse_korean(text)
    def _korean_search(self, key):
        # tv162:站内?s=搜索实测空,绕tag slug+标题过滤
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
        for _try in range(2):  # tv162:个别直链曾断流,起播重试
            text = self._fetch(page, "https://koreanpornmovie.com/", ua=self.DUA,
                               timeout=3.5, marker="koreanporn.stream", tries=2)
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
        for block in re.split(r'<section id="[^"]*_videos?_', text)[1:] + \
                re.split(r'<section id="search_posts_', text)[1:]:
            block = block[:6000]
            m = re.search(r'href="(/videos/\d+/[^"]+\.html)"[^>]*>([^<]{3,})</a>', block) or \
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
            pic = re.sub(r"/\d+x\d+/", "/640x360/", pics[0]) if pics else ""  # tv162:640x360大图实测200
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
            url = "https://www.porndig.com/" if page <= 1 else \
                "https://www.porndig.com/page/%d" % page
        else:
            url = "https://www.porndig.com/" + path
            if page > 1:
                url += "/page/%d" % page
        text = self._fetch_race(url, "https://www.porndig.com/",
                                marker="video_item", ua=self.DUA, n=2, timeout=5)
        return self._parse_porndig(text)
    def _porndig_play(self, page, quality):
        # tv162:详情二跳player页,抽h264 srcSet真档(av1壳子兼容差避开)
        text = self._fetch_race(page, "https://www.porndig.com/",
                                marker="videos.porndig.com/player", ua=self.DUA, n=2, timeout=3.5)
        m = re.search(r'(https://videos\.porndig\.com/player/index/[^"\' ]+)', text or "")
        if not m:
            return ""
        player = m.group(1).replace("&amp;", "&")
        raw = self._fetch(player, page, ua=self.DUA, timeout=3.5, tries=1)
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

    # tv164s新站PornDoe+YouJizz:懒加载,分类/搜索/播放真抓官网,画质真档
    def _parse_porndoe(self, page_html):
        items, seen = [], set()
        for block in re.split(r'<div class="video-item"', page_html or "")[1:]:
            block = block[:4000]
            m = re.search(r'href="(/watch/[a-z0-9]+)"', block)
            if not m or m.group(1) in seen:
                continue
            seen.add(m.group(1))
            title_m = re.search(r'aria-label="([^"]+)"', block) or \
                re.search(r'class="video-item-title"[^>]*>\s*([^<]+)', block)
            title = self._clean(title_m.group(1)) if title_m else m.group(1)
            if any(w in title.lower() for w in self.BLOCK_WORDS):
                continue
            pic_m = re.search(r'data-src="(https://p\.cdnc\.porndoe\.com/[^"]+\.jpg)"', block)
            pic = pic_m.group(1) if pic_m else ""
            dur_m = re.search(r'data-duration="([\d:]+)"', block)
            items.append({"vod_id": "https://porndoe.com" + m.group(1),
                          "vod_name": title, "vod_pic": pic,
                          "vod_remarks": ("PornDoe " + (dur_m.group(1) if dur_m else "")).strip()})
            if len(items) >= 60:
                break
        return items
    def _porndoe_list(self, page, path):
        path = (path or "category/32/hd-videos").strip("/")
        url = "https://porndoe.com/" + path
        if page > 1:
            url += "?page=%d" % page
        text = self._fetch_race(url, "https://porndoe.com/", marker="video-item",
                                n=2, timeout=3.5)  # tv164s:年龄墙随机版竞速,封顶不拖
        return self._parse_porndoe(text)
    def _porndoe_search(self, key):
        # tv164s:PornDoe搜索本地实测被CF拦(chunked断/403),短超时试一次,拦了返空不拖全站搜索
        text = self._fetch("https://porndoe.com/search?keywords=" + quote(key),
                           "https://porndoe.com/", timeout=2.5, marker="video-item")
        return self._parse_porndoe(text)
    def _porndoe_play(self, page, quality):
        # tv164s8:CDN77令牌绑抽链IP(本地出口轮换裸拉403实锤),手机抽链/播放IP家族不一致也403。
        # 先探HLS清单:通了走本地代理转发清单+分片(抽链与拉流同spider同IP同Referer保令牌对版),
        # 不通回直给mp4(播放器IP家族可能正对版)。service现抽不缓存防串片,校验link对版。
        want_path = "/" + page.split("porndoe.com/", 1)[-1].strip("/") if "porndoe.com/" in page else ""
        for _try in range(2):
            raw = self._fetch("https://porndoe.com/service/index.json?device=mobile&height=844&width=390&page=channel&id=0",
                              page, timeout=3, marker="sources")
            try:
                player = (json.loads(raw).get("payload") or {}).get("player") or {}
            except Exception:
                continue
            if want_path and player.get("link") and player["link"].rstrip("/") != want_path.rstrip("/"):
                continue  # 串片防护:拿到别的视频流绝不给
            sources = player.get("sources") or {}
            cand = {}
            for kind in ("hls", "mp4"):
                cand[kind] = {}
                for src in sources.get(kind) or []:
                    if src.get("type") == "video" and src.get("link", "").startswith("http"):
                        cand[kind][str(src.get("height") or "")] = src["link"]
            def _pick(d):
                for want in self._want_order(quality):
                    if want in d:
                        return d[want]
                return d.get("720") or (list(d.values())[0] if d else "")
            hls, mp4 = _pick(cand["hls"]), _pick(cand["mp4"])
            if hls:
                _pl = self._fetch(hls, page, timeout=2.5)  # .m3u8不缓存,现探令牌在spider这条IP上通不通
                if "#EXTM3U" in (_pl or ""):
                    _proxy = self._proxy_base()
                    _sep = "&" if "?" in _proxy else "?"
                    return ("%s%surl=%s&type=pd&ref=%s" % (
                        _proxy, _sep, quote(base64.b64encode(hls.encode()).decode()),
                        quote(base64.b64encode(page.encode()).decode())),
                        "application/vnd.apple.mpegurl")
            if mp4:
                return mp4, "video/mp4"
            if hls:
                return hls, "application/vnd.apple.mpegurl"
        return "", None
    def _parse_youjizz(self, page_html):
        items, seen = [], set()
        for block in re.split(r'<div class="video-thumb"', page_html or "")[1:]:
            block = block[:5000]
            m = re.search(r'href="(/videos/[^"]+-\d+\.html)"', block)
            if not m or m.group(1) in seen:
                continue
            seen.add(m.group(1))
            title_m = re.search(r'class="video-title">\s*<a[^>]*>([^<]+)</a>', block, re.S) or \
                re.search(r'title="([^"]+)"', block)
            title = self._clean(title_m.group(1)) if title_m else m.group(1)
            if any(w in title.lower() for w in self.BLOCK_WORDS):
                continue
            pic_m = re.search(r'data-original="((?:https:)?//cdne-pics\.youjizz\.com/[^"]+\.jpg[^"]*)"', block)
            pic = pic_m.group(1) if pic_m else ""
            if pic.startswith("//"):
                pic = "https:" + pic
            dur_m = re.search(r'class="time">.*?(\d+:\d{2}(?::\d{2})?)', block, re.S)
            items.append({"vod_id": "https://www.youjizz.com" + m.group(1),
                          "vod_name": title, "vod_pic": pic,
                          "vod_remarks": ("YouJizz " + (dur_m.group(1) if dur_m else "")).strip()})
            if len(items) >= 60:
                break
        return items
    def _youjizz_list(self, page, path):
        path = (path or "most-popular").strip("/")
        if path.startswith("search/"):
            url = "https://www.youjizz.com/search/%s-%d.html" % (quote(path[7:]), page)
        elif "/" in path:
            url = "https://www.youjizz.com/%s-%d.html" % (path, page)
        else:
            url = "https://www.youjizz.com/%s/%d.html" % (path, page)
        text = self._fetch_race(url, "https://www.youjizz.com/", marker="video-thumb",
                                ua=self.DUA, n=2, timeout=3.5)
        return self._parse_youjizz(text)
    def _youjizz_play(self, page, quality):
        # tv164s:详情dataEncodings真档mp4(720/480/360,部分片1080),取所选真档直链
        text = self._fetch_race(page, "https://www.youjizz.com/", marker="dataEncodings",
                                ua=self.DUA, n=2, timeout=3)
        m = re.search(r'var dataEncodings = (\[.*?\]);', text or "", re.S)
        if not m:
            return ""
        try:
            encs = json.loads(m.group(1))
        except Exception:
            return ""
        cand = {}
        for e in encs:
            fn = (e.get("filename") or "").replace("\\/", "/")
            if ".mp4" in fn and "master.m3u8" not in fn:
                cand.setdefault(str(e.get("quality") or ""), "https:" + fn if fn.startswith("//") else fn)
        for want in self._want_order(quality):
            if want in cand:
                return cand[want]
        return cand.get("720") or (list(cand.values())[0] if cand else "")
    def _parse_pornyteen(self, page_html):
        # tv164s9:PornyTeen卡片24条/页,海报cdn thumbs整页并行预取,时长多10-39分钟正片
        items, seen = [], set()
        for block in (page_html or "").split('class="item col"')[1:]:
            block = block[:4000]
            m = re.search(r'href="(https://pornyteen\.com/video/[^"]+\.html)" title="([^"]+)"', block)
            if not m or m.group(1) in seen:
                continue
            seen.add(m.group(1))
            title = self._clean(m.group(2))
            if any(w in title.lower() for w in self.BLOCK_WORDS):
                continue
            pic_m = re.search(r'src="(https://cdn\.pornyteen\.com/media/thumbs/[^"]+\.jpg)"', block)
            dur_m = re.search(r'-duration.*?item__stat-label">([\d:]+)<', block, re.S)
            items.append({"vod_id": m.group(1), "vod_name": title,
                          "vod_pic": pic_m.group(1) if pic_m else "",
                          "vod_remarks": ("PornyTeen " + (dur_m.group(1) if dur_m else "")).strip()})
            if len(items) >= 60:
                break
        return items
    def _pornyteen_list(self, page, path):
        path = (path or "categories/teen").strip("/")
        url = "https://pornyteen.com/%s/" % path
        if page > 1:
            url += "page%d.html" % page  # tv164s9:官网翻页page2.html实测24条不重复
        # tv164s9:单路抓不竞速,连扫28分类竞速2路触发限流假空(亚洲/韩国/泰国/娇小实测);空了换session重试一次
        text = self._fetch(url, "https://pornyteen.com/", marker="item col",
                           ua=self.DUA, timeout=4, tries=2)
        items = self._parse_pornyteen(text)
        if not items:
            text = self._fetch_race(url, "https://pornyteen.com/", marker="item col",
                                    ua=self.DUA, n=2, timeout=3.5)
            items = self._parse_pornyteen(text)
        return items
    def _pornyteen_search(self, key):
        return self._pornyteen_list(1, "search/" + quote(key))
    def _pornyteen_play(self, page, quality):
        # tv164s9:详情cdn直链mp4单档,裸拉206/seek206实测,取media/videos真流不拿thumbs预览图
        text = self._fetch_race(page, "https://pornyteen.com/", marker="media/videos",
                                ua=self.DUA, n=2, timeout=3)
        files = [u for u in sorted(set(re.findall(
            r'https://cdn\.pornyteen\.com/media/videos/[^"\'<> ]+\.mp4', text or "")))
            if "/thumbs/" not in u]
        return files[0] if files else ""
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
            title_m = re.search(r'class="title">\s*<a[^>]*title="([^"]+)"', block, re.S) or \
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
        _capped = host in ("hclips.com", "upornia.com", "hdzog.com")  # tv158:三站最新池95%恰8:00封顶
        if key:
            url = ("https://%s/api/videos2.php?params=86400/str/relevance/60/search..%d.all..&s=%s"
                   % (host, page, quote(key)))
        elif asian:
            url = ("https://%s/api/json/videos2/86400/str/latest-updates/60/categories.asian.%d.all...jsond"
                   % (host, page))
        elif _capped:  # tv158:默认池换most-commented正片(实测12-44分钟)
            url = ("https://%s/api/json/videos2/86400/str/most-commented/60/..%d.all...jsond"
                   % (host, page))
        else:
            url = ("https://%s/api/json/videos2/86400/str/latest-updates/60/..%d.all...jsond"
                   % (host, page))
        raw = self._fetch_race(url, "https://%s/" % host, marker="videos", n=2, timeout=3)  # 并行竞速，串行重试最慢8秒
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
                continue  # tv163:8分钟封顶剔除只留正片(含TXXX,池子补页;默认池顺序不动)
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
