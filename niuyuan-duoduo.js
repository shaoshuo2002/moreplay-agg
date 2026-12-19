// 牛源自有模块：牛源 · 多多（自己生成，不引用他人模块链接；Cookie留空，自己填）
var WidgetMetadata = {
 "id": "niuyuan.duoduo",
 "title": "牛源 · 多多",
 "version": "1.0.0-own",
 "requiredVersion": "0.0.1",
 "description": "牛源自有多多模块：服务器站点 多多｜4K（nodejs_duoduo）真实接入（注：服务器探活偶有403，列表为空时稍后刷新），含配置中心、全局参数、站点监控、账号状态。",
 "author": "墨白",
 "iconurl": "https://catpawopen-fw-production.up.railway.app/bridge/assets/logo-rex-main.png",
 "site": "https://catpawopen-fw-production.up.railway.app/bridge/info",
 "detailCacheDuration": 300,
 "globalParams": [
  {
   "name": "tmdbEnhancement",
   "title": "TMDB 资料与海报",
   "type": "enumeration",
   "value": "off",
   "enumOptions": [
    {
     "title": "关闭",
     "value": "off"
    },
    {
     "title": "开启",
     "value": "on"
    }
   ],
   "description": "匹配成功则打开播放器内置TMDB详情，但因播放器限制无法传输原站源来源，所以聚合会使用设置的资源匹配站点。"
  },
  {
   "name": "indexTimeoutSeconds",
   "title": "最长索引时间（秒，1～60）",
   "type": "input",
   "value": "15",
   "description": "建议 8～15 秒。Rex 的索引时间最多 38 秒，较长等待可能受播放器限制。"
  },
  {
   "name": "server",
   "title": "内网 MorePlay 地址",
   "type": "input",
   "value": "https://catpawopen-fw-production.up.railway.app",
   "description": "优先尝试的地址，可填写 NAS 的局域网地址。",
   "placeholders": [
    {
     "title": "当前 Bridge",
     "value": "https://catpawopen-fw-production.up.railway.app"
    }
   ]
  },
  {
   "name": "externalServer",
   "title": "外网 MorePlay 地址",
   "type": "input",
   "value": "",
   "description": "可选。内网连不上时使用，两个地址请指向同一台 MorePlay。"
  },
  {
   "name": "searchSite",
   "title": "资源匹配站点 1（必选）",
   "type": "enumeration",
   "value": "nodejs_duoduo",
   "enumOptions": [
    {
     "title": "我的｜网盘",
     "value": "nodejs_mypan"
    },
    {
     "title": "玩偶｜4K",
     "value": "nodejs_wogg"
    },
    {
     "title": "多多｜4K",
     "value": "nodejs_duoduo"
    },
    {
     "title": "花卷｜4K",
     "value": "nodejs_huajuan"
    },
    {
     "title": "观影｜4K",
     "value": "nodejs_guanying"
    },
    {
     "title": "立播｜4K",
     "value": "nodejs_libvio"
    },
    {
     "title": "片库｜4K",
     "value": "nodejs_pianku"
    },
    {
     "title": "蜗牛｜4K",
     "value": "nodejs_woniu4k"
    },
    {
     "title": "原盘｜4K",
     "value": "nodejs_zhinan4k"
    },
    {
     "title": "剧透｜4K",
     "value": "nodejs_jutou"
    },
    {
     "title": "盘迷｜4K",
     "value": "nodejs_pan123ziyuan"
    },
    {
     "title": "移动｜4K",
     "value": "nodejs_yidong4k"
    },
    {
     "title": "瓜子｜秒播",
     "value": "nodejs_guazi"
    },
    {
     "title": "橘汁｜秒播",
     "value": "nodejs_juzhi"
    },
    {
     "title": "独播｜秒播",
     "value": "nodejs_wexDuBoKu"
    },
    {
     "title": "悦悦｜秒播",
     "value": "nodejs_wexYueYue"
    },
    {
     "title": "文采｜秒播",
     "value": "nodejs_wencai"
    },
    {
     "title": "师兄｜秒播",
     "value": "nodejs_appv7dashixiong"
    },
    {
     "title": "粉猪｜秒播",
     "value": "nodejs_appv7fenzhu"
    },
    {
     "title": "追剧｜秒播",
     "value": "nodejs_appv7zhuijudaren"
    },
    {
     "title": "柚子｜秒播",
     "value": "nodejs_appv7xiaoyouzi"
    },
    {
     "title": "太奇｜秒播",
     "value": "nodejs_appv7mengtaiqi"
    },
    {
     "title": "黄人｜秒播",
     "value": "nodejs_appv7xiaohuangren"
    },
    {
     "title": "波波｜秒播",
     "value": "nodejs_bobo"
    },
    {
     "title": "天堂｜采集",
     "value": "nodejs_wexaitiantang"
    },
    {
     "title": "下饭｜秒播",
     "value": "nodejs_juxiafan"
    },
    {
     "title": "爱看｜采集",
     "value": "nodejs_ikanbot"
    },
    {
     "title": "虎牙｜直播",
     "value": "nodejs_huya"
    },
    {
     "title": "斗鱼｜直播",
     "value": "nodejs_douyu"
    },
    {
     "title": "漫剧｜小龙",
     "value": "nodejs_manjuhuolong"
    },
    {
     "title": "漫剧｜小猫",
     "value": "nodejs_manjuqimao"
    },
    {
     "title": "漫剧｜小红",
     "value": "nodejs_manjuhongguo"
    },
    {
     "title": "漫剧｜小喜",
     "value": "nodejs_manjuxifan"
    },
    {
     "title": "短漫｜小马",
     "value": "nodejs_hema"
    },
    {
     "title": "短剧｜好看",
     "value": "nodejs_baiduduanju"
    },
    {
     "title": "短剧｜小猫",
     "value": "nodejs_duanjuqimiao"
    },
    {
     "title": "短剧｜小薇",
     "value": "nodejs_duanjuweiguan"
    },
    {
     "title": "共和｜动漫",
     "value": "nodejs_animegongheguo"
    },
    {
     "title": "花子｜动漫",
     "value": "nodejs_animehuazi"
    },
    {
     "title": "魔都｜动漫",
     "value": "nodejs_animemodu"
    },
    {
     "title": "次元｜动漫",
     "value": "nodejs_animeciyuancheng"
    },
    {
     "title": "悦听｜听书",
     "value": "nodejs_bookaiyueting"
    },
    {
     "title": "小马｜听书",
     "value": "nodejs_bookhema"
    },
    {
     "title": "小红｜听书",
     "value": "nodejs_bookhongguo"
    },
    {
     "title": "兔兔｜少儿",
     "value": "nodejs_childrenaitutu"
    },
    {
     "title": "宝宝｜少儿",
     "value": "nodejs_childrenaibaobao"
    },
    {
     "title": "贝瓦｜少儿",
     "value": "nodejs_childrenaibeiwa"
    },
    {
     "title": "梨园｜戏曲",
     "value": "nodejs_musicailiyuan"
    },
    {
     "title": "蜻蜓｜电台",
     "value": "nodejs_musicaiqingting"
    },
    {
     "title": "糖豆｜舞蹈",
     "value": "nodejs_musicaitangdou"
    },
    {
     "title": "轮回｜舞曲",
     "value": "nodejs_musicailunhui"
    },
    {
     "title": "小易｜音乐",
     "value": "nodejs_musicaiwy"
    },
    {
     "title": "小秋｜音乐",
     "value": "nodejs_musicaiqq"
    },
    {
     "title": "小狗｜音乐",
     "value": "nodejs_musicaikg"
    },
    {
     "title": "小酷｜音乐",
     "value": "nodejs_musicaikuwoa"
    },
    {
     "title": "酷听｜音乐",
     "value": "nodejs_musicaikuwo"
    },
    {
     "title": "易听｜音乐",
     "value": "nodejs_musicai163"
    },
    {
     "title": "瓜子｜体育",
     "value": "nodejs_sportaiguazi"
    },
    {
     "title": "咖啡｜体育",
     "value": "nodejs_sportaikafei"
    },
    {
     "title": "飞球｜体育",
     "value": "nodejs_sportaifeiqiu"
    },
    {
     "title": "球通｜体育",
     "value": "nodejs_sportaikanqiutong"
    },
    {
     "title": "看球｜体育",
     "value": "nodejs_sportaikanqiu"
    },
    {
     "title": "WWE｜体育",
     "value": "nodejs_sportaiwwe"
    },
    {
     "title": "115｜分享",
     "value": "nodejs_fake115share"
    },
    {
     "title": "点播｜直播",
     "value": "nodejs_livetovod"
    },
    {
     "title": "哔哩｜影视",
     "value": "nodejs_biliys"
    },
    {
     "title": "哔哩｜合集",
     "value": "nodejs_bilibili"
    },
    {
     "title": "哔哩｜歌曲",
     "value": "nodejs_biliych"
    },
    {
     "title": "少儿｜教育",
     "value": "nodejs_少儿教育"
    },
    {
     "title": "小学｜课堂",
     "value": "nodejs_小学课堂"
    },
    {
     "title": "初中｜课堂",
     "value": "nodejs_初中课堂"
    },
    {
     "title": "高中｜课堂",
     "value": "nodejs_高中教育"
    },
    {
     "title": "搜索｜百度",
     "value": "nodejs_soaiqupanshe"
    },
    {
     "title": "搜索｜盘搜",
     "value": "nodejs_soaihaiyin"
    },
    {
     "title": "搜索｜九七",
     "value": "nodejs_soaipansoo"
    },
    {
     "title": "搜索｜泽索",
     "value": "nodejs_sokaka"
    },
    {
     "title": "搜索｜全盘",
     "value": "nodejs_soaiquanpan"
    }
   ]
  },
  {
   "name": "searchSite2",
   "title": "资源匹配站点 2（可选）",
   "type": "enumeration",
   "value": "nodejs_wogg",
   "enumOptions": [
    {
     "title": "不启用",
     "value": ""
    },
    {
     "title": "我的｜网盘",
     "value": "nodejs_mypan"
    },
    {
     "title": "玩偶｜4K",
     "value": "nodejs_wogg"
    },
    {
     "title": "多多｜4K",
     "value": "nodejs_duoduo"
    },
    {
     "title": "花卷｜4K",
     "value": "nodejs_huajuan"
    },
    {
     "title": "观影｜4K",
     "value": "nodejs_guanying"
    },
    {
     "title": "立播｜4K",
     "value": "nodejs_libvio"
    },
    {
     "title": "片库｜4K",
     "value": "nodejs_pianku"
    },
    {
     "title": "蜗牛｜4K",
     "value": "nodejs_woniu4k"
    },
    {
     "title": "原盘｜4K",
     "value": "nodejs_zhinan4k"
    },
    {
     "title": "剧透｜4K",
     "value": "nodejs_jutou"
    },
    {
     "title": "盘迷｜4K",
     "value": "nodejs_pan123ziyuan"
    },
    {
     "title": "移动｜4K",
     "value": "nodejs_yidong4k"
    },
    {
     "title": "瓜子｜秒播",
     "value": "nodejs_guazi"
    },
    {
     "title": "橘汁｜秒播",
     "value": "nodejs_juzhi"
    },
    {
     "title": "独播｜秒播",
     "value": "nodejs_wexDuBoKu"
    },
    {
     "title": "悦悦｜秒播",
     "value": "nodejs_wexYueYue"
    },
    {
     "title": "文采｜秒播",
     "value": "nodejs_wencai"
    },
    {
     "title": "师兄｜秒播",
     "value": "nodejs_appv7dashixiong"
    },
    {
     "title": "粉猪｜秒播",
     "value": "nodejs_appv7fenzhu"
    },
    {
     "title": "追剧｜秒播",
     "value": "nodejs_appv7zhuijudaren"
    },
    {
     "title": "柚子｜秒播",
     "value": "nodejs_appv7xiaoyouzi"
    },
    {
     "title": "太奇｜秒播",
     "value": "nodejs_appv7mengtaiqi"
    },
    {
     "title": "黄人｜秒播",
     "value": "nodejs_appv7xiaohuangren"
    },
    {
     "title": "波波｜秒播",
     "value": "nodejs_bobo"
    },
    {
     "title": "天堂｜采集",
     "value": "nodejs_wexaitiantang"
    },
    {
     "title": "下饭｜秒播",
     "value": "nodejs_juxiafan"
    },
    {
     "title": "爱看｜采集",
     "value": "nodejs_ikanbot"
    },
    {
     "title": "虎牙｜直播",
     "value": "nodejs_huya"
    },
    {
     "title": "斗鱼｜直播",
     "value": "nodejs_douyu"
    },
    {
     "title": "漫剧｜小龙",
     "value": "nodejs_manjuhuolong"
    },
    {
     "title": "漫剧｜小猫",
     "value": "nodejs_manjuqimao"
    },
    {
     "title": "漫剧｜小红",
     "value": "nodejs_manjuhongguo"
    },
    {
     "title": "漫剧｜小喜",
     "value": "nodejs_manjuxifan"
    },
    {
     "title": "短漫｜小马",
     "value": "nodejs_hema"
    },
    {
     "title": "短剧｜好看",
     "value": "nodejs_baiduduanju"
    },
    {
     "title": "短剧｜小猫",
     "value": "nodejs_duanjuqimiao"
    },
    {
     "title": "短剧｜小薇",
     "value": "nodejs_duanjuweiguan"
    },
    {
     "title": "共和｜动漫",
     "value": "nodejs_animegongheguo"
    },
    {
     "title": "花子｜动漫",
     "value": "nodejs_animehuazi"
    },
    {
     "title": "魔都｜动漫",
     "value": "nodejs_animemodu"
    },
    {
     "title": "次元｜动漫",
     "value": "nodejs_animeciyuancheng"
    },
    {
     "title": "悦听｜听书",
     "value": "nodejs_bookaiyueting"
    },
    {
     "title": "小马｜听书",
     "value": "nodejs_bookhema"
    },
    {
     "title": "小红｜听书",
     "value": "nodejs_bookhongguo"
    },
    {
     "title": "兔兔｜少儿",
     "value": "nodejs_childrenaitutu"
    },
    {
     "title": "宝宝｜少儿",
     "value": "nodejs_childrenaibaobao"
    },
    {
     "title": "贝瓦｜少儿",
     "value": "nodejs_childrenaibeiwa"
    },
    {
     "title": "梨园｜戏曲",
     "value": "nodejs_musicailiyuan"
    },
    {
     "title": "蜻蜓｜电台",
     "value": "nodejs_musicaiqingting"
    },
    {
     "title": "糖豆｜舞蹈",
     "value": "nodejs_musicaitangdou"
    },
    {
     "title": "轮回｜舞曲",
     "value": "nodejs_musicailunhui"
    },
    {
     "title": "小易｜音乐",
     "value": "nodejs_musicaiwy"
    },
    {
     "title": "小秋｜音乐",
     "value": "nodejs_musicaiqq"
    },
    {
     "title": "小狗｜音乐",
     "value": "nodejs_musicaikg"
    },
    {
     "title": "小酷｜音乐",
     "value": "nodejs_musicaikuwoa"
    },
    {
     "title": "酷听｜音乐",
     "value": "nodejs_musicaikuwo"
    },
    {
     "title": "易听｜音乐",
     "value": "nodejs_musicai163"
    },
    {
     "title": "瓜子｜体育",
     "value": "nodejs_sportaiguazi"
    },
    {
     "title": "咖啡｜体育",
     "value": "nodejs_sportaikafei"
    },
    {
     "title": "飞球｜体育",
     "value": "nodejs_sportaifeiqiu"
    },
    {
     "title": "球通｜体育",
     "value": "nodejs_sportaikanqiutong"
    },
    {
     "title": "看球｜体育",
     "value": "nodejs_sportaikanqiu"
    },
    {
     "title": "WWE｜体育",
     "value": "nodejs_sportaiwwe"
    },
    {
     "title": "115｜分享",
     "value": "nodejs_fake115share"
    },
    {
     "title": "点播｜直播",
     "value": "nodejs_livetovod"
    },
    {
     "title": "哔哩｜影视",
     "value": "nodejs_biliys"
    },
    {
     "title": "哔哩｜合集",
     "value": "nodejs_bilibili"
    },
    {
     "title": "哔哩｜歌曲",
     "value": "nodejs_biliych"
    },
    {
     "title": "少儿｜教育",
     "value": "nodejs_少儿教育"
    },
    {
     "title": "小学｜课堂",
     "value": "nodejs_小学课堂"
    },
    {
     "title": "初中｜课堂",
     "value": "nodejs_初中课堂"
    },
    {
     "title": "高中｜课堂",
     "value": "nodejs_高中教育"
    },
    {
     "title": "搜索｜百度",
     "value": "nodejs_soaiqupanshe"
    },
    {
     "title": "搜索｜盘搜",
     "value": "nodejs_soaihaiyin"
    },
    {
     "title": "搜索｜九七",
     "value": "nodejs_soaipansoo"
    },
    {
     "title": "搜索｜泽索",
     "value": "nodejs_sokaka"
    },
    {
     "title": "搜索｜全盘",
     "value": "nodejs_soaiquanpan"
    }
   ]
  },
  {
   "name": "searchSite3",
   "title": "资源匹配站点 3（可选）",
   "type": "enumeration",
   "value": "nodejs_huajuan",
   "enumOptions": [
    {
     "title": "不启用",
     "value": ""
    },
    {
     "title": "我的｜网盘",
     "value": "nodejs_mypan"
    },
    {
     "title": "玩偶｜4K",
     "value": "nodejs_wogg"
    },
    {
     "title": "多多｜4K",
     "value": "nodejs_duoduo"
    },
    {
     "title": "花卷｜4K",
     "value": "nodejs_huajuan"
    },
    {
     "title": "观影｜4K",
     "value": "nodejs_guanying"
    },
    {
     "title": "立播｜4K",
     "value": "nodejs_libvio"
    },
    {
     "title": "片库｜4K",
     "value": "nodejs_pianku"
    },
    {
     "title": "蜗牛｜4K",
     "value": "nodejs_woniu4k"
    },
    {
     "title": "原盘｜4K",
     "value": "nodejs_zhinan4k"
    },
    {
     "title": "剧透｜4K",
     "value": "nodejs_jutou"
    },
    {
     "title": "盘迷｜4K",
     "value": "nodejs_pan123ziyuan"
    },
    {
     "title": "移动｜4K",
     "value": "nodejs_yidong4k"
    },
    {
     "title": "瓜子｜秒播",
     "value": "nodejs_guazi"
    },
    {
     "title": "橘汁｜秒播",
     "value": "nodejs_juzhi"
    },
    {
     "title": "独播｜秒播",
     "value": "nodejs_wexDuBoKu"
    },
    {
     "title": "悦悦｜秒播",
     "value": "nodejs_wexYueYue"
    },
    {
     "title": "文采｜秒播",
     "value": "nodejs_wencai"
    },
    {
     "title": "师兄｜秒播",
     "value": "nodejs_appv7dashixiong"
    },
    {
     "title": "粉猪｜秒播",
     "value": "nodejs_appv7fenzhu"
    },
    {
     "title": "追剧｜秒播",
     "value": "nodejs_appv7zhuijudaren"
    },
    {
     "title": "柚子｜秒播",
     "value": "nodejs_appv7xiaoyouzi"
    },
    {
     "title": "太奇｜秒播",
     "value": "nodejs_appv7mengtaiqi"
    },
    {
     "title": "黄人｜秒播",
     "value": "nodejs_appv7xiaohuangren"
    },
    {
     "title": "波波｜秒播",
     "value": "nodejs_bobo"
    },
    {
     "title": "天堂｜采集",
     "value": "nodejs_wexaitiantang"
    },
    {
     "title": "下饭｜秒播",
     "value": "nodejs_juxiafan"
    },
    {
     "title": "爱看｜采集",
     "value": "nodejs_ikanbot"
    },
    {
     "title": "虎牙｜直播",
     "value": "nodejs_huya"
    },
    {
     "title": "斗鱼｜直播",
     "value": "nodejs_douyu"
    },
    {
     "title": "漫剧｜小龙",
     "value": "nodejs_manjuhuolong"
    },
    {
     "title": "漫剧｜小猫",
     "value": "nodejs_manjuqimao"
    },
    {
     "title": "漫剧｜小红",
     "value": "nodejs_manjuhongguo"
    },
    {
     "title": "漫剧｜小喜",
     "value": "nodejs_manjuxifan"
    },
    {
     "title": "短漫｜小马",
     "value": "nodejs_hema"
    },
    {
     "title": "短剧｜好看",
     "value": "nodejs_baiduduanju"
    },
    {
     "title": "短剧｜小猫",
     "value": "nodejs_duanjuqimiao"
    },
    {
     "title": "短剧｜小薇",
     "value": "nodejs_duanjuweiguan"
    },
    {
     "title": "共和｜动漫",
     "value": "nodejs_animegongheguo"
    },
    {
     "title": "花子｜动漫",
     "value": "nodejs_animehuazi"
    },
    {
     "title": "魔都｜动漫",
     "value": "nodejs_animemodu"
    },
    {
     "title": "次元｜动漫",
     "value": "nodejs_animeciyuancheng"
    },
    {
     "title": "悦听｜听书",
     "value": "nodejs_bookaiyueting"
    },
    {
     "title": "小马｜听书",
     "value": "nodejs_bookhema"
    },
    {
     "title": "小红｜听书",
     "value": "nodejs_bookhongguo"
    },
    {
     "title": "兔兔｜少儿",
     "value": "nodejs_childrenaitutu"
    },
    {
     "title": "宝宝｜少儿",
     "value": "nodejs_childrenaibaobao"
    },
    {
     "title": "贝瓦｜少儿",
     "value": "nodejs_childrenaibeiwa"
    },
    {
     "title": "梨园｜戏曲",
     "value": "nodejs_musicailiyuan"
    },
    {
     "title": "蜻蜓｜电台",
     "value": "nodejs_musicaiqingting"
    },
    {
     "title": "糖豆｜舞蹈",
     "value": "nodejs_musicaitangdou"
    },
    {
     "title": "轮回｜舞曲",
     "value": "nodejs_musicailunhui"
    },
    {
     "title": "小易｜音乐",
     "value": "nodejs_musicaiwy"
    },
    {
     "title": "小秋｜音乐",
     "value": "nodejs_musicaiqq"
    },
    {
     "title": "小狗｜音乐",
     "value": "nodejs_musicaikg"
    },
    {
     "title": "小酷｜音乐",
     "value": "nodejs_musicaikuwoa"
    },
    {
     "title": "酷听｜音乐",
     "value": "nodejs_musicaikuwo"
    },
    {
     "title": "易听｜音乐",
     "value": "nodejs_musicai163"
    },
    {
     "title": "瓜子｜体育",
     "value": "nodejs_sportaiguazi"
    },
    {
     "title": "咖啡｜体育",
     "value": "nodejs_sportaikafei"
    },
    {
     "title": "飞球｜体育",
     "value": "nodejs_sportaifeiqiu"
    },
    {
     "title": "球通｜体育",
     "value": "nodejs_sportaikanqiutong"
    },
    {
     "title": "看球｜体育",
     "value": "nodejs_sportaikanqiu"
    },
    {
     "title": "WWE｜体育",
     "value": "nodejs_sportaiwwe"
    },
    {
     "title": "115｜分享",
     "value": "nodejs_fake115share"
    },
    {
     "title": "点播｜直播",
     "value": "nodejs_livetovod"
    },
    {
     "title": "哔哩｜影视",
     "value": "nodejs_biliys"
    },
    {
     "title": "哔哩｜合集",
     "value": "nodejs_bilibili"
    },
    {
     "title": "哔哩｜歌曲",
     "value": "nodejs_biliych"
    },
    {
     "title": "少儿｜教育",
     "value": "nodejs_少儿教育"
    },
    {
     "title": "小学｜课堂",
     "value": "nodejs_小学课堂"
    },
    {
     "title": "初中｜课堂",
     "value": "nodejs_初中课堂"
    },
    {
     "title": "高中｜课堂",
     "value": "nodejs_高中教育"
    },
    {
     "title": "搜索｜百度",
     "value": "nodejs_soaiqupanshe"
    },
    {
     "title": "搜索｜盘搜",
     "value": "nodejs_soaihaiyin"
    },
    {
     "title": "搜索｜九七",
     "value": "nodejs_soaipansoo"
    },
    {
     "title": "搜索｜泽索",
     "value": "nodejs_sokaka"
    },
    {
     "title": "搜索｜全盘",
     "value": "nodejs_soaiquanpan"
    }
   ]
  },
  {
   "name": "searchSite4",
   "title": "资源匹配站点 4（可选）",
   "type": "enumeration",
   "value": "nodejs_guanying",
   "enumOptions": [
    {
     "title": "不启用",
     "value": ""
    },
    {
     "title": "我的｜网盘",
     "value": "nodejs_mypan"
    },
    {
     "title": "玩偶｜4K",
     "value": "nodejs_wogg"
    },
    {
     "title": "多多｜4K",
     "value": "nodejs_duoduo"
    },
    {
     "title": "花卷｜4K",
     "value": "nodejs_huajuan"
    },
    {
     "title": "观影｜4K",
     "value": "nodejs_guanying"
    },
    {
     "title": "立播｜4K",
     "value": "nodejs_libvio"
    },
    {
     "title": "片库｜4K",
     "value": "nodejs_pianku"
    },
    {
     "title": "蜗牛｜4K",
     "value": "nodejs_woniu4k"
    },
    {
     "title": "原盘｜4K",
     "value": "nodejs_zhinan4k"
    },
    {
     "title": "剧透｜4K",
     "value": "nodejs_jutou"
    },
    {
     "title": "盘迷｜4K",
     "value": "nodejs_pan123ziyuan"
    },
    {
     "title": "移动｜4K",
     "value": "nodejs_yidong4k"
    },
    {
     "title": "瓜子｜秒播",
     "value": "nodejs_guazi"
    },
    {
     "title": "橘汁｜秒播",
     "value": "nodejs_juzhi"
    },
    {
     "title": "独播｜秒播",
     "value": "nodejs_wexDuBoKu"
    },
    {
     "title": "悦悦｜秒播",
     "value": "nodejs_wexYueYue"
    },
    {
     "title": "文采｜秒播",
     "value": "nodejs_wencai"
    },
    {
     "title": "师兄｜秒播",
     "value": "nodejs_appv7dashixiong"
    },
    {
     "title": "粉猪｜秒播",
     "value": "nodejs_appv7fenzhu"
    },
    {
     "title": "追剧｜秒播",
     "value": "nodejs_appv7zhuijudaren"
    },
    {
     "title": "柚子｜秒播",
     "value": "nodejs_appv7xiaoyouzi"
    },
    {
     "title": "太奇｜秒播",
     "value": "nodejs_appv7mengtaiqi"
    },
    {
     "title": "黄人｜秒播",
     "value": "nodejs_appv7xiaohuangren"
    },
    {
     "title": "波波｜秒播",
     "value": "nodejs_bobo"
    },
    {
     "title": "天堂｜采集",
     "value": "nodejs_wexaitiantang"
    },
    {
     "title": "下饭｜秒播",
     "value": "nodejs_juxiafan"
    },
    {
     "title": "爱看｜采集",
     "value": "nodejs_ikanbot"
    },
    {
     "title": "虎牙｜直播",
     "value": "nodejs_huya"
    },
    {
     "title": "斗鱼｜直播",
     "value": "nodejs_douyu"
    },
    {
     "title": "漫剧｜小龙",
     "value": "nodejs_manjuhuolong"
    },
    {
     "title": "漫剧｜小猫",
     "value": "nodejs_manjuqimao"
    },
    {
     "title": "漫剧｜小红",
     "value": "nodejs_manjuhongguo"
    },
    {
     "title": "漫剧｜小喜",
     "value": "nodejs_manjuxifan"
    },
    {
     "title": "短漫｜小马",
     "value": "nodejs_hema"
    },
    {
     "title": "短剧｜好看",
     "value": "nodejs_baiduduanju"
    },
    {
     "title": "短剧｜小猫",
     "value": "nodejs_duanjuqimiao"
    },
    {
     "title": "短剧｜小薇",
     "value": "nodejs_duanjuweiguan"
    },
    {
     "title": "共和｜动漫",
     "value": "nodejs_animegongheguo"
    },
    {
     "title": "花子｜动漫",
     "value": "nodejs_animehuazi"
    },
    {
     "title": "魔都｜动漫",
     "value": "nodejs_animemodu"
    },
    {
     "title": "次元｜动漫",
     "value": "nodejs_animeciyuancheng"
    },
    {
     "title": "悦听｜听书",
     "value": "nodejs_bookaiyueting"
    },
    {
     "title": "小马｜听书",
     "value": "nodejs_bookhema"
    },
    {
     "title": "小红｜听书",
     "value": "nodejs_bookhongguo"
    },
    {
     "title": "兔兔｜少儿",
     "value": "nodejs_childrenaitutu"
    },
    {
     "title": "宝宝｜少儿",
     "value": "nodejs_childrenaibaobao"
    },
    {
     "title": "贝瓦｜少儿",
     "value": "nodejs_childrenaibeiwa"
    },
    {
     "title": "梨园｜戏曲",
     "value": "nodejs_musicailiyuan"
    },
    {
     "title": "蜻蜓｜电台",
     "value": "nodejs_musicaiqingting"
    },
    {
     "title": "糖豆｜舞蹈",
     "value": "nodejs_musicaitangdou"
    },
    {
     "title": "轮回｜舞曲",
     "value": "nodejs_musicailunhui"
    },
    {
     "title": "小易｜音乐",
     "value": "nodejs_musicaiwy"
    },
    {
     "title": "小秋｜音乐",
     "value": "nodejs_musicaiqq"
    },
    {
     "title": "小狗｜音乐",
     "value": "nodejs_musicaikg"
    },
    {
     "title": "小酷｜音乐",
     "value": "nodejs_musicaikuwoa"
    },
    {
     "title": "酷听｜音乐",
     "value": "nodejs_musicaikuwo"
    },
    {
     "title": "易听｜音乐",
     "value": "nodejs_musicai163"
    },
    {
     "title": "瓜子｜体育",
     "value": "nodejs_sportaiguazi"
    },
    {
     "title": "咖啡｜体育",
     "value": "nodejs_sportaikafei"
    },
    {
     "title": "飞球｜体育",
     "value": "nodejs_sportaifeiqiu"
    },
    {
     "title": "球通｜体育",
     "value": "nodejs_sportaikanqiutong"
    },
    {
     "title": "看球｜体育",
     "value": "nodejs_sportaikanqiu"
    },
    {
     "title": "WWE｜体育",
     "value": "nodejs_sportaiwwe"
    },
    {
     "title": "115｜分享",
     "value": "nodejs_fake115share"
    },
    {
     "title": "点播｜直播",
     "value": "nodejs_livetovod"
    },
    {
     "title": "哔哩｜影视",
     "value": "nodejs_biliys"
    },
    {
     "title": "哔哩｜合集",
     "value": "nodejs_bilibili"
    },
    {
     "title": "哔哩｜歌曲",
     "value": "nodejs_biliych"
    },
    {
     "title": "少儿｜教育",
     "value": "nodejs_少儿教育"
    },
    {
     "title": "小学｜课堂",
     "value": "nodejs_小学课堂"
    },
    {
     "title": "初中｜课堂",
     "value": "nodejs_初中课堂"
    },
    {
     "title": "高中｜课堂",
     "value": "nodejs_高中教育"
    },
    {
     "title": "搜索｜百度",
     "value": "nodejs_soaiqupanshe"
    },
    {
     "title": "搜索｜盘搜",
     "value": "nodejs_soaihaiyin"
    },
    {
     "title": "搜索｜九七",
     "value": "nodejs_soaipansoo"
    },
    {
     "title": "搜索｜泽索",
     "value": "nodejs_sokaka"
    },
    {
     "title": "搜索｜全盘",
     "value": "nodejs_soaiquanpan"
    }
   ]
  },
  {
   "name": "searchSite5",
   "title": "资源匹配站点 5（可选）",
   "type": "enumeration",
   "value": "nodejs_libvio",
   "enumOptions": [
    {
     "title": "不启用",
     "value": ""
    },
    {
     "title": "我的｜网盘",
     "value": "nodejs_mypan"
    },
    {
     "title": "玩偶｜4K",
     "value": "nodejs_wogg"
    },
    {
     "title": "多多｜4K",
     "value": "nodejs_duoduo"
    },
    {
     "title": "花卷｜4K",
     "value": "nodejs_huajuan"
    },
    {
     "title": "观影｜4K",
     "value": "nodejs_guanying"
    },
    {
     "title": "立播｜4K",
     "value": "nodejs_libvio"
    },
    {
     "title": "片库｜4K",
     "value": "nodejs_pianku"
    },
    {
     "title": "蜗牛｜4K",
     "value": "nodejs_woniu4k"
    },
    {
     "title": "原盘｜4K",
     "value": "nodejs_zhinan4k"
    },
    {
     "title": "剧透｜4K",
     "value": "nodejs_jutou"
    },
    {
     "title": "盘迷｜4K",
     "value": "nodejs_pan123ziyuan"
    },
    {
     "title": "移动｜4K",
     "value": "nodejs_yidong4k"
    },
    {
     "title": "瓜子｜秒播",
     "value": "nodejs_guazi"
    },
    {
     "title": "橘汁｜秒播",
     "value": "nodejs_juzhi"
    },
    {
     "title": "独播｜秒播",
     "value": "nodejs_wexDuBoKu"
    },
    {
     "title": "悦悦｜秒播",
     "value": "nodejs_wexYueYue"
    },
    {
     "title": "文采｜秒播",
     "value": "nodejs_wencai"
    },
    {
     "title": "师兄｜秒播",
     "value": "nodejs_appv7dashixiong"
    },
    {
     "title": "粉猪｜秒播",
     "value": "nodejs_appv7fenzhu"
    },
    {
     "title": "追剧｜秒播",
     "value": "nodejs_appv7zhuijudaren"
    },
    {
     "title": "柚子｜秒播",
     "value": "nodejs_appv7xiaoyouzi"
    },
    {
     "title": "太奇｜秒播",
     "value": "nodejs_appv7mengtaiqi"
    },
    {
     "title": "黄人｜秒播",
     "value": "nodejs_appv7xiaohuangren"
    },
    {
     "title": "波波｜秒播",
     "value": "nodejs_bobo"
    },
    {
     "title": "天堂｜采集",
     "value": "nodejs_wexaitiantang"
    },
    {
     "title": "下饭｜秒播",
     "value": "nodejs_juxiafan"
    },
    {
     "title": "爱看｜采集",
     "value": "nodejs_ikanbot"
    },
    {
     "title": "虎牙｜直播",
     "value": "nodejs_huya"
    },
    {
     "title": "斗鱼｜直播",
     "value": "nodejs_douyu"
    },
    {
     "title": "漫剧｜小龙",
     "value": "nodejs_manjuhuolong"
    },
    {
     "title": "漫剧｜小猫",
     "value": "nodejs_manjuqimao"
    },
    {
     "title": "漫剧｜小红",
     "value": "nodejs_manjuhongguo"
    },
    {
     "title": "漫剧｜小喜",
     "value": "nodejs_manjuxifan"
    },
    {
     "title": "短漫｜小马",
     "value": "nodejs_hema"
    },
    {
     "title": "短剧｜好看",
     "value": "nodejs_baiduduanju"
    },
    {
     "title": "短剧｜小猫",
     "value": "nodejs_duanjuqimiao"
    },
    {
     "title": "短剧｜小薇",
     "value": "nodejs_duanjuweiguan"
    },
    {
     "title": "共和｜动漫",
     "value": "nodejs_animegongheguo"
    },
    {
     "title": "花子｜动漫",
     "value": "nodejs_animehuazi"
    },
    {
     "title": "魔都｜动漫",
     "value": "nodejs_animemodu"
    },
    {
     "title": "次元｜动漫",
     "value": "nodejs_animeciyuancheng"
    },
    {
     "title": "悦听｜听书",
     "value": "nodejs_bookaiyueting"
    },
    {
     "title": "小马｜听书",
     "value": "nodejs_bookhema"
    },
    {
     "title": "小红｜听书",
     "value": "nodejs_bookhongguo"
    },
    {
     "title": "兔兔｜少儿",
     "value": "nodejs_childrenaitutu"
    },
    {
     "title": "宝宝｜少儿",
     "value": "nodejs_childrenaibaobao"
    },
    {
     "title": "贝瓦｜少儿",
     "value": "nodejs_childrenaibeiwa"
    },
    {
     "title": "梨园｜戏曲",
     "value": "nodejs_musicailiyuan"
    },
    {
     "title": "蜻蜓｜电台",
     "value": "nodejs_musicaiqingting"
    },
    {
     "title": "糖豆｜舞蹈",
     "value": "nodejs_musicaitangdou"
    },
    {
     "title": "轮回｜舞曲",
     "value": "nodejs_musicailunhui"
    },
    {
     "title": "小易｜音乐",
     "value": "nodejs_musicaiwy"
    },
    {
     "title": "小秋｜音乐",
     "value": "nodejs_musicaiqq"
    },
    {
     "title": "小狗｜音乐",
     "value": "nodejs_musicaikg"
    },
    {
     "title": "小酷｜音乐",
     "value": "nodejs_musicaikuwoa"
    },
    {
     "title": "酷听｜音乐",
     "value": "nodejs_musicaikuwo"
    },
    {
     "title": "易听｜音乐",
     "value": "nodejs_musicai163"
    },
    {
     "title": "瓜子｜体育",
     "value": "nodejs_sportaiguazi"
    },
    {
     "title": "咖啡｜体育",
     "value": "nodejs_sportaikafei"
    },
    {
     "title": "飞球｜体育",
     "value": "nodejs_sportaifeiqiu"
    },
    {
     "title": "球通｜体育",
     "value": "nodejs_sportaikanqiutong"
    },
    {
     "title": "看球｜体育",
     "value": "nodejs_sportaikanqiu"
    },
    {
     "title": "WWE｜体育",
     "value": "nodejs_sportaiwwe"
    },
    {
     "title": "115｜分享",
     "value": "nodejs_fake115share"
    },
    {
     "title": "点播｜直播",
     "value": "nodejs_livetovod"
    },
    {
     "title": "哔哩｜影视",
     "value": "nodejs_biliys"
    },
    {
     "title": "哔哩｜合集",
     "value": "nodejs_bilibili"
    },
    {
     "title": "哔哩｜歌曲",
     "value": "nodejs_biliych"
    },
    {
     "title": "少儿｜教育",
     "value": "nodejs_少儿教育"
    },
    {
     "title": "小学｜课堂",
     "value": "nodejs_小学课堂"
    },
    {
     "title": "初中｜课堂",
     "value": "nodejs_初中课堂"
    },
    {
     "title": "高中｜课堂",
     "value": "nodejs_高中教育"
    },
    {
     "title": "搜索｜百度",
     "value": "nodejs_soaiqupanshe"
    },
    {
     "title": "搜索｜盘搜",
     "value": "nodejs_soaihaiyin"
    },
    {
     "title": "搜索｜九七",
     "value": "nodejs_soaipansoo"
    },
    {
     "title": "搜索｜泽索",
     "value": "nodejs_sokaka"
    },
    {
     "title": "搜索｜全盘",
     "value": "nodejs_soaiquanpan"
    }
   ]
  },
  {
   "name": "catSourceInterface",
   "title": "🐂 牛源接口（已内置到服务器）",
   "type": "input",
   "value": "https://9280.kstore.vip/cat/index.js.md5",
   "description": "这是猫源接口，Rex不能直接跑，已由MorePlay服务器加载桥接；改这里不会换源，换源要在服务器配置中心改。源内有多多｜4K，无虎斑（只有虎牙｜直播）。"
  },
  {
   "name": "configCenterHome",
   "title": "⚙️ 配置中心（网盘登录/站源/综合/备份）",
   "type": "input",
   "value": "https://catpawopen-fw-production.up.railway.app/bridge/cat-source-settings/primary/website",
   "description": "复制到浏览器打开：网盘登录、站源设置、综合设置、备份数据都在里面。截图里的127.0.0.1:9988是本机地址，手机上打不开服务器，用这个网址。Cookie只自己填，不要外发。"
  },
  {
   "name": "cookieConfigUrl",
   "title": "🍪 Cookie配置中心（复制到浏览器打开）",
   "type": "input",
   "value": "https://catpawopen-fw-production.up.railway.app/bridge/cat-source-settings/primary/website",
   "description": "点不开就复制这串网址到浏览器打开，登录后在「网盘登录」里粘贴夸克/百度/UC Cookie保存。下方输入框填的Cookie会随请求发到你的MorePlay服务器；服务端保存以配置中心为准。",
   "placeholders": [
    {
     "title": "配置中心",
     "value": "https://catpawopen-fw-production.up.railway.app/bridge/cat-source-settings/primary/website"
    }
   ]
  },
  {
   "name": "quarkEnable",
   "title": "夸克网盘",
   "type": "enumeration",
   "value": "on",
   "enumOptions": [
    {
     "title": "启用",
     "value": "on"
    },
    {
     "title": "禁用",
     "value": "off"
    }
   ],
   "description": "已接入，可在下方填Cookie或到配置中心保存。"
  },
  {
   "name": "quarkCookie",
   "title": "夸克 Cookie",
   "type": "input",
   "value": "",
   "description": "粘贴夸克 Cookie（留空则用配置中心已保存的）。不要把Cookie发给任何人。",
   "belongTo": {
    "paramName": "quarkEnable",
    "value": [
     "on"
    ]
   }
  },
  {
   "name": "quarkQuality",
   "title": "夸克画质",
   "type": "enumeration",
   "value": "transcode",
   "description": "原画播放客户端不支持多线程速度约100KB/s；转码更流畅。随聚合请求透传到自有服务器，实际以配置中心/服务端为准。",
   "enumOptions": [
    {
     "title": "转码",
     "value": "transcode"
    },
    {
     "title": "原画",
     "value": "original"
    }
   ]
  },
  {
   "name": "baiduEnable",
   "title": "百度网盘",
   "type": "enumeration",
   "value": "on",
   "enumOptions": [
    {
     "title": "启用",
     "value": "on"
    },
    {
     "title": "禁用",
     "value": "off"
    }
   ],
   "description": "已接入，可在下方填Cookie或到配置中心保存。"
  },
  {
   "name": "baiduCookie",
   "title": "百度 Cookie",
   "type": "input",
   "value": "",
   "description": "粘贴百度 Cookie（留空则用配置中心已保存的）。不要把Cookie发给任何人。",
   "belongTo": {
    "paramName": "baiduEnable",
    "value": [
     "on"
    ]
   }
  },
  {
   "name": "pan115Enable",
   "title": "115网盘",
   "type": "enumeration",
   "value": "off",
   "enumOptions": [
    {
     "title": "启用",
     "value": "on"
    },
    {
     "title": "禁用",
     "value": "off"
    }
   ],
   "description": "占位预留，服务端暂未接入，先禁用。"
  },
  {
   "name": "pan115Cookie",
   "title": "115 Cookie",
   "type": "input",
   "value": "",
   "description": "粘贴115 Cookie（留空则用配置中心已保存的）。不要把Cookie发给任何人。",
   "belongTo": {
    "paramName": "pan115Enable",
    "value": [
     "on"
    ]
   }
  },
  {
   "name": "ucEnable",
   "title": "UC网盘",
   "type": "enumeration",
   "value": "on",
   "enumOptions": [
    {
     "title": "启用",
     "value": "on"
    },
    {
     "title": "禁用",
     "value": "off"
    }
   ],
   "description": "已接入，可在下方填Cookie或到配置中心保存。"
  },
  {
   "name": "ucCookie",
   "title": "UC Cookie",
   "type": "input",
   "value": "",
   "description": "粘贴UC Cookie（留空则用配置中心已保存的）。不要把Cookie发给任何人。",
   "belongTo": {
    "paramName": "ucEnable",
    "value": [
     "on"
    ]
   }
  },
  {
   "name": "mobileEnable",
   "title": "移动网盘",
   "type": "enumeration",
   "value": "off",
   "enumOptions": [
    {
     "title": "启用",
     "value": "on"
    },
    {
     "title": "禁用",
     "value": "off"
    }
   ],
   "description": "占位预留，服务端暂未接入，先禁用。"
  },
  {
   "name": "mobileCookie",
   "title": "移动 Cookie",
   "type": "input",
   "value": "",
   "description": "粘贴移动 Cookie（留空则用配置中心已保存的）。不要把Cookie发给任何人。",
   "belongTo": {
    "paramName": "mobileEnable",
    "value": [
     "on"
    ]
   }
  },
  {
   "name": "pan123Enable",
   "title": "123网盘",
   "type": "enumeration",
   "value": "off",
   "enumOptions": [
    {
     "title": "启用",
     "value": "on"
    },
    {
     "title": "禁用",
     "value": "off"
    }
   ],
   "description": "占位预留，服务端暂未接入，先禁用。"
  },
  {
   "name": "pan123Cookie",
   "title": "123 Cookie",
   "type": "input",
   "value": "",
   "description": "粘贴123 Cookie（留空则用配置中心已保存的）。不要把Cookie发给任何人。",
   "belongTo": {
    "paramName": "pan123Enable",
    "value": [
     "on"
    ]
   }
  },
  {
   "name": "guangyaEnable",
   "title": "光鸭网盘",
   "type": "enumeration",
   "value": "off",
   "enumOptions": [
    {
     "title": "启用",
     "value": "on"
    },
    {
     "title": "禁用",
     "value": "off"
    }
   ],
   "description": "占位预留，服务端暂未接入，先禁用。"
  },
  {
   "name": "guangyaCookie",
   "title": "光鸭 Cookie",
   "type": "input",
   "value": "",
   "description": "粘贴光鸭 Cookie（留空则用配置中心已保存的）。不要把Cookie发给任何人。",
   "belongTo": {
    "paramName": "guangyaEnable",
    "value": [
     "on"
    ]
   }
  },
  {
   "name": "thunderEnable",
   "title": "迅雷网盘",
   "type": "enumeration",
   "value": "off",
   "description": "截图里迅雷已失效；占位预留，服务端暂未接入，先禁用。到配置中心重新登录后再启用。",
   "enumOptions": [
    {
     "title": "启用",
     "value": "on"
    },
    {
     "title": "禁用",
     "value": "off"
    }
   ]
  },
  {
   "name": "thunderCookie",
   "title": "迅雷 Cookie",
   "type": "input",
   "value": "",
   "description": "粘贴迅雷 Cookie（留空则用配置中心已保存的）。不要把Cookie发给任何人。",
   "belongTo": {
    "paramName": "thunderEnable",
    "value": [
     "on"
    ]
   }
  },
  {
   "name": "monitorUrl",
   "title": "📡 站点监控（复制到浏览器打开）",
   "type": "input",
   "value": "https://pan-site-monitor.douer.me",
   "description": "监控玩偶/木偶/蜡笔/闪电/多多/欧哥/花卷/虎斑/小斑在线状态；模板「站点监控」入口实时读取其 /api/data。"
  },
  {
   "name": "extraSites",
   "title": "🐅 扩展匹配位：木偶/虎斑/小斑（待服务器刷出）",
   "type": "input",
   "value": "",
   "description": "监控显示木偶/虎斑/小斑在线，但木偶/虎斑服务器探活未就绪、小斑候选暂无，不要乱填。探活通过/刷出后把站点标识填这里（多个用逗号分隔），聚合自动带上；留空不参与。"
  }
 ],
 "modules": [
  {
   "id": "catpawSite_31ebf58b4c8c",
   "title": "多多｜4K",
   "functionName": "loadList",
   "cacheDuration": 86400,
   "params": [
    {
     "name": "siteId",
     "title": "站点标识",
     "type": "constant",
     "value": "nodejs_duoduo"
    },
    {
     "name": "categoryId",
     "title": "分类",
     "type": "enumeration",
     "value": "1",
     "enumOptions": [
      {
       "title": "多多电影",
       "value": "1"
      },
      {
       "title": "多多剧集",
       "value": "2"
      },
      {
       "title": "动漫",
       "value": "4"
      },
      {
       "title": "短剧",
       "value": "5"
      },
      {
       "title": "综艺",
       "value": "3"
      },
      {
       "title": "纪录",
       "value": "20"
      }
     ]
    },
    {
     "name": "sourceFilter_06df3d859fe9",
     "title": "全部剧情",
     "type": "enumeration",
     "value": "__moreplay_all__",
     "enumOptions": [
      {
       "title": "全部",
       "value": "__moreplay_all__"
      },
      {
       "title": "喜剧",
       "value": "/class/%E5%96%9C%E5%89%A7"
      },
      {
       "title": "爱情",
       "value": "/class/%E7%88%B1%E6%83%85"
      },
      {
       "title": "恐怖",
       "value": "/class/%E6%81%90%E6%80%96"
      },
      {
       "title": "动作",
       "value": "/class/%E5%8A%A8%E4%BD%9C"
      },
      {
       "title": "科幻",
       "value": "/class/%E7%A7%91%E5%B9%BB"
      },
      {
       "title": "剧情",
       "value": "/class/%E5%89%A7%E6%83%85"
      },
      {
       "title": "战争",
       "value": "/class/%E6%88%98%E4%BA%89"
      },
      {
       "title": "警匪",
       "value": "/class/%E8%AD%A6%E5%8C%AA"
      },
      {
       "title": "犯罪",
       "value": "/class/%E7%8A%AF%E7%BD%AA"
      },
      {
       "title": "动画",
       "value": "/class/%E5%8A%A8%E7%94%BB"
      },
      {
       "title": "奇幻",
       "value": "/class/%E5%A5%87%E5%B9%BB"
      },
      {
       "title": "武侠",
       "value": "/class/%E6%AD%A6%E4%BE%A0"
      },
      {
       "title": "冒险",
       "value": "/class/%E5%86%92%E9%99%A9"
      },
      {
       "title": "枪战",
       "value": "/class/%E6%9E%AA%E6%88%98"
      },
      {
       "title": "悬疑",
       "value": "/class/%E6%82%AC%E7%96%91"
      },
      {
       "title": "惊悚",
       "value": "/class/%E6%83%8A%E6%82%9A"
      },
      {
       "title": "经典",
       "value": "/class/%E7%BB%8F%E5%85%B8"
      },
      {
       "title": "青春",
       "value": "/class/%E9%9D%92%E6%98%A5"
      },
      {
       "title": "文艺",
       "value": "/class/%E6%96%87%E8%89%BA"
      },
      {
       "title": "微电影",
       "value": "/class/%E5%BE%AE%E7%94%B5%E5%BD%B1"
      },
      {
       "title": "古装",
       "value": "/class/%E5%8F%A4%E8%A3%85"
      },
      {
       "title": "历史",
       "value": "/class/%E5%8E%86%E5%8F%B2"
      },
      {
       "title": "运动",
       "value": "/class/%E8%BF%90%E5%8A%A8"
      },
      {
       "title": "农村",
       "value": "/class/%E5%86%9C%E6%9D%91"
      },
      {
       "title": "儿童",
       "value": "/class/%E5%84%BF%E7%AB%A5"
      },
      {
       "title": "网络电影",
       "value": "/class/%E7%BD%91%E7%BB%9C%E7%94%B5%E5%BD%B1"
      }
     ],
     "belongTo": {
      "paramName": "categoryId",
      "value": [
       "1"
      ]
     }
    },
    {
     "name": "sourceFilter_604bda719eec",
     "title": "全部地区",
     "type": "enumeration",
     "value": "__moreplay_all__",
     "enumOptions": [
      {
       "title": "全部",
       "value": "__moreplay_all__"
      },
      {
       "title": "大陆",
       "value": "/area/%E5%A4%A7%E9%99%86"
      },
      {
       "title": "香港",
       "value": "/area/%E9%A6%99%E6%B8%AF"
      },
      {
       "title": "台湾",
       "value": "/area/%E5%8F%B0%E6%B9%BE"
      },
      {
       "title": "美国",
       "value": "/area/%E7%BE%8E%E5%9B%BD"
      },
      {
       "title": "法国",
       "value": "/area/%E6%B3%95%E5%9B%BD"
      },
      {
       "title": "英国",
       "value": "/area/%E8%8B%B1%E5%9B%BD"
      },
      {
       "title": "日本",
       "value": "/area/%E6%97%A5%E6%9C%AC"
      },
      {
       "title": "韩国",
       "value": "/area/%E9%9F%A9%E5%9B%BD"
      },
      {
       "title": "德国",
       "value": "/area/%E5%BE%B7%E5%9B%BD"
      },
      {
       "title": "泰国",
       "value": "/area/%E6%B3%B0%E5%9B%BD"
      },
      {
       "title": "印度",
       "value": "/area/%E5%8D%B0%E5%BA%A6"
      },
      {
       "title": "意大利",
       "value": "/area/%E6%84%8F%E5%A4%A7%E5%88%A9"
      },
      {
       "title": "西班牙",
       "value": "/area/%E8%A5%BF%E7%8F%AD%E7%89%99"
      },
      {
       "title": "加拿大",
       "value": "/area/%E5%8A%A0%E6%8B%BF%E5%A4%A7"
      },
      {
       "title": "其他",
       "value": "/area/%E5%85%B6%E4%BB%96"
      }
     ],
     "belongTo": {
      "paramName": "categoryId",
      "value": [
       "1"
      ]
     }
    },
    {
     "name": "sourceFilter_6b576dd439a7",
     "title": "全部语言",
     "type": "enumeration",
     "value": "__moreplay_all__",
     "enumOptions": [
      {
       "title": "全部",
       "value": "__moreplay_all__"
      },
      {
       "title": "国语",
       "value": "/lang/%E5%9B%BD%E8%AF%AD"
      },
      {
       "title": "英语",
       "value": "/lang/%E8%8B%B1%E8%AF%AD"
      },
      {
       "title": "粤语",
       "value": "/lang/%E7%B2%A4%E8%AF%AD"
      },
      {
       "title": "闽南语",
       "value": "/lang/%E9%97%BD%E5%8D%97%E8%AF%AD"
      },
      {
       "title": "韩语",
       "value": "/lang/%E9%9F%A9%E8%AF%AD"
      },
      {
       "title": "日语",
       "value": "/lang/%E6%97%A5%E8%AF%AD"
      },
      {
       "title": "法语",
       "value": "/lang/%E6%B3%95%E8%AF%AD"
      },
      {
       "title": "德语",
       "value": "/lang/%E5%BE%B7%E8%AF%AD"
      },
      {
       "title": "其它",
       "value": "/lang/%E5%85%B6%E5%AE%83"
      }
     ],
     "belongTo": {
      "paramName": "categoryId",
      "value": [
       "1"
      ]
     }
    },
    {
     "name": "sourceFilter_8bdde66aaf7b",
     "title": "全部时间",
     "type": "enumeration",
     "value": "__moreplay_all__",
     "enumOptions": [
      {
       "title": "全部",
       "value": "__moreplay_all__"
      },
      {
       "title": "2026",
       "value": "/year/2026"
      },
      {
       "title": "2025",
       "value": "/year/2025"
      },
      {
       "title": "2024",
       "value": "/year/2024"
      },
      {
       "title": "2023",
       "value": "/year/2023"
      },
      {
       "title": "2022",
       "value": "/year/2022"
      },
      {
       "title": "2021",
       "value": "/year/2021"
      },
      {
       "title": "2020",
       "value": "/year/2020"
      },
      {
       "title": "2019",
       "value": "/year/2019"
      },
      {
       "title": "2018",
       "value": "/year/2018"
      },
      {
       "title": "2017",
       "value": "/year/2017"
      },
      {
       "title": "2016",
       "value": "/year/2016"
      },
      {
       "title": "2015",
       "value": "/year/2015"
      },
      {
       "title": "2014",
       "value": "/year/2014"
      },
      {
       "title": "2013",
       "value": "/year/2013"
      },
      {
       "title": "2012",
       "value": "/year/2012"
      },
      {
       "title": "2011",
       "value": "/year/2011"
      },
      {
       "title": "2010",
       "value": "/year/2010"
      },
      {
       "title": "2009",
       "value": "/year/2009"
      },
      {
       "title": "2008",
       "value": "/year/2008"
      },
      {
       "title": "2007",
       "value": "/year/2007"
      },
      {
       "title": "2006",
       "value": "/year/2006"
      }
     ],
     "belongTo": {
      "paramName": "categoryId",
      "value": [
       "1"
      ]
     }
    },
    {
     "name": "sourceFilter_42cb19f486c7",
     "title": "字母查找",
     "type": "enumeration",
     "value": "__moreplay_all__",
     "enumOptions": [
      {
       "title": "全部",
       "value": "__moreplay_all__"
      },
      {
       "title": "A",
       "value": "/letter/A"
      },
      {
       "title": "B",
       "value": "/letter/B"
      },
      {
       "title": "C",
       "value": "/letter/C"
      },
      {
       "title": "D",
       "value": "/letter/D"
      },
      {
       "title": "E",
       "value": "/letter/E"
      },
      {
       "title": "F",
       "value": "/letter/F"
      },
      {
       "title": "G",
       "value": "/letter/G"
      },
      {
       "title": "H",
       "value": "/letter/H"
      },
      {
       "title": "I",
       "value": "/letter/I"
      },
      {
       "title": "J",
       "value": "/letter/J"
      },
      {
       "title": "K",
       "value": "/letter/K"
      },
      {
       "title": "L",
       "value": "/letter/L"
      },
      {
       "title": "M",
       "value": "/letter/M"
      },
      {
       "title": "N",
       "value": "/letter/N"
      },
      {
       "title": "O",
       "value": "/letter/O"
      },
      {
       "title": "P",
       "value": "/letter/P"
      },
      {
       "title": "Q",
       "value": "/letter/Q"
      },
      {
       "title": "R",
       "value": "/letter/R"
      },
      {
       "title": "S",
       "value": "/letter/S"
      },
      {
       "title": "T",
       "value": "/letter/T"
      },
      {
       "title": "U",
       "value": "/letter/U"
      },
      {
       "title": "V",
       "value": "/letter/V"
      },
      {
       "title": "W",
       "value": "/letter/W"
      },
      {
       "title": "X",
       "value": "/letter/X"
      },
      {
       "title": "Y",
       "value": "/letter/Y"
      },
      {
       "title": "Z",
       "value": "/letter/Z"
      },
      {
       "title": "0-9",
       "value": "/letter/0-9"
      }
     ],
     "belongTo": {
      "paramName": "categoryId",
      "value": [
       "1"
      ]
     }
    },
    {
     "name": "sourceFilter_22da9c97d302",
     "title": "排序",
     "type": "enumeration",
     "value": "__moreplay_all__",
     "enumOptions": [
      {
       "title": "全部",
       "value": "__moreplay_all__"
      },
      {
       "title": "时间排序",
       "value": "/by/time"
      },
      {
       "title": "人气排序",
       "value": "/by/hits"
      },
      {
       "title": "评分排序",
       "value": "/by/score"
      }
     ],
     "belongTo": {
      "paramName": "categoryId",
      "value": [
       "1"
      ]
     }
    },
    {
     "name": "sourceFilter_a6bdd95f6286",
     "title": "全部剧情",
     "type": "enumeration",
     "value": "__moreplay_all__",
     "enumOptions": [
      {
       "title": "全部",
       "value": "__moreplay_all__"
      },
      {
       "title": "古装",
       "value": "/class/%E5%8F%A4%E8%A3%85"
      },
      {
       "title": "战争",
       "value": "/class/%E6%88%98%E4%BA%89"
      },
      {
       "title": "青春偶像",
       "value": "/class/%E9%9D%92%E6%98%A5%E5%81%B6%E5%83%8F"
      },
      {
       "title": "喜剧",
       "value": "/class/%E5%96%9C%E5%89%A7"
      },
      {
       "title": "家庭",
       "value": "/class/%E5%AE%B6%E5%BA%AD"
      },
      {
       "title": "犯罪",
       "value": "/class/%E7%8A%AF%E7%BD%AA"
      },
      {
       "title": "动作",
       "value": "/class/%E5%8A%A8%E4%BD%9C"
      },
      {
       "title": "奇幻",
       "value": "/class/%E5%A5%87%E5%B9%BB"
      },
      {
       "title": "剧情",
       "value": "/class/%E5%89%A7%E6%83%85"
      },
      {
       "title": "历史",
       "value": "/class/%E5%8E%86%E5%8F%B2"
      },
      {
       "title": "经典",
       "value": "/class/%E7%BB%8F%E5%85%B8"
      },
      {
       "title": "乡村",
       "value": "/class/%E4%B9%A1%E6%9D%91"
      },
      {
       "title": "情景",
       "value": "/class/%E6%83%85%E6%99%AF"
      },
      {
       "title": "商战",
       "value": "/class/%E5%95%86%E6%88%98"
      },
      {
       "title": "网剧",
       "value": "/class/%E7%BD%91%E5%89%A7"
      },
      {
       "title": "其他",
       "value": "/class/%E5%85%B6%E4%BB%96"
      }
     ],
     "belongTo": {
      "paramName": "categoryId",
      "value": [
       "2"
      ]
     }
    },
    {
     "name": "sourceFilter_1562866343fa",
     "title": "全部地区",
     "type": "enumeration",
     "value": "__moreplay_all__",
     "enumOptions": [
      {
       "title": "全部",
       "value": "__moreplay_all__"
      },
      {
       "title": "大陆",
       "value": "/area/%E5%A4%A7%E9%99%86"
      },
      {
       "title": "内地",
       "value": "/area/%E5%86%85%E5%9C%B0"
      },
      {
       "title": "韩国",
       "value": "/area/%E9%9F%A9%E5%9B%BD"
      },
      {
       "title": "香港",
       "value": "/area/%E9%A6%99%E6%B8%AF"
      },
      {
       "title": "台湾",
       "value": "/area/%E5%8F%B0%E6%B9%BE"
      },
      {
       "title": "日本",
       "value": "/area/%E6%97%A5%E6%9C%AC"
      },
      {
       "title": "美国",
       "value": "/area/%E7%BE%8E%E5%9B%BD"
      },
      {
       "title": "泰国",
       "value": "/area/%E6%B3%B0%E5%9B%BD"
      },
      {
       "title": "英国",
       "value": "/area/%E8%8B%B1%E5%9B%BD"
      },
      {
       "title": "新加坡",
       "value": "/area/%E6%96%B0%E5%8A%A0%E5%9D%A1"
      },
      {
       "title": "其他",
       "value": "/area/%E5%85%B6%E4%BB%96"
      }
     ],
     "belongTo": {
      "paramName": "categoryId",
      "value": [
       "2"
      ]
     }
    },
    {
     "name": "sourceFilter_575303f0dcdb",
     "title": "全部语言",
     "type": "enumeration",
     "value": "__moreplay_all__",
     "enumOptions": [
      {
       "title": "全部",
       "value": "__moreplay_all__"
      },
      {
       "title": "国语",
       "value": "/lang/%E5%9B%BD%E8%AF%AD"
      },
      {
       "title": "英语",
       "value": "/lang/%E8%8B%B1%E8%AF%AD"
      },
      {
       "title": "粤语",
       "value": "/lang/%E7%B2%A4%E8%AF%AD"
      },
      {
       "title": "闽南语",
       "value": "/lang/%E9%97%BD%E5%8D%97%E8%AF%AD"
      },
      {
       "title": "韩语",
       "value": "/lang/%E9%9F%A9%E8%AF%AD"
      },
      {
       "title": "日语",
       "value": "/lang/%E6%97%A5%E8%AF%AD"
      },
      {
       "title": "其它",
       "value": "/lang/%E5%85%B6%E5%AE%83"
      }
     ],
     "belongTo": {
      "paramName": "categoryId",
      "value": [
       "2"
      ]
     }
    },
    {
     "name": "sourceFilter_a40d92d29492",
     "title": "全部时间",
     "type": "enumeration",
     "value": "__moreplay_all__",
     "enumOptions": [
      {
       "title": "全部",
       "value": "__moreplay_all__"
      },
      {
       "title": "2026",
       "value": "/year/2026"
      },
      {
       "title": "2025",
       "value": "/year/2025"
      },
      {
       "title": "2024",
       "value": "/year/2024"
      },
      {
       "title": "2023",
       "value": "/year/2023"
      },
      {
       "title": "2022",
       "value": "/year/2022"
      },
      {
       "title": "2021",
       "value": "/year/2021"
      },
      {
       "title": "2020",
       "value": "/year/2020"
      },
      {
       "title": "2019",
       "value": "/year/2019"
      },
      {
       "title": "2018",
       "value": "/year/2018"
      },
      {
       "title": "2017",
       "value": "/year/2017"
      },
      {
       "title": "2016",
       "value": "/year/2016"
      },
      {
       "title": "2015",
       "value": "/year/2015"
      },
      {
       "title": "2014",
       "value": "/year/2014"
      },
      {
       "title": "2013",
       "value": "/year/2013"
      },
      {
       "title": "2012",
       "value": "/year/2012"
      },
      {
       "title": "2011",
       "value": "/year/2011"
      },
      {
       "title": "2010",
       "value": "/year/2010"
      },
      {
       "title": "2009",
       "value": "/year/2009"
      },
      {
       "title": "2008",
       "value": "/year/2008"
      },
      {
       "title": "2007",
       "value": "/year/2007"
      },
      {
       "title": "2006",
       "value": "/year/2006"
      }
     ],
     "belongTo": {
      "paramName": "categoryId",
      "value": [
       "2"
      ]
     }
    },
    {
     "name": "sourceFilter_cf431886e46f",
     "title": "字母查找",
     "type": "enumeration",
     "value": "__moreplay_all__",
     "enumOptions": [
      {
       "title": "全部",
       "value": "__moreplay_all__"
      },
      {
       "title": "A",
       "value": "/letter/A"
      },
      {
       "title": "B",
       "value": "/letter/B"
      },
      {
       "title": "C",
       "value": "/letter/C"
      },
      {
       "title": "D",
       "value": "/letter/D"
      },
      {
       "title": "E",
       "value": "/letter/E"
      },
      {
       "title": "F",
       "value": "/letter/F"
      },
      {
       "title": "G",
       "value": "/letter/G"
      },
      {
       "title": "H",
       "value": "/letter/H"
      },
      {
       "title": "I",
       "value": "/letter/I"
      },
      {
       "title": "J",
       "value": "/letter/J"
      },
      {
       "title": "K",
       "value": "/letter/K"
      },
      {
       "title": "L",
       "value": "/letter/L"
      },
      {
       "title": "M",
       "value": "/letter/M"
      },
      {
       "title": "N",
       "value": "/letter/N"
      },
      {
       "title": "O",
       "value": "/letter/O"
      },
      {
       "title": "P",
       "value": "/letter/P"
      },
      {
       "title": "Q",
       "value": "/letter/Q"
      },
      {
       "title": "R",
       "value": "/letter/R"
      },
      {
       "title": "S",
       "value": "/letter/S"
      },
      {
       "title": "T",
       "value": "/letter/T"
      },
      {
       "title": "U",
       "value": "/letter/U"
      },
      {
       "title": "V",
       "value": "/letter/V"
      },
      {
       "title": "W",
       "value": "/letter/W"
      },
      {
       "title": "X",
       "value": "/letter/X"
      },
      {
       "title": "Y",
       "value": "/letter/Y"
      },
      {
       "title": "Z",
       "value": "/letter/Z"
      },
      {
       "title": "0-9",
       "value": "/letter/0-9"
      }
     ],
     "belongTo": {
      "paramName": "categoryId",
      "value": [
       "2"
      ]
     }
    },
    {
     "name": "sourceFilter_736b25cc95b3",
     "title": "排序",
     "type": "enumeration",
     "value": "__moreplay_all__",
     "enumOptions": [
      {
       "title": "全部",
       "value": "__moreplay_all__"
      },
      {
       "title": "时间排序",
       "value": "/by/time"
      },
      {
       "title": "人气排序",
       "value": "/by/hits"
      },
      {
       "title": "评分排序",
       "value": "/by/score"
      }
     ],
     "belongTo": {
      "paramName": "categoryId",
      "value": [
       "2"
      ]
     }
    },
    {
     "name": "sourceFilter_a48d1355746e",
     "title": "全部剧情",
     "type": "enumeration",
     "value": "__moreplay_all__",
     "enumOptions": [
      {
       "title": "全部",
       "value": "__moreplay_all__"
      },
      {
       "title": "情感",
       "value": "/class/%E6%83%85%E6%84%9F"
      },
      {
       "title": "科幻",
       "value": "/class/%E7%A7%91%E5%B9%BB"
      },
      {
       "title": "热血",
       "value": "/class/%E7%83%AD%E8%A1%80"
      },
      {
       "title": "推理",
       "value": "/class/%E6%8E%A8%E7%90%86"
      },
      {
       "title": "搞笑",
       "value": "/class/%E6%90%9E%E7%AC%91"
      },
      {
       "title": "冒险",
       "value": "/class/%E5%86%92%E9%99%A9"
      },
      {
       "title": "萝莉",
       "value": "/class/%E8%90%9D%E8%8E%89"
      },
      {
       "title": "校园",
       "value": "/class/%E6%A0%A1%E5%9B%AD"
      },
      {
       "title": "动作",
       "value": "/class/%E5%8A%A8%E4%BD%9C"
      },
      {
       "title": "机战",
       "value": "/class/%E6%9C%BA%E6%88%98"
      },
      {
       "title": "运动",
       "value": "/class/%E8%BF%90%E5%8A%A8"
      },
      {
       "title": "战争",
       "value": "/class/%E6%88%98%E4%BA%89"
      },
      {
       "title": "少年",
       "value": "/class/%E5%B0%91%E5%B9%B4"
      },
      {
       "title": "少女",
       "value": "/class/%E5%B0%91%E5%A5%B3"
      },
      {
       "title": "社会",
       "value": "/class/%E7%A4%BE%E4%BC%9A"
      },
      {
       "title": "原创",
       "value": "/class/%E5%8E%9F%E5%88%9B"
      },
      {
       "title": "亲子",
       "value": "/class/%E4%BA%B2%E5%AD%90"
      },
      {
       "title": "益智",
       "value": "/class/%E7%9B%8A%E6%99%BA"
      },
      {
       "title": "励志",
       "value": "/class/%E5%8A%B1%E5%BF%97"
      },
      {
       "title": "其他",
       "value": "/class/%E5%85%B6%E4%BB%96"
      }
     ],
     "belongTo": {
      "paramName": "categoryId",
      "value": [
       "4"
      ]
     }
    },
    {
     "name": "sourceFilter_3b5069632366",
     "title": "全部地区",
     "type": "enumeration",
     "value": "__moreplay_all__",
     "enumOptions": [
      {
       "title": "全部",
       "value": "__moreplay_all__"
      },
      {
       "title": "国产",
       "value": "/area/%E5%9B%BD%E4%BA%A7"
      },
      {
       "title": "日本",
       "value": "/area/%E6%97%A5%E6%9C%AC"
      },
      {
       "title": "欧美",
       "value": "/area/%E6%AC%A7%E7%BE%8E"
      },
      {
       "title": "其他",
       "value": "/area/%E5%85%B6%E4%BB%96"
      }
     ],
     "belongTo": {
      "paramName": "categoryId",
      "value": [
       "4"
      ]
     }
    },
    {
     "name": "sourceFilter_b82bb07beada",
     "title": "全部语言",
     "type": "enumeration",
     "value": "__moreplay_all__",
     "enumOptions": [
      {
       "title": "全部",
       "value": "__moreplay_all__"
      },
      {
       "title": "国语",
       "value": "/lang/%E5%9B%BD%E8%AF%AD"
      },
      {
       "title": "英语",
       "value": "/lang/%E8%8B%B1%E8%AF%AD"
      },
      {
       "title": "粤语",
       "value": "/lang/%E7%B2%A4%E8%AF%AD"
      },
      {
       "title": "闽南语",
       "value": "/lang/%E9%97%BD%E5%8D%97%E8%AF%AD"
      },
      {
       "title": "韩语",
       "value": "/lang/%E9%9F%A9%E8%AF%AD"
      },
      {
       "title": "日语",
       "value": "/lang/%E6%97%A5%E8%AF%AD"
      },
      {
       "title": "其它",
       "value": "/lang/%E5%85%B6%E5%AE%83"
      }
     ],
     "belongTo": {
      "paramName": "categoryId",
      "value": [
       "4"
      ]
     }
    },
    {
     "name": "sourceFilter_f8fde0aa994f",
     "title": "全部时间",
     "type": "enumeration",
     "value": "__moreplay_all__",
     "enumOptions": [
      {
       "title": "全部",
       "value": "__moreplay_all__"
      },
      {
       "title": "2026",
       "value": "/year/2026"
      },
      {
       "title": "2025",
       "value": "/year/2025"
      },
      {
       "title": "2024",
       "value": "/year/2024"
      },
      {
       "title": "2023",
       "value": "/year/2023"
      },
      {
       "title": "2022",
       "value": "/year/2022"
      },
      {
       "title": "2021",
       "value": "/year/2021"
      },
      {
       "title": "2020",
       "value": "/year/2020"
      },
      {
       "title": "2019",
       "value": "/year/2019"
      },
      {
       "title": "2018",
       "value": "/year/2018"
      },
      {
       "title": "2017",
       "value": "/year/2017"
      },
      {
       "title": "2016",
       "value": "/year/2016"
      },
      {
       "title": "2015",
       "value": "/year/2015"
      },
      {
       "title": "2014",
       "value": "/year/2014"
      },
      {
       "title": "2013",
       "value": "/year/2013"
      },
      {
       "title": "2012",
       "value": "/year/2012"
      },
      {
       "title": "2011",
       "value": "/year/2011"
      },
      {
       "title": "2010",
       "value": "/year/2010"
      },
      {
       "title": "2009",
       "value": "/year/2009"
      },
      {
       "title": "2008",
       "value": "/year/2008"
      },
      {
       "title": "2007",
       "value": "/year/2007"
      },
      {
       "title": "2006",
       "value": "/year/2006"
      }
     ],
     "belongTo": {
      "paramName": "categoryId",
      "value": [
       "4"
      ]
     }
    },
    {
     "name": "sourceFilter_6421f78f298b",
     "title": "字母查找",
     "type": "enumeration",
     "value": "__moreplay_all__",
     "enumOptions": [
      {
       "title": "全部",
       "value": "__moreplay_all__"
      },
      {
       "title": "A",
       "value": "/letter/A"
      },
      {
       "title": "B",
       "value": "/letter/B"
      },
      {
       "title": "C",
       "value": "/letter/C"
      },
      {
       "title": "D",
       "value": "/letter/D"
      },
      {
       "title": "E",
       "value": "/letter/E"
      },
      {
       "title": "F",
       "value": "/letter/F"
      },
      {
       "title": "G",
       "value": "/letter/G"
      },
      {
       "title": "H",
       "value": "/letter/H"
      },
      {
       "title": "I",
       "value": "/letter/I"
      },
      {
       "title": "J",
       "value": "/letter/J"
      },
      {
       "title": "K",
       "value": "/letter/K"
      },
      {
       "title": "L",
       "value": "/letter/L"
      },
      {
       "title": "M",
       "value": "/letter/M"
      },
      {
       "title": "N",
       "value": "/letter/N"
      },
      {
       "title": "O",
       "value": "/letter/O"
      },
      {
       "title": "P",
       "value": "/letter/P"
      },
      {
       "title": "Q",
       "value": "/letter/Q"
      },
      {
       "title": "R",
       "value": "/letter/R"
      },
      {
       "title": "S",
       "value": "/letter/S"
      },
      {
       "title": "T",
       "value": "/letter/T"
      },
      {
       "title": "U",
       "value": "/letter/U"
      },
      {
       "title": "V",
       "value": "/letter/V"
      },
      {
       "title": "W",
       "value": "/letter/W"
      },
      {
       "title": "X",
       "value": "/letter/X"
      },
      {
       "title": "Y",
       "value": "/letter/Y"
      },
      {
       "title": "Z",
       "value": "/letter/Z"
      },
      {
       "title": "0-9",
       "value": "/letter/0-9"
      }
     ],
     "belongTo": {
      "paramName": "categoryId",
      "value": [
       "4"
      ]
     }
    },
    {
     "name": "sourceFilter_822f7e22c618",
     "title": "排序",
     "type": "enumeration",
     "value": "__moreplay_all__",
     "enumOptions": [
      {
       "title": "全部",
       "value": "__moreplay_all__"
      },
      {
       "title": "时间排序",
       "value": "/by/time"
      },
      {
       "title": "人气排序",
       "value": "/by/hits"
      },
      {
       "title": "评分排序",
       "value": "/by/score"
      }
     ],
     "belongTo": {
      "paramName": "categoryId",
      "value": [
       "4"
      ]
     }
    },
    {
     "name": "sourceFilter_703f8f1d0b16",
     "title": "全部时间",
     "type": "enumeration",
     "value": "__moreplay_all__",
     "enumOptions": [
      {
       "title": "全部",
       "value": "__moreplay_all__"
      },
      {
       "title": "2026",
       "value": "/year/2026"
      },
      {
       "title": "2025",
       "value": "/year/2025"
      },
      {
       "title": "2024",
       "value": "/year/2024"
      },
      {
       "title": "2023",
       "value": "/year/2023"
      },
      {
       "title": "2022",
       "value": "/year/2022"
      },
      {
       "title": "2021",
       "value": "/year/2021"
      },
      {
       "title": "2020",
       "value": "/year/2020"
      },
      {
       "title": "2019",
       "value": "/year/2019"
      },
      {
       "title": "2018",
       "value": "/year/2018"
      },
      {
       "title": "2017",
       "value": "/year/2017"
      },
      {
       "title": "2016",
       "value": "/year/2016"
      },
      {
       "title": "2015",
       "value": "/year/2015"
      },
      {
       "title": "2014",
       "value": "/year/2014"
      },
      {
       "title": "2013",
       "value": "/year/2013"
      },
      {
       "title": "2012",
       "value": "/year/2012"
      },
      {
       "title": "2011",
       "value": "/year/2011"
      },
      {
       "title": "2010",
       "value": "/year/2010"
      },
      {
       "title": "2009",
       "value": "/year/2009"
      },
      {
       "title": "2008",
       "value": "/year/2008"
      },
      {
       "title": "2007",
       "value": "/year/2007"
      },
      {
       "title": "2006",
       "value": "/year/2006"
      }
     ],
     "belongTo": {
      "paramName": "categoryId",
      "value": [
       "5"
      ]
     }
    },
    {
     "name": "sourceFilter_30fcdfb7d1e6",
     "title": "字母查找",
     "type": "enumeration",
     "value": "__moreplay_all__",
     "enumOptions": [
      {
       "title": "全部",
       "value": "__moreplay_all__"
      },
      {
       "title": "A",
       "value": "/letter/A"
      },
      {
       "title": "B",
       "value": "/letter/B"
      },
      {
       "title": "C",
       "value": "/letter/C"
      },
      {
       "title": "D",
       "value": "/letter/D"
      },
      {
       "title": "E",
       "value": "/letter/E"
      },
      {
       "title": "F",
       "value": "/letter/F"
      },
      {
       "title": "G",
       "value": "/letter/G"
      },
      {
       "title": "H",
       "value": "/letter/H"
      },
      {
       "title": "I",
       "value": "/letter/I"
      },
      {
       "title": "J",
       "value": "/letter/J"
      },
      {
       "title": "K",
       "value": "/letter/K"
      },
      {
       "title": "L",
       "value": "/letter/L"
      },
      {
       "title": "M",
       "value": "/letter/M"
      },
      {
       "title": "N",
       "value": "/letter/N"
      },
      {
       "title": "O",
       "value": "/letter/O"
      },
      {
       "title": "P",
       "value": "/letter/P"
      },
      {
       "title": "Q",
       "value": "/letter/Q"
      },
      {
       "title": "R",
       "value": "/letter/R"
      },
      {
       "title": "S",
       "value": "/letter/S"
      },
      {
       "title": "T",
       "value": "/letter/T"
      },
      {
       "title": "U",
       "value": "/letter/U"
      },
      {
       "title": "V",
       "value": "/letter/V"
      },
      {
       "title": "W",
       "value": "/letter/W"
      },
      {
       "title": "X",
       "value": "/letter/X"
      },
      {
       "title": "Y",
       "value": "/letter/Y"
      },
      {
       "title": "Z",
       "value": "/letter/Z"
      },
      {
       "title": "0-9",
       "value": "/letter/0-9"
      }
     ],
     "belongTo": {
      "paramName": "categoryId",
      "value": [
       "5"
      ]
     }
    },
    {
     "name": "sourceFilter_954ec06a2e1e",
     "title": "排序",
     "type": "enumeration",
     "value": "__moreplay_all__",
     "enumOptions": [
      {
       "title": "全部",
       "value": "__moreplay_all__"
      },
      {
       "title": "时间排序",
       "value": "/by/time"
      },
      {
       "title": "人气排序",
       "value": "/by/hits"
      },
      {
       "title": "评分排序",
       "value": "/by/score"
      }
     ],
     "belongTo": {
      "paramName": "categoryId",
      "value": [
       "5"
      ]
     }
    },
    {
     "name": "sourceFilter_eb8c43d2f0fd",
     "title": "全部剧情",
     "type": "enumeration",
     "value": "__moreplay_all__",
     "enumOptions": [
      {
       "title": "全部",
       "value": "__moreplay_all__"
      },
      {
       "title": "选秀",
       "value": "/class/%E9%80%89%E7%A7%80"
      },
      {
       "title": "情感",
       "value": "/class/%E6%83%85%E6%84%9F"
      },
      {
       "title": "访谈",
       "value": "/class/%E8%AE%BF%E8%B0%88"
      },
      {
       "title": "播报",
       "value": "/class/%E6%92%AD%E6%8A%A5"
      },
      {
       "title": "旅游",
       "value": "/class/%E6%97%85%E6%B8%B8"
      },
      {
       "title": "音乐",
       "value": "/class/%E9%9F%B3%E4%B9%90"
      },
      {
       "title": "美食",
       "value": "/class/%E7%BE%8E%E9%A3%9F"
      },
      {
       "title": "纪实",
       "value": "/class/%E7%BA%AA%E5%AE%9E"
      },
      {
       "title": "曲艺",
       "value": "/class/%E6%9B%B2%E8%89%BA"
      },
      {
       "title": "生活",
       "value": "/class/%E7%94%9F%E6%B4%BB"
      },
      {
       "title": "游戏互动",
       "value": "/class/%E6%B8%B8%E6%88%8F%E4%BA%92%E5%8A%A8"
      },
      {
       "title": "财经",
       "value": "/class/%E8%B4%A2%E7%BB%8F"
      },
      {
       "title": "求职",
       "value": "/class/%E6%B1%82%E8%81%8C"
      }
     ],
     "belongTo": {
      "paramName": "categoryId",
      "value": [
       "3"
      ]
     }
    },
    {
     "name": "sourceFilter_773d8c9ee61c",
     "title": "全部地区",
     "type": "enumeration",
     "value": "__moreplay_all__",
     "enumOptions": [
      {
       "title": "全部",
       "value": "__moreplay_all__"
      },
      {
       "title": "内地",
       "value": "/area/%E5%86%85%E5%9C%B0"
      },
      {
       "title": "港台",
       "value": "/area/%E6%B8%AF%E5%8F%B0"
      },
      {
       "title": "日韩",
       "value": "/area/%E6%97%A5%E9%9F%A9"
      },
      {
       "title": "欧美",
       "value": "/area/%E6%AC%A7%E7%BE%8E"
      }
     ],
     "belongTo": {
      "paramName": "categoryId",
      "value": [
       "3"
      ]
     }
    },
    {
     "name": "sourceFilter_f5b24b05a04b",
     "title": "全部语言",
     "type": "enumeration",
     "value": "__moreplay_all__",
     "enumOptions": [
      {
       "title": "全部",
       "value": "__moreplay_all__"
      },
      {
       "title": "国语",
       "value": "/lang/%E5%9B%BD%E8%AF%AD"
      },
      {
       "title": "英语",
       "value": "/lang/%E8%8B%B1%E8%AF%AD"
      },
      {
       "title": "粤语",
       "value": "/lang/%E7%B2%A4%E8%AF%AD"
      },
      {
       "title": "闽南语",
       "value": "/lang/%E9%97%BD%E5%8D%97%E8%AF%AD"
      },
      {
       "title": "韩语",
       "value": "/lang/%E9%9F%A9%E8%AF%AD"
      },
      {
       "title": "日语",
       "value": "/lang/%E6%97%A5%E8%AF%AD"
      },
      {
       "title": "其它",
       "value": "/lang/%E5%85%B6%E5%AE%83"
      }
     ],
     "belongTo": {
      "paramName": "categoryId",
      "value": [
       "3"
      ]
     }
    },
    {
     "name": "sourceFilter_2e13a696ef93",
     "title": "全部时间",
     "type": "enumeration",
     "value": "__moreplay_all__",
     "enumOptions": [
      {
       "title": "全部",
       "value": "__moreplay_all__"
      },
      {
       "title": "2026",
       "value": "/year/2026"
      },
      {
       "title": "2025",
       "value": "/year/2025"
      },
      {
       "title": "2024",
       "value": "/year/2024"
      },
      {
       "title": "2023",
       "value": "/year/2023"
      },
      {
       "title": "2022",
       "value": "/year/2022"
      },
      {
       "title": "2021",
       "value": "/year/2021"
      },
      {
       "title": "2020",
       "value": "/year/2020"
      },
      {
       "title": "2019",
       "value": "/year/2019"
      },
      {
       "title": "2018",
       "value": "/year/2018"
      },
      {
       "title": "2017",
       "value": "/year/2017"
      },
      {
       "title": "2016",
       "value": "/year/2016"
      },
      {
       "title": "2015",
       "value": "/year/2015"
      },
      {
       "title": "2014",
       "value": "/year/2014"
      },
      {
       "title": "2013",
       "value": "/year/2013"
      },
      {
       "title": "2012",
       "value": "/year/2012"
      },
      {
       "title": "2011",
       "value": "/year/2011"
      },
      {
       "title": "2010",
       "value": "/year/2010"
      },
      {
       "title": "2009",
       "value": "/year/2009"
      },
      {
       "title": "2008",
       "value": "/year/2008"
      },
      {
       "title": "2007",
       "value": "/year/2007"
      },
      {
       "title": "2006",
       "value": "/year/2006"
      }
     ],
     "belongTo": {
      "paramName": "categoryId",
      "value": [
       "3"
      ]
     }
    },
    {
     "name": "sourceFilter_1a46a635d448",
     "title": "字母查找",
     "type": "enumeration",
     "value": "__moreplay_all__",
     "enumOptions": [
      {
       "title": "全部",
       "value": "__moreplay_all__"
      },
      {
       "title": "A",
       "value": "/letter/A"
      },
      {
       "title": "B",
       "value": "/letter/B"
      },
      {
       "title": "C",
       "value": "/letter/C"
      },
      {
       "title": "D",
       "value": "/letter/D"
      },
      {
       "title": "E",
       "value": "/letter/E"
      },
      {
       "title": "F",
       "value": "/letter/F"
      },
      {
       "title": "G",
       "value": "/letter/G"
      },
      {
       "title": "H",
       "value": "/letter/H"
      },
      {
       "title": "I",
       "value": "/letter/I"
      },
      {
       "title": "J",
       "value": "/letter/J"
      },
      {
       "title": "K",
       "value": "/letter/K"
      },
      {
       "title": "L",
       "value": "/letter/L"
      },
      {
       "title": "M",
       "value": "/letter/M"
      },
      {
       "title": "N",
       "value": "/letter/N"
      },
      {
       "title": "O",
       "value": "/letter/O"
      },
      {
       "title": "P",
       "value": "/letter/P"
      },
      {
       "title": "Q",
       "value": "/letter/Q"
      },
      {
       "title": "R",
       "value": "/letter/R"
      },
      {
       "title": "S",
       "value": "/letter/S"
      },
      {
       "title": "T",
       "value": "/letter/T"
      },
      {
       "title": "U",
       "value": "/letter/U"
      },
      {
       "title": "V",
       "value": "/letter/V"
      },
      {
       "title": "W",
       "value": "/letter/W"
      },
      {
       "title": "X",
       "value": "/letter/X"
      },
      {
       "title": "Y",
       "value": "/letter/Y"
      },
      {
       "title": "Z",
       "value": "/letter/Z"
      },
      {
       "title": "0-9",
       "value": "/letter/0-9"
      }
     ],
     "belongTo": {
      "paramName": "categoryId",
      "value": [
       "3"
      ]
     }
    },
    {
     "name": "sourceFilter_e00a6fcc4256",
     "title": "排序",
     "type": "enumeration",
     "value": "__moreplay_all__",
     "enumOptions": [
      {
       "title": "全部",
       "value": "__moreplay_all__"
      },
      {
       "title": "时间排序",
       "value": "/by/time"
      },
      {
       "title": "人气排序",
       "value": "/by/hits"
      },
      {
       "title": "评分排序",
       "value": "/by/score"
      }
     ],
     "belongTo": {
      "paramName": "categoryId",
      "value": [
       "3"
      ]
     }
    },
    {
     "name": "sourceFilter_028749fe7b66",
     "title": "字母查找",
     "type": "enumeration",
     "value": "__moreplay_all__",
     "enumOptions": [
      {
       "title": "全部",
       "value": "__moreplay_all__"
      },
      {
       "title": "A",
       "value": "/letter/A"
      },
      {
       "title": "B",
       "value": "/letter/B"
      },
      {
       "title": "C",
       "value": "/letter/C"
      },
      {
       "title": "D",
       "value": "/letter/D"
      },
      {
       "title": "E",
       "value": "/letter/E"
      },
      {
       "title": "F",
       "value": "/letter/F"
      },
      {
       "title": "G",
       "value": "/letter/G"
      },
      {
       "title": "H",
       "value": "/letter/H"
      },
      {
       "title": "I",
       "value": "/letter/I"
      },
      {
       "title": "J",
       "value": "/letter/J"
      },
      {
       "title": "K",
       "value": "/letter/K"
      },
      {
       "title": "L",
       "value": "/letter/L"
      },
      {
       "title": "M",
       "value": "/letter/M"
      },
      {
       "title": "N",
       "value": "/letter/N"
      },
      {
       "title": "O",
       "value": "/letter/O"
      },
      {
       "title": "P",
       "value": "/letter/P"
      },
      {
       "title": "Q",
       "value": "/letter/Q"
      },
      {
       "title": "R",
       "value": "/letter/R"
      },
      {
       "title": "S",
       "value": "/letter/S"
      },
      {
       "title": "T",
       "value": "/letter/T"
      },
      {
       "title": "U",
       "value": "/letter/U"
      },
      {
       "title": "V",
       "value": "/letter/V"
      },
      {
       "title": "W",
       "value": "/letter/W"
      },
      {
       "title": "X",
       "value": "/letter/X"
      },
      {
       "title": "Y",
       "value": "/letter/Y"
      },
      {
       "title": "Z",
       "value": "/letter/Z"
      },
      {
       "title": "0-9",
       "value": "/letter/0-9"
      }
     ],
     "belongTo": {
      "paramName": "categoryId",
      "value": [
       "20"
      ]
     }
    },
    {
     "name": "sourceFilter_9b0df30c5163",
     "title": "排序",
     "type": "enumeration",
     "value": "__moreplay_all__",
     "enumOptions": [
      {
       "title": "全部",
       "value": "__moreplay_all__"
      },
      {
       "title": "时间排序",
       "value": "/by/time"
      },
      {
       "title": "人气排序",
       "value": "/by/hits"
      },
      {
       "title": "评分排序",
       "value": "/by/score"
      }
     ],
     "belongTo": {
      "paramName": "categoryId",
      "value": [
       "20"
      ]
     }
    },
    {
     "name": "page",
     "title": "页码",
     "type": "page"
    }
   ]
  },
  {
   "id": "configCenter",
   "title": "⚙️ 配置中心",
   "subtitle": "网盘登录 / 站源设置 / 综合设置 / 备份数据",
   "functionName": "loadConfigCenter",
   "cacheDuration": 0,
   "params": []
  },
  {
   "id": "siteMonitor",
   "title": "📡 站点监控",
   "subtitle": "玩偶/木偶/虎斑/小斑/多多/花卷在线状态（实时）",
   "functionName": "loadSiteMonitor",
   "cacheDuration": 0,
   "params": []
  },
  {
   "id": "cookieStatus",
   "title": "🍪 账号配置状态",
   "subtitle": "看各网盘Cookie是否已配置、服务器是否连通",
   "functionName": "loadCookieStatus",
   "cacheDuration": 0,
   "params": []
  },
  {
   "id": "cookieTest",
   "title": "🍪 测试全部网盘",
   "subtitle": "实测聚合资源，统计各线路条数",
   "functionName": "loadCookieTest",
   "cacheDuration": 0,
   "params": []
  },
  {
   "id": "cookieSave",
   "title": "🍪 保存/更新共享配置",
   "subtitle": "保存Cookie到配置中心（复制网址打开）",
   "functionName": "loadCookieGuide",
   "cacheDuration": 0,
   "params": []
  },
  {
   "id": "cookieGuide",
   "title": "🍪 通用配置",
   "subtitle": "Cookie配置说明与配置中心链接",
   "functionName": "loadCookieGuide",
   "cacheDuration": 0,
   "params": []
  },
  {
   "id": "loadResource",
   "title": "外部资源匹配",
   "subtitle": "源详情匹配所属站点，TMDB 详情聚合所选搜索站点。",
   "functionName": "loadResource",
   "type": "stream",
   "cacheDuration": 0,
   "params": []
  },
  {
   "id": "searchSubtitle",
   "title": "当前资源字幕",
   "functionName": "searchSubtitle",
   "type": "subtitle",
   "cacheDuration": 0,
   "params": []
  },
  {
   "id": "loadSubtitle",
   "title": "当前资源字幕",
   "functionName": "loadSubtitle",
   "type": "subtitle",
   "cacheDuration": 0,
   "params": []
  }
 ],
 "search": {
  "id": "search",
  "title": "站点搜索",
  "functionName": "search",
  "params": [
   {
    "name": "keyword",
    "title": "关键词",
    "type": "input"
   },
   {
    "name": "page",
    "title": "页码",
    "type": "page"
   }
  ]
 }
};
var _0x354bd9=_0x1c64;(function(_0x1dd975,_0x5ef53e){var _0x91f365={_0x36eb3a:0x2ef,_0x5d638a:0x24e,_0x2a30bb:0x2cc,_0x148d9c:0x305,_0x3adc66:0x30a,_0x16062e:0x33e,_0xadbb68:0x33f,_0x43b646:0x277,_0x18d7c7:0x25c},_0x4c667a=_0x1c64,_0x584b15=_0x1dd975();while(!![]){try{var _0x9bb360=parseInt(_0x4c667a(_0x91f365._0x36eb3a))/(0x1259+-0x1e6c+0x2*0x60a)+parseInt(_0x4c667a(_0x91f365._0x5d638a))/(-0x26f*0x6+-0x5d7+0x1473)+-parseInt(_0x4c667a(_0x91f365._0x2a30bb))/(-0x5f6*0x6+-0x4*-0x422+0x133f)+parseInt(_0x4c667a(_0x91f365._0x148d9c))/(-0x11e9+-0x52*0x1c+0x3*0x8f7)+parseInt(_0x4c667a(_0x91f365._0x3adc66))/(0x397*0xa+0x123*0x8+0x1d*-0x18d)*(parseInt(_0x4c667a(_0x91f365._0x16062e))/(-0x7d2*0x2+0x2f*-0x55+-0x641*-0x5))+parseInt(_0x4c667a(_0x91f365._0xadbb68))/(-0x748+-0x2*-0x1235+-0x1*0x1d1b)*(parseInt(_0x4c667a(_0x91f365._0x43b646))/(0x22a9+-0x2*0x99d+-0x1*0xf67))+-parseInt(_0x4c667a(_0x91f365._0x18d7c7))/(0xc88*0x1+0x242+-0xec1);if(_0x9bb360===_0x5ef53e)break;else _0x584b15['push'](_0x584b15['shift']());}catch(_0xdca987){_0x584b15['push'](_0x584b15['shift']());}}}(_0xb106,-0x13f10e+0x112b2b+-0xf31*-0x125));function bridgeText(_0x2b7029){var _0x5063d7=_0x1c64;return String(_0x2b7029==null?'':_0x2b7029)[_0x5063d7(0x2b3)]();}function bridgeServer(_0x5617be){var _0x4b2379={_0x552f2f:0x242,_0x35191c:0x242},_0x2d5a7e=_0x1c64,_0x1abdfa=bridgeText(_0x5617be||DEFAULT_SERVER)[_0x2d5a7e(_0x4b2379._0x552f2f)](/\/+$/,'');if(!/^https?:\/\//i[_0x2d5a7e(0x2d1)](_0x1abdfa))_0x1abdfa=_0x2d5a7e(0x37a)+_0x1abdfa;return _0x1abdfa=_0x1abdfa[_0x2d5a7e(_0x4b2379._0x35191c)](/\/bridge\/cat-runtime\/cat-source\.[a-f0-9]{20}$/i,''),_0x1abdfa;}function bridgeLinkContext(_0x4cae0e){var _0x204942={_0xe9fc69:0x23c,_0xfd6e4d:0x24d,_0x3f41c9:0x381,_0x35cb74:0x1ea,_0x439e68:0x338},_0x510914=_0x1c64,_0x443319=bridgeText(_0x4cae0e);if(_0x443319[_0x510914(_0x204942._0xe9fc69)](_0x510914(0x25d)+_0x510914(_0x204942._0xfd6e4d))!==0x1*0x638+0x6*-0x4d4+0x16c0)return null;try{var _0x1994c2=JSON[_0x510914(0x1f4)](decodeURIComponent(_0x443319[_0x510914(_0x204942._0x3f41c9)](0x6*-0x2d9+0x5ad+0xb74)));return _0x1994c2&&typeof _0x1994c2===_0x510914(_0x204942._0x35cb74)&&!Array[_0x510914(_0x204942._0x439e68)](_0x1994c2)?_0x1994c2:null;}catch(_0x2e819a){return null;}}function serverFromLink(_0x4705e6){var _0x3d628e={_0x49ce11:0x35d},_0x413954=_0x1c64;return bridgeText((bridgeLinkContext(_0x4705e6)||{})[_0x413954(_0x3d628e._0x49ce11)]);}function bridgeTmdbEnabled(_0x8139b4){var _0x46390d={_0x3b65ea:0x2d6,_0x22017e:0x2fc},_0x18bbe0=_0x1c64;return/^(?:on|true|1)$/i[_0x18bbe0(0x2d1)](bridgeText(_0x8139b4&&_0x8139b4[_0x18bbe0(_0x46390d._0x3b65ea)+_0x18bbe0(_0x46390d._0x22017e)]));}var BRIDGE_TMDB_PREFS=Object[_0x354bd9(0x21e)](null),BRIDGE_TMDB_PREF_LOAD=null,BRIDGE_TMDB_PREF_WRITE=null,BRIDGE_TMDB_PREF_JSON='',BRIDGE_TMDB_PREF_KEY=_0x354bd9(0x2a1)+_0x354bd9(0x231)+_0x354bd9(0x2c1)+_0x354bd9(0x25e);function bridgePreferenceScope(_0x44bc10){var _0x39b7f2={_0x53fd46:0x2a3},_0x5d54a5=_0x354bd9,_0x190f66=bridgeServer(_0x44bc10);return _0x190f66[_0x5d54a5(_0x39b7f2._0x53fd46)]<=-0x9e1+-0x2*0x85b+0x1e97&&!/[?#@]/[_0x5d54a5(0x2d1)](_0x190f66)?_0x190f66:'';}function _0x1c64(_0x34b916,_0x1c62df){var _0x33212e=_0xb106();return _0x1c64=function(_0x44d962,_0x305a04){_0x44d962=_0x44d962-(-0x1f86+0x7d5+0x1990);var _0x374723=_0x33212e[_0x44d962];return _0x374723;},_0x1c64(_0x34b916,_0x1c62df);}async function bridgeLoadPreference(){var _0x583ec3={_0x76ac21:0x2b6,_0x23c7bb:0x2b2,_0x32789b:0x327,_0x1c4d52:0x1e6,_0xc0222b:0x327,_0x3ed504:0x28c,_0x5efdc0:0x284,_0x18a012:0x340,_0x4533b3:0x2a3,_0x3f2beb:0x1f4,_0x4bb151:0x338,_0x11593f:0x1f5};if(BRIDGE_TMDB_PREF_LOAD)return BRIDGE_TMDB_PREF_LOAD;return BRIDGE_TMDB_PREF_LOAD=(async function(){var _0x14fe20={_0x40342e:0x35d,_0x115f8d:0x2cd,_0x212306:0x35d,_0x112c89:0x35d,_0xed974:0x36a,_0x58c929:0x2a3,_0x4662cd:0x376,_0x1c0084:0x20c,_0x406f5e:0x314},_0x3cb59f=_0x1c64;if(!Widget[_0x3cb59f(_0x583ec3._0x76ac21)]||typeof Widget[_0x3cb59f(0x2b6)][_0x3cb59f(_0x583ec3._0x23c7bb)]!==_0x3cb59f(_0x583ec3._0x32789b))return;var _0x2a0d2a;try{var _0x5c9e69=Widget[_0x3cb59f(_0x583ec3._0x76ac21)][_0x3cb59f(_0x583ec3._0x23c7bb)](BRIDGE_TMDB_PREF_KEY);if(_0x5c9e69&&typeof _0x5c9e69[_0x3cb59f(_0x583ec3._0x1c4d52)]===_0x3cb59f(0x327)){if(typeof setTimeout!==_0x3cb59f(_0x583ec3._0xc0222b)||typeof clearTimeout!==_0x3cb59f(_0x583ec3._0x32789b)){Promise[_0x3cb59f(_0x583ec3._0x3ed504)](_0x5c9e69)[_0x3cb59f(0x23b)](function(){});return;}_0x5c9e69=await Promise[_0x3cb59f(_0x583ec3._0x5efdc0)]([_0x5c9e69,new Promise(function(_0x372a70){_0x2a0d2a=setTimeout(function(){_0x372a70(null);},-0x1*-0x21a7+-0xa+-0x2139);})]);}var _0x2d568f=typeof _0x5c9e69===_0x3cb59f(_0x583ec3._0x18a012)&&_0x5c9e69[_0x3cb59f(_0x583ec3._0x4533b3)]<-0x10a4+0x641*0x1+0x3a63?JSON[_0x3cb59f(_0x583ec3._0x3f2beb)](_0x5c9e69):[];if(!Array[_0x3cb59f(_0x583ec3._0x4bb151)](_0x2d568f))return;_0x2d568f[_0x3cb59f(0x381)](-(0x17b*0x15+-0x4b9+-0x1a56*0x1))[_0x3cb59f(_0x583ec3._0x11593f)](function(_0x2d4eb9){var _0x2f67cc=_0x3cb59f;if(!_0x2d4eb9||!_0x2d4eb9[_0x2f67cc(_0x14fe20._0x40342e)]||typeof _0x2d4eb9[_0x2f67cc(_0x14fe20._0x115f8d)]!==_0x2f67cc(0x37d)||_0x2d4eb9[_0x2f67cc(_0x14fe20._0x212306)]!==bridgePreferenceScope(_0x2d4eb9[_0x2f67cc(_0x14fe20._0x112c89)]))return;Object[_0x2f67cc(_0x14fe20._0xed974)](BRIDGE_TMDB_PREFS)[_0x2f67cc(_0x14fe20._0x58c929)]<-0x132b+0x3fd*-0x6+-0x2b21*-0x1&&!Object[_0x2f67cc(0x34a)+'e'][_0x2f67cc(_0x14fe20._0x4662cd)+_0x2f67cc(_0x14fe20._0x1c0084)][_0x2f67cc(_0x14fe20._0x406f5e)](BRIDGE_TMDB_PREFS,_0x2d4eb9[_0x2f67cc(_0x14fe20._0x212306)])&&(BRIDGE_TMDB_PREFS[_0x2d4eb9[_0x2f67cc(0x35d)]]=_0x2d4eb9[_0x2f67cc(0x2cd)]);});}catch(_0x8bd6bf){}finally{if(_0x2a0d2a)clearTimeout(_0x2a0d2a);}}()),BRIDGE_TMDB_PREF_LOAD;}function bridgePersistPreference(){var _0x13f15d={_0x14516b:0x36a,_0x395a79:0x1f5,_0x177a97:0x2b6,_0xe21aa1:0x2b6,_0x51063e:0x2eb,_0x1478a0:0x327,_0x4b4e93:0x28a,_0x116106:0x2ee,_0x1db87d:0x28c,_0x41be5b:0x23b,_0x392d83:0x1e6},_0x3738bd={_0x1f1335:0x2b6,_0x44d23a:0x2eb},_0x3c6632=_0x354bd9,_0x41d164=Object[_0x3c6632(_0x13f15d._0x14516b)](BRIDGE_TMDB_PREFS);_0x41d164[_0x3c6632(0x381)](0x9*-0xec+0x25d6+-0x1d8a,-(0x1*-0x13f7+0x1c6*0xa+0x3*0xc1))[_0x3c6632(_0x13f15d._0x395a79)](function(_0x27de52){delete BRIDGE_TMDB_PREFS[_0x27de52];});if(!Widget[_0x3c6632(_0x13f15d._0x177a97)]||typeof Widget[_0x3c6632(_0x13f15d._0xe21aa1)][_0x3c6632(_0x13f15d._0x51063e)]!==_0x3c6632(_0x13f15d._0x1478a0))return;BRIDGE_TMDB_PREF_JSON=JSON[_0x3c6632(_0x13f15d._0x4b4e93)+'y'](_0x41d164[_0x3c6632(0x381)](-(-0x404*-0x1+0x7bd+-0xbb9))[_0x3c6632(_0x13f15d._0x116106)](function(_0x24fe5a){return{'server':_0x24fe5a,'enabled':BRIDGE_TMDB_PREFS[_0x24fe5a]};}));if(BRIDGE_TMDB_PREF_WRITE)return;var _0x7af16e=BRIDGE_TMDB_PREF_JSON;BRIDGE_TMDB_PREF_WRITE=Promise[_0x3c6632(_0x13f15d._0x1db87d)]()[_0x3c6632(0x1e6)](function(){var _0x2b93b3=_0x3c6632;return Widget[_0x2b93b3(_0x3738bd._0x1f1335)][_0x2b93b3(_0x3738bd._0x44d23a)](BRIDGE_TMDB_PREF_KEY,_0x7af16e);})[_0x3c6632(_0x13f15d._0x41be5b)](function(){})[_0x3c6632(_0x13f15d._0x392d83)](function(){BRIDGE_TMDB_PREF_WRITE=null;if(_0x7af16e!==BRIDGE_TMDB_PREF_JSON)bridgePersistPreference();});}async function bridgeRememberPreference(_0x3518d4){var _0x461051={_0x2c15f1:0x34a,_0x43b8bd:0x376,_0x9d45bb:0x20c,_0x1382f2:0x2fc,_0x2d9dd2:0x36a,_0x48088d:0x1f5},_0xdcfe06=_0x354bd9;if(!_0x3518d4||!Object[_0xdcfe06(_0x461051._0x2c15f1)+'e'][_0xdcfe06(_0x461051._0x43b8bd)+_0xdcfe06(_0x461051._0x9d45bb)][_0xdcfe06(0x314)](_0x3518d4,_0xdcfe06(0x2d6)+_0xdcfe06(_0x461051._0x1382f2)))return;var _0x4dc698=bridgePreferenceScope(serverFromParams(_0x3518d4));if(!_0x4dc698)return;var _0x3fa047=bridgeTmdbEnabled(_0x3518d4);if(BRIDGE_TMDB_PREFS[_0x4dc698]===_0x3fa047)return;delete BRIDGE_TMDB_PREFS[_0x4dc698],BRIDGE_TMDB_PREFS[_0x4dc698]=_0x3fa047,Object[_0xdcfe06(_0x461051._0x2d9dd2)](BRIDGE_TMDB_PREFS)[_0xdcfe06(0x381)](-0xf78+0x6a*-0x35+0x256a,-(0x7b+0x1*-0x17a9+0x1736))[_0xdcfe06(_0x461051._0x48088d)](function(_0x3b5783){delete BRIDGE_TMDB_PREFS[_0x3b5783];}),await bridgeLoadPreference(),bridgePersistPreference();}async function bridgeDetailEnabled(_0x3e1b82){var _0x16c9db={_0x8d3327:0x34a,_0x4f0bfc:0x376,_0x2830da:0x20c,_0x40e514:0x29c},_0x6e6290=_0x354bd9;await bridgeLoadPreference();var _0x2a26ab=bridgePreferenceScope(serverFromLink(_0x3e1b82));return Object[_0x6e6290(_0x16c9db._0x8d3327)+'e'][_0x6e6290(_0x16c9db._0x4f0bfc)+_0x6e6290(_0x16c9db._0x2830da)][_0x6e6290(0x314)](BRIDGE_TMDB_PREFS,_0x2a26ab)?BRIDGE_TMDB_PREFS[_0x2a26ab]:(bridgeLinkContext(_0x3e1b82)||{})[_0x6e6290(_0x16c9db._0x40e514)]===!![];}function bridgeTmdbLink(_0x1ab10b,_0xe7098){var _0x2764fa={_0x14e4fc:0x29c,_0x3b8dca:0x24d},_0x51b9cd=_0x354bd9,_0x37044f=bridgeLinkContext(_0x1ab10b);if(!_0x37044f||!_0xe7098&&!_0x37044f[_0x51b9cd(_0x2764fa._0x14e4fc)])return _0x1ab10b;if(_0xe7098)_0x37044f[_0x51b9cd(_0x2764fa._0x14e4fc)]=!![];else delete _0x37044f[_0x51b9cd(0x29c)];return _0x51b9cd(0x25d)+_0x51b9cd(_0x2764fa._0x3b8dca)+encodeURIComponent(JSON[_0x51b9cd(0x28a)+'y'](_0x37044f));}function bridgeDetailPreference(_0x9d26c0,_0x8d3337){var _0x39f341={_0x4657f1:0x338,_0x537ec3:0x2ee,_0x247a6c:0x2e8,_0xb3416a:0x37b,_0x271551:0x328,_0x2a8020:0x24c,_0x3e150d:0x31c,_0x2d99de:0x221,_0x4f0c14:0x334,_0x94c68f:0x21f,_0x30a71f:0x206},_0x365d69={_0x449b5e:0x338,_0x440793:0x334},_0x59557d=_0x354bd9;if(!_0x9d26c0||typeof _0x9d26c0!==_0x59557d(0x1ea))return _0x9d26c0;if(Array[_0x59557d(_0x39f341._0x4657f1)](_0x9d26c0)){var _0x4e99ab=_0x9d26c0[_0x59557d(_0x39f341._0x537ec3)](function(_0x11ef8c){return bridgeDetailPreference(_0x11ef8c,_0x8d3337);});return _0x4e99ab[_0x59557d(_0x39f341._0x247a6c)](function(_0x50c05c,_0x179fb3){return _0x50c05c!==_0x9d26c0[_0x179fb3];})?_0x4e99ab:_0x9d26c0;}if(_0x9d26c0[_0x59557d(_0x39f341._0xb3416a)]!==_0x59557d(_0x39f341._0x271551))return _0x9d26c0;var _0x3874c2=bridgeLinkContext(_0x9d26c0[_0x59557d(_0x39f341._0x2a8020)]);if(!_0x3874c2)return _0x9d26c0;if(_0x8d3337&&BRIDGE_REX_PROFILES?.[_0x59557d(_0x39f341._0x3e150d)+_0x59557d(_0x39f341._0x2d99de)](_0x3874c2,_0x9d26c0))_0x8d3337=![];var _0x1ef7ca=bridgeTmdbLink(_0x9d26c0[_0x59557d(_0x39f341._0x2a8020)],_0x8d3337),_0x597f25=_0x1ef7ca===_0x9d26c0[_0x59557d(_0x39f341._0x2a8020)]?_0x9d26c0:Object[_0x59557d(_0x39f341._0x4f0c14)]({},_0x9d26c0,{'link':_0x1ef7ca});if(_0x8d3337)_0x597f25=bridgeApplyArtwork(_0x597f25);return[_0x59557d(_0x39f341._0x94c68f)+_0x59557d(0x379),_0x59557d(_0x39f341._0x30a71f)+'ms'][_0x59557d(0x1f5)](function(_0x3a3c7f){var _0x5f5513=_0x59557d;if(!Array[_0x5f5513(_0x365d69._0x449b5e)](_0x9d26c0[_0x3a3c7f]))return;var _0x39657a=bridgeDetailPreference(_0x9d26c0[_0x3a3c7f],_0x8d3337);if(_0x39657a!==_0x9d26c0[_0x3a3c7f]){if(_0x597f25===_0x9d26c0)_0x597f25=Object[_0x5f5513(_0x365d69._0x440793)]({},_0x9d26c0);_0x597f25[_0x3a3c7f]=_0x39657a;}}),_0x597f25;}function bridgeSourceParams(_0x3cad9e,_0x52cb35){var _0x34a2ed={_0x5e1e5e:0x334,_0x455633:0x2d6,_0x5b5c7c:0x2fc,_0x58c994:0x343,_0x3406f0:0x35d,_0x2db422:0x308,_0x58a25a:0x369,_0x151e53:0x1f5,_0x5d285e:0x1ea,_0x3536b9:0x292,_0x368b9f:0x274,_0x1fdc11:0x365,_0x35fd37:0x24c,_0x5e1689:0x2ec,_0x1a1dd7:0x1f5},_0x476bb9={_0x3bf635:0x2c9,_0x20a620:0x35e,_0x33e7c7:0x33c,_0x3c9dc8:0x32a,_0x1c6c2a:0x1df,_0x24e0f1:0x299,_0xb7afef:0x285},_0x387a18={_0x58b299:0x20b},_0x598629={_0x4156fe:0x1e4,_0x3e7c55:0x1ed},_0x5d300b=_0x354bd9,_0x38d60b=Object[_0x5d300b(_0x34a2ed._0x5e1e5e)]({},_0x3cad9e||{});delete _0x38d60b[_0x5d300b(_0x34a2ed._0x455633)+_0x5d300b(_0x34a2ed._0x5b5c7c)],delete _0x38d60b[_0x5d300b(_0x34a2ed._0x58c994)+_0x5d300b(0x37f)+'e'],delete _0x38d60b[_0x5d300b(_0x34a2ed._0x3406f0)],delete _0x38d60b[_0x5d300b(_0x34a2ed._0x2db422)+_0x5d300b(_0x34a2ed._0x58a25a)],Object[_0x5d300b(0x36a)](_0x38d60b)[_0x5d300b(_0x34a2ed._0x151e53)](function(_0x2325e9){var _0x47e6b1=_0x5d300b;if(_0x2325e9[_0x47e6b1(0x23c)](_0x47e6b1(_0x598629._0x4156fe)+_0x47e6b1(_0x598629._0x3e7c55))===0xc4*-0xf+-0x1f30+0x2aac)delete _0x38d60b[_0x2325e9];});if(_0x52cb35&&typeof BRIDGE_SOURCE_FILTERS===_0x5d300b(_0x34a2ed._0x5d285e)){var _0x2898db=BRIDGE_SOURCE_FILTERS[bridgeText(_0x38d60b[_0x5d300b(_0x34a2ed._0x3536b9)])]||[],_0x11e9aa=_0x2898db[_0x5d300b(_0x34a2ed._0x368b9f)](function(_0x3c811d){var _0x180cd3=_0x5d300b;return _0x3c811d[_0x180cd3(0x20b)+'Id']===bridgeText(_0x38d60b[_0x180cd3(_0x387a18._0x58b299)+'Id']);});if(_0x11e9aa[_0x5d300b(0x2a3)]){var _0x32d9ca={};_0x11e9aa[_0x5d300b(_0x34a2ed._0x151e53)](function(_0x391a31){var _0x37e857=_0x5d300b,_0x2d2e77=_0x3cad9e[_0x391a31[_0x37e857(_0x476bb9._0x3bf635)]]==null?_0x391a31[_0x37e857(0x32a)][-0x1153+0x53*-0xd+0x158a]:bridgeText(_0x3cad9e[_0x391a31[_0x37e857(_0x476bb9._0x3bf635)]]);if(_0x2d2e77===''&&(_0x391a31[_0x37e857(0x33c)+'ue']||_0x391a31[_0x37e857(_0x476bb9._0x20a620)+'e']))_0x2d2e77=_0x391a31[_0x37e857(_0x476bb9._0x33e7c7)+'ue']||_0x391a31[_0x37e857(0x35e)+'e'];if(_0x391a31[_0x37e857(_0x476bb9._0x3c9dc8)][_0x37e857(0x23c)](_0x2d2e77)<-0x11*-0x167+0xaef*0x1+0x2*-0x1163)throw new Error(_0x37e857(_0x476bb9._0x1c6c2a)+_0x37e857(_0x476bb9._0x24e0f1));if(_0x2d2e77!==_0x391a31[_0x37e857(_0x476bb9._0x20a620)+'e'])_0x32d9ca[_0x391a31[_0x37e857(_0x476bb9._0xb7afef)]]=_0x2d2e77===_0x391a31[_0x37e857(0x33c)+'ue']?'':_0x2d2e77;}),_0x38d60b[_0x5d300b(_0x34a2ed._0x1fdc11)]=_0x32d9ca;}}return[_0x5d300b(_0x34a2ed._0x35fd37),_0x5d300b(_0x34a2ed._0x5e1689),'id'][_0x5d300b(_0x34a2ed._0x1a1dd7)](function(_0x239994){if(_0x38d60b[_0x239994])_0x38d60b[_0x239994]=bridgeRequestLink(_0x38d60b[_0x239994]);}),_0x38d60b;}function bridgeRequestLink(_0x199990){var _0x53a7ad={_0x5e474b:0x29c,_0x57b7fb:0x2a4,_0x58395f:0x29c,_0x429d21:0x28a},_0x496269=_0x354bd9,_0x299eef=bridgeLinkContext(_0x199990);if(!_0x299eef||!_0x299eef[_0x496269(_0x53a7ad._0x5e474b)]&&!_0x299eef[_0x496269(_0x53a7ad._0x57b7fb)+'ck'])return _0x199990;return delete _0x299eef[_0x496269(_0x53a7ad._0x58395f)],delete _0x299eef[_0x496269(_0x53a7ad._0x57b7fb)+'ck'],_0x496269(0x25d)+_0x496269(0x24d)+encodeURIComponent(JSON[_0x496269(_0x53a7ad._0x429d21)+'y'](_0x299eef));}function bridgeAddressParam(_0x84b3a3,_0x473eea){var _0x385c4a={_0x301bd2:0x25b,_0x2fccba:0x204,_0x33b29c:0x338,_0x48b8de:0x215,_0x584939:0x2a0},_0xbd86dc={_0x3af71b:0x2c9},_0x49e089=_0x354bd9,_0x261310=_0x84b3a3[_0x49e089(_0x385c4a._0x301bd2)+_0x49e089(_0x385c4a._0x2fccba)]||_0x84b3a3[_0x49e089(0x31e)]||{},_0x56fdad=Array[_0x49e089(_0x385c4a._0x33b29c)](_0x261310)?_0x261310[_0x49e089(_0x385c4a._0x48b8de)](function(_0x1c73ef){var _0x50b59=_0x49e089;return _0x1c73ef&&_0x1c73ef[_0x50b59(_0xbd86dc._0x3af71b)]===_0x473eea;}):null;return bridgeText(_0x84b3a3[_0x473eea]||(_0x56fdad?_0x56fdad[_0x49e089(_0x385c4a._0x584939)]:_0x261310[_0x473eea]));}function bridgeNetworkAddress(_0x22365f){var _0x27a0f6={_0x119334:0x2d1,_0x54d293:0x291,_0x3bd69a:0x289},_0x39b65a=_0x354bd9;if(!_0x22365f)return'';var _0x11aeee=bridgeServer(_0x22365f);if(_0x11aeee[_0x39b65a(0x2a3)]>0xf43*-0x2+0x20db+-0x7*-0x3d||!/^https?:\/\/(?:\[[0-9a-f:.]+\]|[^\s:/?#@\\\[\]]+)(?::\d{1,5})?(?:\/[^\s?#@\\]*)?$/i[_0x39b65a(_0x27a0f6._0x119334)](_0x11aeee))throw new Error(_0x39b65a(_0x27a0f6._0x54d293)+_0x39b65a(_0x27a0f6._0x3bd69a));return _0x11aeee;}function bridgeNetworkRoute(_0x596ba4,_0x1b6362){var _0x432b14={_0x1e0201:0x24c,_0x1fa8f7:0x2ec,_0x466cbe:0x2ee,_0x8ad332:0x215,_0x2b89cf:0x308,_0x589104:0x369,_0x958f8a:0x2a4,_0x4ce10e:0x35d},_0x4c4a1f={_0x51bd8d:0x35d},_0xacf164=_0x354bd9;_0x596ba4=_0x596ba4||{};var _0x280bea=bridgeLinkContext(_0x1b6362)||[_0x596ba4[_0xacf164(_0x432b14._0x1e0201)],_0x596ba4[_0xacf164(_0x432b14._0x1fa8f7)],_0x596ba4['id']][_0xacf164(_0x432b14._0x466cbe)](bridgeLinkContext)[_0xacf164(_0x432b14._0x8ad332)](function(_0x9639e9){var _0x12a4ce=_0xacf164;return _0x9639e9&&_0x9639e9[_0x12a4ce(_0x4c4a1f._0x51bd8d)];}),_0x120999=bridgeNetworkAddress(bridgeAddressParam(_0x596ba4,_0xacf164(0x35d))),_0x4ef592=bridgeNetworkAddress(bridgeAddressParam(_0x596ba4,_0xacf164(_0x432b14._0x2b89cf)+_0xacf164(_0x432b14._0x589104)));return!_0x120999&&!_0x4ef592&&_0x280bea?.[_0xacf164(_0x432b14._0x958f8a)+'ck']&&(_0x120999=bridgeNetworkAddress(bridgeText(_0x280bea[_0xacf164(_0x432b14._0x4ce10e)])),_0x4ef592=bridgeNetworkAddress(bridgeText(_0x280bea[_0xacf164(_0x432b14._0x958f8a)+'ck']))),{'server':_0x120999||_0x4ef592||bridgeServer(_0x280bea?.[_0xacf164(0x35d)]),'fallback':_0x120999&&_0x4ef592!==_0x120999?_0x4ef592:''};}function serverFromParams(_0xaf90df){var _0x438438={_0x50f5a6:0x35d},_0x1fc0c7=_0x354bd9;return bridgeNetworkRoute(_0xaf90df)[_0x1fc0c7(_0x438438._0x50f5a6)];}var BRIDGE_LAN_PROBE=null;function bridgeHttpStatus(_0x40ff04){var _0x2f1428={_0xbfd33b:0x1ef,_0x3d1240:0x2d0},_0x47c50c=_0x354bd9;return Number(_0x40ff04?.[_0x47c50c(_0x2f1428._0xbfd33b)+'de']||_0x40ff04?.[_0x47c50c(0x26d)]||(/^HTTP\s+(\d{3})\b/i[_0x47c50c(0x2fa)](bridgeText(_0x40ff04?.[_0x47c50c(_0x2f1428._0x3d1240)]))||[])[-0x1228+-0x1314+0x253d*0x1])||0x3*-0x1f5+-0x2*0xdbd+0x2159;}function bridgeLanAvailable(_0x1390fa){var _0x466ccd={_0x12964a:0x35d,_0x3e835b:0x283,_0x23f937:0x37e,_0x4fccb5:0x1f6,_0x1a0932:0x37e,_0x59b6a7:0x1f6},_0xb681ff={_0x28fa09:0x317,_0x118ad9:0x2c7,_0x1e3366:0x287,_0x138c04:0x2e9,_0x14ed48:0x26d,_0x32a3a0:0x2f1,_0x1e9f4a:0x276,_0x525d0e:0x36d,_0x5bda03:0x37d,_0x49ed57:0x256,_0x37b55f:0x37e},_0x3e0c20=_0x354bd9;if(BRIDGE_LAN_PROBE?.[_0x3e0c20(_0x466ccd._0x12964a)]===_0x1390fa&&BRIDGE_LAN_PROBE[_0x3e0c20(_0x466ccd._0x3e835b)]>Date[_0x3e0c20(_0x466ccd._0x23f937)]())return BRIDGE_LAN_PROBE[_0x3e0c20(_0x466ccd._0x4fccb5)];var _0x274459={'server':_0x1390fa,'expires':Date[_0x3e0c20(_0x466ccd._0x1a0932)]()+(-0x1313*0x1+0xee5+0x17b6)};return _0x274459[_0x3e0c20(_0x466ccd._0x4fccb5)]=(async function(){var _0x5669fa=_0x3e0c20;try{var _0x3bfb0d=await Widget[_0x5669fa(0x2f7)][_0x5669fa(_0xb681ff._0x28fa09)]({'url':_0x1390fa+(_0x5669fa(0x266)+_0x5669fa(_0xb681ff._0x118ad9)+_0x5669fa(_0xb681ff._0x1e3366)),'method':_0x5669fa(_0xb681ff._0x138c04),'timeout':0x3}),_0x520a63=Number(_0x3bfb0d?.[_0x5669fa(0x1ef)+'de']||_0x3bfb0d?.[_0x5669fa(_0xb681ff._0x14ed48)])||-0x3d*0x82+-0xfea+0x2fac;return[-0x1*0x2c2+0x1bb4+-0x1761,0xe*-0x192+-0x1cb7+-0x1*-0x3446,-0x2390+0x3*-0x677+-0xb*-0x526][_0x5669fa(0x256)](_0x520a63)||_0x520a63===0x239f+0x1c9*0x13+0x2a5*-0x1a&&typeof _0x3bfb0d?.[_0x5669fa(_0xb681ff._0x32a3a0)]?.[_0x5669fa(_0xb681ff._0x1e9f4a)+_0x5669fa(_0xb681ff._0x525d0e)]===_0x5669fa(_0xb681ff._0x5bda03);}catch(_0x45c48d){return[0x16f3+0x7cf*0x1+-0x9bb*0x3,-0x2b3*0x9+0x8f*-0x2b+0x31e3*0x1,0x2*0x8da+0x1c90+-0x3*0xedd][_0x5669fa(_0xb681ff._0x49ed57)](bridgeHttpStatus(_0x45c48d));}finally{_0x274459[_0x5669fa(0x283)]=Date[_0x5669fa(_0xb681ff._0x37b55f)]()+(0x2*-0xb33+-0x14e2+0x3ed0);}}()),BRIDGE_LAN_PROBE=_0x274459,_0x274459[_0x3e0c20(_0x466ccd._0x59b6a7)];}async function bridgeReachableServer(_0x48fc8d){var _0x2299dd={_0xc9f5bd:0x2ab,_0x3f1be1:0x2f7,_0x59e768:0x317,_0x2f2681:0x327,_0x23f021:0x35d,_0x51b028:0x35d,_0x6f448b:0x2ab},_0x595485=_0x354bd9;if(!_0x48fc8d[_0x595485(_0x2299dd._0xc9f5bd)]||typeof Widget[_0x595485(_0x2299dd._0x3f1be1)][_0x595485(_0x2299dd._0x59e768)]!==_0x595485(_0x2299dd._0x2f2681))return _0x48fc8d[_0x595485(_0x2299dd._0x23f021)];return await bridgeLanAvailable(_0x48fc8d[_0x595485(_0x2299dd._0x23f021)])?_0x48fc8d[_0x595485(_0x2299dd._0x51b028)]:_0x48fc8d[_0x595485(_0x2299dd._0x6f448b)];}function bridgeCarryNetwork(_0x2f9873,_0x5b3b3c){var _0x303d4e={_0x16147d:0x1ea,_0x3ee5c5:0x338,_0x459237:0x2ee,_0x1b993e:0x2e8,_0x105108:0x24c,_0x544e2e:0x35d,_0xc2c334:0x35d,_0x4f63b5:0x2a4,_0x3b0429:0x2ab,_0x413a0c:0x2a4,_0x32fdfd:0x334,_0x2f58ef:0x25d,_0x12476b:0x28a,_0x41fab0:0x21f,_0x187057:0x379,_0xc616bf:0x206,_0x496a4b:0x237,_0x165fe5:0x368,_0x4893fc:0x1f5},_0x3de9cc={_0xd7d564:0x338,_0x4dca11:0x334},_0x3e3f2a=_0x354bd9;if(!_0x2f9873||typeof _0x2f9873!==_0x3e3f2a(_0x303d4e._0x16147d))return _0x2f9873;if(Array[_0x3e3f2a(_0x303d4e._0x3ee5c5)](_0x2f9873)){var _0x303eb3=_0x2f9873[_0x3e3f2a(_0x303d4e._0x459237)](function(_0x2b5331){return bridgeCarryNetwork(_0x2b5331,_0x5b3b3c);});return _0x303eb3[_0x3e3f2a(_0x303d4e._0x1b993e)](function(_0x1fed93,_0x458825){return _0x1fed93!==_0x2f9873[_0x458825];})?_0x303eb3:_0x2f9873;}var _0x53b1f8=_0x2f9873,_0x2e559a=bridgeLinkContext(_0x2f9873[_0x3e3f2a(_0x303d4e._0x105108)]);if(_0x2e559a&&(_0x2e559a[_0x3e3f2a(_0x303d4e._0x544e2e)]!==_0x5b3b3c[_0x3e3f2a(_0x303d4e._0xc2c334)]||(_0x2e559a[_0x3e3f2a(_0x303d4e._0x4f63b5)+'ck']||'')!==_0x5b3b3c[_0x3e3f2a(_0x303d4e._0x3b0429)])){_0x2e559a[_0x3e3f2a(_0x303d4e._0x544e2e)]=_0x5b3b3c[_0x3e3f2a(_0x303d4e._0xc2c334)];if(_0x5b3b3c[_0x3e3f2a(_0x303d4e._0x3b0429)])_0x2e559a[_0x3e3f2a(_0x303d4e._0x4f63b5)+'ck']=_0x5b3b3c[_0x3e3f2a(_0x303d4e._0x3b0429)];else delete _0x2e559a[_0x3e3f2a(_0x303d4e._0x413a0c)+'ck'];_0x53b1f8=Object[_0x3e3f2a(_0x303d4e._0x32fdfd)]({},_0x2f9873,{'link':_0x3e3f2a(_0x303d4e._0x2f58ef)+_0x3e3f2a(0x24d)+encodeURIComponent(JSON[_0x3e3f2a(_0x303d4e._0x12476b)+'y'](_0x2e559a))});}return[_0x3e3f2a(_0x303d4e._0x41fab0)+_0x3e3f2a(_0x303d4e._0x187057),_0x3e3f2a(_0x303d4e._0xc616bf)+'ms',_0x3e3f2a(_0x303d4e._0x496a4b),_0x3e3f2a(_0x303d4e._0x165fe5)+_0x3e3f2a(_0x303d4e._0x187057)][_0x3e3f2a(_0x303d4e._0x4893fc)](function(_0x5a1d26){var _0xf30b53=_0x3e3f2a;if(!Array[_0xf30b53(_0x3de9cc._0xd7d564)](_0x2f9873[_0x5a1d26]))return;var _0x469f22=bridgeCarryNetwork(_0x2f9873[_0x5a1d26],_0x5b3b3c);if(_0x469f22===_0x2f9873[_0x5a1d26])return;if(_0x53b1f8===_0x2f9873)_0x53b1f8=Object[_0xf30b53(_0x3de9cc._0x4dca11)]({},_0x2f9873);_0x53b1f8[_0x5a1d26]=_0x469f22;}),_0x53b1f8;}function bridgeMediaResponse(_0x423631,_0x2ca511){var _0x56d03e={_0x2874c6:0x338,_0x4a8fa3:0x2ee,_0x1ebcc2:0x338,_0x5c183f:0x334},_0x3654ea={_0x1b5c5d:0x1ea,_0x29c158:0x328,_0x1cfad9:0x334,_0x4146cd:0x308,_0x5e3fcf:0x248},_0x517bea=_0x354bd9;function _0x2b5750(_0x492a65){var _0x4aa54e=_0x1c64;if(!_0x492a65||typeof _0x492a65!==_0x4aa54e(_0x3654ea._0x1b5c5d))return _0x492a65;var _0xe404e1=bridgeText(_0x492a65[_0x4aa54e(_0x3654ea._0x29c158)]),_0x3fee6f=/^\/bridge\/(?:(?:media|fw)\/play\/[A-Za-z0-9_-]{32}\?relativeMedia=1|media\/subtitle\/[A-Za-z0-9_-]{32}\/\d{1,5}\.(?:srt|vtt|ass|ssa))$/[_0x4aa54e(0x2d1)](_0xe404e1)?_0x2ca511+_0xe404e1:_0x492a65[_0x4aa54e(0x328)];if(Array[_0x4aa54e(0x338)](_0x492a65[_0x4aa54e(0x308)+_0x4aa54e(0x248)+'s']))return Object[_0x4aa54e(_0x3654ea._0x1cfad9)]({},_0x492a65,{'url':_0x3fee6f,'externalSubtitles':_0x492a65[_0x4aa54e(_0x3654ea._0x4146cd)+_0x4aa54e(_0x3654ea._0x5e3fcf)+'s'][_0x4aa54e(0x2ee)](_0x2b5750)});return _0x3fee6f===_0x492a65[_0x4aa54e(0x328)]?_0x492a65:Object[_0x4aa54e(0x334)]({},_0x492a65,{'url':_0x3fee6f});}if(Array[_0x517bea(_0x56d03e._0x2874c6)](_0x423631))return _0x423631[_0x517bea(_0x56d03e._0x4a8fa3)](_0x2b5750);return Array[_0x517bea(_0x56d03e._0x1ebcc2)](_0x423631?.[_0x517bea(0x244)])?Object[_0x517bea(_0x56d03e._0x5c183f)]({},_0x423631,{'rows':_0x423631[_0x517bea(0x244)][_0x517bea(_0x56d03e._0x4a8fa3)](_0x2b5750)}):_0x423631;}async function callBridge(_0x19d9d3,_0x157329,_0x5b174f){var _0x381e6a={_0x5b0113:0x2ab,_0x34f64c:0x35d,_0x4a7fde:0x23a,_0x392d35:0x2e2,_0x2e7c14:0x226,_0xc24f65:0x36e,_0x5b9915:0x2bf,_0x53dc78:0x2b1,_0x572c92:0x31f,_0x5a00a9:0x37e,_0xffff1f:0x28c,_0x1c4b62:0x2ab},_0x4fef4d=_0x354bd9,_0x3cf2f8=_0x19d9d3[_0x4fef4d(_0x381e6a._0x5b0113)]?await bridgeReachableServer(_0x19d9d3):_0x19d9d3[_0x4fef4d(_0x381e6a._0x34f64c)],_0x2582a2=_0x157329===_0x4fef4d(_0x381e6a._0x4a7fde)||_0x157329===_0x4fef4d(_0x381e6a._0x392d35)+'s';if(_0x2582a2)_0x5b174f=Object[_0x4fef4d(0x334)]({},_0x5b174f,{'relativeMediaUrls':!![]});var _0x2bf23f;try{_0x2bf23f=await bridgePost(_0x3cf2f8,_0x157329,_0x5b174f);}catch(_0x5914e2){if(!_0x19d9d3[_0x4fef4d(_0x381e6a._0x5b0113)]||_0x3cf2f8!==_0x19d9d3[_0x4fef4d(0x35d)]||bridgeHttpStatus(_0x5914e2)||_0x5914e2?.[_0x4fef4d(0x2bf)]===_0x4fef4d(_0x381e6a._0x2e7c14)+_0x4fef4d(0x202)+_0x4fef4d(_0x381e6a._0xc24f65)+'E'||_0x5914e2?.[_0x4fef4d(_0x381e6a._0x5b9915)]===_0x4fef4d(_0x381e6a._0x53dc78)+_0x4fef4d(_0x381e6a._0x572c92)+_0x4fef4d(0x337))throw _0x5914e2;BRIDGE_LAN_PROBE={'server':_0x3cf2f8,'expires':Date[_0x4fef4d(_0x381e6a._0x5a00a9)]()+(0x1276+0x1fad+-0x1e9b),'promise':Promise[_0x4fef4d(_0x381e6a._0xffff1f)](![])},_0x3cf2f8=_0x19d9d3[_0x4fef4d(_0x381e6a._0x1c4b62)],_0x2bf23f=await bridgePost(_0x3cf2f8,_0x157329,_0x5b174f);}return _0x2582a2?bridgeMediaResponse(_0x2bf23f,_0x3cf2f8):bridgeCarryNetwork(_0x2bf23f,_0x19d9d3);}async function bridgePost(_0x331767,_0x243760,_0x3cba90){var _0x204139={_0x4aeffb:0x219,_0x134697:0x23a,_0x3b5139:0x267,_0x4bfc42:0x267,_0x4fe2b0:0x1fd,_0x51ee5d:0x370,_0x559883:0x2f7,_0x45bcf2:0x327,_0x482636:0x32c,_0x146d58:0x317,_0x175989:0x1f3,_0x242a5a:0x334,_0x1857c7:0x267,_0x2cbdad:0x2e3,_0x59e367:0x2d1,_0x4b3e38:0x2d0,_0x3cbf0b:0x334,_0x51f697:0x255,_0x2075a8:0x279,_0xc2ed20:0x226,_0x364985:0x2f1,_0xcc2df:0x26d,_0x598c01:0x326,_0x1aa8fa:0x252,_0x3752a7:0x334,_0x3e9d76:0x202,_0x1beac1:0x36e,_0x140fe3:0x1ef,_0x37c405:0x1ea,_0x3bdb3c:0x338,_0x152415:0x2db,_0x4f122b:0x334,_0x400034:0x291,_0x3b8ead:0x2b1,_0x1d9e6c:0x31f,_0x5007ba:0x337},_0x3dc76c=_0x354bd9,_0x32f913=bridgeServer(_0x331767)+(_0x3dc76c(0x266)+_0x3dc76c(_0x204139._0x4aeffb))+_0x243760,_0x302451=_0x243760===_0x3dc76c(_0x204139._0x134697)&&_0x3cba90&&_0x3cba90[_0x3dc76c(_0x204139._0x3b5139)]&&Number[_0x3dc76c(0x358)](_0x3cba90[_0x3dc76c(_0x204139._0x4bfc42)][_0x3dc76c(0x2d8)+_0x3dc76c(_0x204139._0x4fe2b0)+_0x3dc76c(_0x204139._0x51ee5d)],-0x9c8+-0x1*0x84d+-0x1*-0x121f),_0xf6acb7;try{if(_0x302451>-0x1aac+-0x5*0x522+0x3468&&typeof Widget[_0x3dc76c(_0x204139._0x559883)][_0x3dc76c(0x317)]===_0x3dc76c(_0x204139._0x45bcf2))_0x302451=Math[_0x3dc76c(_0x204139._0x482636)](-0x3af*-0x5+-0x5bc*0x4+0x4ab*0x1,_0x302451),_0xf6acb7=await Widget[_0x3dc76c(0x2f7)][_0x3dc76c(_0x204139._0x146d58)]({'url':_0x32f913,'method':_0x3dc76c(_0x204139._0x175989),'timeout':_0x302451+(-0x1619+0x1*-0x9+-0x1624*-0x1),'data':Object[_0x3dc76c(_0x204139._0x242a5a)]({},_0x3cba90,{'params':Object[_0x3dc76c(_0x204139._0x242a5a)]({},_0x3cba90[_0x3dc76c(_0x204139._0x1857c7)],{'indexTimeoutSeconds':String(_0x302451)})})});else _0xf6acb7=await Widget[_0x3dc76c(_0x204139._0x559883)][_0x3dc76c(_0x204139._0x2cbdad)](_0x32f913,_0x3cba90||{});}catch(_0x3493eb){if(_0x243760===_0x3dc76c(_0x204139._0x134697)&&/^HTTP\s+504\b/i[_0x3dc76c(_0x204139._0x59e367)](bridgeText(_0x3493eb&&_0x3493eb[_0x3dc76c(_0x204139._0x4b3e38)])))throw Object[_0x3dc76c(_0x204139._0x3cbf0b)](new Error(_0x3dc76c(_0x204139._0x51f697)+_0x3dc76c(_0x204139._0x2075a8)),{'code':_0x3dc76c(_0x204139._0xc2ed20)+_0x3dc76c(0x202)+_0x3dc76c(0x36e)+'E'});throw _0x3493eb;}var _0x135073=_0xf6acb7?_0xf6acb7[_0x3dc76c(_0x204139._0x364985)]:null;if(_0x243760===_0x3dc76c(0x23a)&&_0xf6acb7&&Number(_0xf6acb7[_0x3dc76c(0x1ef)+'de']||_0xf6acb7[_0x3dc76c(_0x204139._0xcc2df)])===-0x1*0x21a+-0x2*-0x10e7+-0x1*0x1dbc&&_0x135073&&_0x135073[_0x3dc76c(0x2db)]===_0x3dc76c(0x23a)+_0x3dc76c(_0x204139._0x598c01)+_0x3dc76c(_0x204139._0x1aa8fa)+'e')throw Object[_0x3dc76c(_0x204139._0x3752a7)](new Error(_0x3dc76c(_0x204139._0x51f697)+_0x3dc76c(_0x204139._0x2075a8)),{'code':_0x3dc76c(_0x204139._0xc2ed20)+_0x3dc76c(_0x204139._0x3e9d76)+_0x3dc76c(_0x204139._0x1beac1)+'E'});if(!_0xf6acb7||Number(_0xf6acb7[_0x3dc76c(_0x204139._0x140fe3)+'de']||_0xf6acb7[_0x3dc76c(0x26d)])>=-0xfc7+-0x100d+-0x2164*-0x1||_0x135073&&typeof _0x135073===_0x3dc76c(_0x204139._0x37c405)&&!Array[_0x3dc76c(_0x204139._0x3bdb3c)](_0x135073)&&_0x135073[_0x3dc76c(_0x204139._0x152415)])throw Object[_0x3dc76c(_0x204139._0x4f122b)](new Error(_0x3dc76c(_0x204139._0x400034)+_0x3dc76c(0x232)+_0x3dc76c(0x321)),{'code':_0x3dc76c(_0x204139._0x3b8ead)+_0x3dc76c(_0x204139._0x1d9e6c)+_0x3dc76c(_0x204139._0x5007ba)});return _0x135073;}var BRIDGE_TMDB_CACHE=Object[_0x354bd9(0x21e)](null),BRIDGE_TMDB_CACHE_ORDER=[],BRIDGE_TMDB_PENDING=Object[_0x354bd9(0x21e)](null),BRIDGE_TMDB_RETRY_AT=-0x1143*0x1+0x2b7+0xe8c,BRIDGE_TMDB_WAIT_MS=-0x1f*-0x11f+-0xde0+0xb1d*-0x1,BRIDGE_TMDB_NATIVE_WAIT_MS=-0x3cac+0x317*0xb+0x39ef,BRIDGE_TMDB_NATIVE_REQUEST_LIMIT=-0x1165+0x1ec2+0xcdd*-0x1,BRIDGE_TMDB_ARTWORK=Object[_0x354bd9(0x21e)](null),BRIDGE_TMDB_SHARED_LOAD=null,BRIDGE_TMDB_SHARED_WRITE=null,BRIDGE_TMDB_SHARED_DIRTY=![],BRIDGE_TMDB_SHARED_NAMESPACE=_0x354bd9(0x2a1)+_0x354bd9(0x1e9)+_0x354bd9(0x331),BRIDGE_TMDB_NATIVE_CACHE=Object[_0x354bd9(0x21e)](null),BRIDGE_TMDB_NATIVE_ACTIVE=-0x7df+0x1a*0x7+-0x3*-0x263;function bridgeTmdbSharedKey(){return bridgePreferenceScope(DEFAULT_SERVER);}function bridgeValidTmdbResponse(_0x1d3749,_0x4bdc15){var _0xbfea3f={_0x1a8be5:0x1ea,_0x2f1610:0x338,_0x1b818a:0x35b,_0xcb0df1:0x2d1,_0x1fe53a:0x338,_0x2c9bd1:0x222,_0x340d41:0x262},_0x4a5b2e=_0x354bd9;if(!_0x4bdc15||typeof _0x4bdc15!==_0x4a5b2e(_0xbfea3f._0x1a8be5)||Array[_0x4a5b2e(_0xbfea3f._0x2f1610)](_0x4bdc15)||_0x4bdc15[_0x4a5b2e(_0xbfea3f._0x1b818a)]===![])return![];if(/^find\/tt\d{7,10}$/[_0x4a5b2e(_0xbfea3f._0xcb0df1)](_0x1d3749))return Array[_0x4a5b2e(_0xbfea3f._0x1fe53a)](_0x4bdc15[_0x4a5b2e(_0xbfea3f._0x2c9bd1)+_0x4a5b2e(0x30f)])&&Array[_0x4a5b2e(_0xbfea3f._0x1fe53a)](_0x4bdc15[_0x4a5b2e(_0xbfea3f._0x340d41)+'ts']);return Array[_0x4a5b2e(_0xbfea3f._0x1fe53a)](_0x4bdc15[_0x4a5b2e(0x297)])||Number(_0x4bdc15['id'])>-0x10ab*0x1+0x1d13+0xc68*-0x1;}function bridgeRestoreTmdbShared(_0x454300){var _0x488d38={_0x31de96:0x340,_0x51127a:0x1f4,_0x5cdef1:0x264,_0x32b3b1:0x1fc,_0x59758e:0x2c8,_0x3e4e1c:0x2bb,_0x42bda0:0x381,_0x7183e8:0x1f5,_0x46cfd1:0x36a,_0x5d295c:0x2bb,_0x532c07:0x338,_0x4599c0:0x200,_0x302932:0x33a,_0x59e031:0x200,_0xf90bd2:0x33a,_0x598e32:0x1f5},_0x206d15={_0x1a99f0:0x285,_0x4cac0a:0x2bc,_0x1ae8c3:0x2a3,_0x2abd36:0x36a,_0x18b434:0x285,_0x4b4a4f:0x272},_0x34d7f4={_0x3d22f5:0x2a3,_0x25f571:0x2bc},_0x59c86b={_0x26b6f5:0x285,_0x4c72d1:0x340,_0x5af547:0x2a3,_0x1533e8:0x340,_0x59285a:0x37e,_0x179d6c:0x1f4,_0x9f53cd:0x285,_0x542208:0x2bc,_0x4e60e7:0x338,_0x32322b:0x2a3,_0x2406a2:0x353},_0x58f880={_0x4756fb:0x2bc},_0x206fb2=_0x354bd9;try{if(typeof _0x454300===_0x206fb2(_0x488d38._0x31de96)){if(_0x454300[_0x206fb2(0x2a3)]>(-0xedb*0x2+0xa1*0x21+0x1*0xbf5)*(0x2f6*-0x5+0x149f+-0x1d1))return;_0x454300=JSON[_0x206fb2(_0x488d38._0x51127a)](_0x454300);}if(!_0x454300||_0x454300[_0x206fb2(_0x488d38._0x5cdef1)]!==-0x16af+-0x18a4+0xd*0x3a4&&_0x454300[_0x206fb2(_0x488d38._0x5cdef1)]!==-0x1*-0x15c1+-0x1a17*-0x1+-0x9d*0x4e||_0x454300[_0x206fb2(_0x488d38._0x32b3b1)]!==bridgeTmdbSharedKey()||!Array[_0x206fb2(0x338)](_0x454300[_0x206fb2(_0x488d38._0x59758e)]))return;var _0x2d6d26=BRIDGE_TMDB_CACHE_ORDER[_0x206fb2(_0x488d38._0x3e4e1c)](function(_0x14c0a8,_0x36bac6){var _0x328f6a=_0x206fb2;return _0x14c0a8+BRIDGE_TMDB_CACHE[_0x36bac6][_0x328f6a(_0x58f880._0x4756fb)][_0x328f6a(0x2a3)];},-0x1c5e+0x176+0x1ae8);_0x454300[_0x206fb2(_0x488d38._0x59758e)][_0x206fb2(_0x488d38._0x42bda0)](-(-0x941*-0x1+0xadf+-0x28*0x80))[_0x206fb2(_0x488d38._0x7183e8)](function(_0x429291){var _0x12139e=_0x206fb2;try{if(!_0x429291||typeof _0x429291[_0x12139e(_0x59c86b._0x26b6f5)]!==_0x12139e(_0x59c86b._0x4c72d1)||_0x429291[_0x12139e(0x285)][_0x12139e(_0x59c86b._0x5af547)]>0xa13+-0x174e+0x113b||typeof _0x429291[_0x12139e(0x2bc)]!==_0x12139e(_0x59c86b._0x1533e8)||_0x429291[_0x12139e(0x2bc)][_0x12139e(_0x59c86b._0x5af547)]>(0x2659*-0x1+-0xe2e*0x1+0xc1*0x47)*(-0xa7f+-0x1b3a+0x29b9)||!(_0x429291[_0x12139e(0x272)+'t']>Date[_0x12139e(_0x59c86b._0x59285a)]())||_0x429291[_0x12139e(0x272)+'t']>Date[_0x12139e(_0x59c86b._0x59285a)]()+(0x8b24d*-0x1+-0x75e97+0x420f4*0x5))return;var _0x52f70b=JSON[_0x12139e(_0x59c86b._0x179d6c)](_0x429291[_0x12139e(_0x59c86b._0x9f53cd)]),_0x29ab04=JSON[_0x12139e(_0x59c86b._0x179d6c)](_0x429291[_0x12139e(_0x59c86b._0x542208)]);if(!Array[_0x12139e(_0x59c86b._0x4e60e7)](_0x52f70b)||typeof _0x52f70b[0x5*0x7be+0x720*-0x4+-0xa36]!==_0x12139e(0x340)||!/^(?:search\/(?:movie|tv)|find\/tt\d{7,10}|(?:movie|tv)\/[1-9]\d*(?:\/season\/\d+)?|discover\/(?:movie|tv)|person\/[1-9]\d*\/combined_credits)$/[_0x12139e(0x2d1)](_0x52f70b[0xc0+0x1c69+-0x1d29*0x1])||!bridgeValidTmdbResponse(_0x52f70b[-0x12e+0x424+-0x2f6],_0x29ab04))return;_0x2d6d26+=_0x429291[_0x12139e(0x2bc)][_0x12139e(_0x59c86b._0x5af547)];if(_0x2d6d26>(-0x7f7*-0x2+0x6*0x37d+-0x22dc)*(0x2492+0x4a*0x1f+-0x531*0x8)||BRIDGE_TMDB_CACHE[_0x429291[_0x12139e(0x285)]]||BRIDGE_TMDB_CACHE_ORDER[_0x12139e(_0x59c86b._0x32322b)]>=-0xdfd*-0x2+-0x9a7+-0x611*0x3)return;BRIDGE_TMDB_CACHE[_0x429291[_0x12139e(0x285)]]={'json':_0x429291[_0x12139e(_0x59c86b._0x542208)],'expiresAt':_0x429291[_0x12139e(0x272)+'t']},BRIDGE_TMDB_CACHE_ORDER[_0x12139e(_0x59c86b._0x2406a2)](_0x429291[_0x12139e(_0x59c86b._0x26b6f5)]);}catch(_0x1d2269){}});var _0x2533e9=Object[_0x206fb2(_0x488d38._0x46cfd1)](BRIDGE_TMDB_NATIVE_CACHE)[_0x206fb2(_0x488d38._0x5d295c)](function(_0x175a0c,_0x168ee4){var _0x4472df=_0x206fb2;return _0x175a0c+_0x168ee4[_0x4472df(_0x34d7f4._0x3d22f5)]+BRIDGE_TMDB_NATIVE_CACHE[_0x168ee4][_0x4472df(_0x34d7f4._0x25f571)][_0x4472df(0x2a3)];},0x7e3+-0x6d*0x33+0xb1*0x14);(Array[_0x206fb2(_0x488d38._0x532c07)](_0x454300[_0x206fb2(_0x488d38._0x4599c0)+_0x206fb2(_0x488d38._0x302932)])?_0x454300[_0x206fb2(_0x488d38._0x59e031)+_0x206fb2(_0x488d38._0xf90bd2)]:[])[_0x206fb2(_0x488d38._0x42bda0)](-(-0x1*0x14cf+-0x1d5d+0x32ac))[_0x206fb2(_0x488d38._0x598e32)](function(_0xea9c77){var _0x3d8998=_0x206fb2;if(!bridgeValidNativeEntry(_0xea9c77)||BRIDGE_TMDB_NATIVE_CACHE[_0xea9c77[_0x3d8998(_0x206d15._0x1a99f0)]])return;_0x2533e9+=_0xea9c77[_0x3d8998(_0x206d15._0x1a99f0)][_0x3d8998(0x2a3)]+_0xea9c77[_0x3d8998(_0x206d15._0x4cac0a)][_0x3d8998(_0x206d15._0x1ae8c3)],_0x2533e9<=(0x39d+0x1*0x1012+-0x1*0x132f)*(-0x1*0xb4c+-0x1fe4+0x970*0x5)&&Object[_0x3d8998(_0x206d15._0x2abd36)](BRIDGE_TMDB_NATIVE_CACHE)[_0x3d8998(0x2a3)]<0x1cae*-0x1+0x21fd+0x4cf*-0x1&&(BRIDGE_TMDB_NATIVE_CACHE[_0xea9c77[_0x3d8998(_0x206d15._0x18b434)]]={'json':_0xea9c77[_0x3d8998(_0x206d15._0x4cac0a)],'expiresAt':_0xea9c77[_0x3d8998(_0x206d15._0x4b4a4f)+'t']});});}catch(_0x18f65d){}}async function bridgeLoadTmdbShared(){var _0x44c6b8={_0x5cf43e:0x1f0,_0xd26d0f:0x1f0,_0x16430d:0x2b2,_0x365239:0x216,_0x996da4:0x2b2,_0xc9a62f:0x349,_0x13ff2a:0x1e6,_0x2d28aa:0x23b,_0x21fd94:0x284};if(BRIDGE_TMDB_SHARED_LOAD)return BRIDGE_TMDB_SHARED_LOAD;return BRIDGE_TMDB_SHARED_LOAD=(async function(){var _0x2db897=_0x1c64;if(!Widget[_0x2db897(_0x44c6b8._0x5cf43e)+_0x2db897(0x216)]||typeof Widget[_0x2db897(_0x44c6b8._0xd26d0f)+_0x2db897(0x216)][_0x2db897(_0x44c6b8._0x16430d)]!==_0x2db897(0x327)||!bridgeTmdbSharedKey())return;var _0xbd3504;try{var _0x16fab2=Widget[_0x2db897(_0x44c6b8._0x5cf43e)+_0x2db897(_0x44c6b8._0x365239)][_0x2db897(_0x44c6b8._0x996da4)](BRIDGE_TMDB_SHARED_NAMESPACE,_0x2db897(_0x44c6b8._0xc9a62f)+'s');if(_0x16fab2&&typeof _0x16fab2[_0x2db897(_0x44c6b8._0x13ff2a)]===_0x2db897(0x327)){if(!bridgeHasTimers()){Promise[_0x2db897(0x28c)](_0x16fab2)[_0x2db897(0x1e6)](bridgeRestoreTmdbShared)[_0x2db897(_0x44c6b8._0x2d28aa)](function(){});return;}_0x16fab2=await Promise[_0x2db897(_0x44c6b8._0x21fd94)]([_0x16fab2,new Promise(function(_0xb10b30){_0xbd3504=setTimeout(function(){_0xb10b30(null);},0x2*-0x201+-0xf*0x12f+-0x1*-0x1627);})]);}bridgeRestoreTmdbShared(_0x16fab2);}catch(_0x1a45f8){}finally{if(_0xbd3504!==undefined)clearTimeout(_0xbd3504);}}()),BRIDGE_TMDB_SHARED_LOAD;}function bridgePersistTmdbShared(){var _0x3c879d={_0x1b7687:0x1f0,_0x2adeec:0x327,_0x4e8404:0x28c,_0x178258:0x23b,_0x2f0057:0x1e6},_0x10f956={_0xf7602d:0x2ee,_0x440b36:0x36a,_0x723793:0x28a,_0x1ffb70:0x2a3,_0xdb90a1:0x2a3,_0x19512a:0x2a3,_0x4fdbed:0x273,_0x45f6f7:0x216},_0x7ed01d=_0x354bd9;if(!Widget[_0x7ed01d(_0x3c879d._0x1b7687)+_0x7ed01d(0x216)]||typeof Widget[_0x7ed01d(_0x3c879d._0x1b7687)+_0x7ed01d(0x216)][_0x7ed01d(0x2eb)]!==_0x7ed01d(_0x3c879d._0x2adeec)||!bridgeTmdbSharedKey())return;BRIDGE_TMDB_SHARED_DIRTY=!![];if(BRIDGE_TMDB_SHARED_WRITE||BRIDGE_TMDB_NATIVE_ACTIVE)return;BRIDGE_TMDB_SHARED_WRITE=Promise[_0x7ed01d(_0x3c879d._0x4e8404)]()[_0x7ed01d(0x1e6)](function(){var _0x5aebe5={_0xd6a6b:0x2a3,_0x2b6142:0x272,_0x4b9560:0x37e},_0x1aa9ad=_0x7ed01d;BRIDGE_TMDB_SHARED_DIRTY=![];var _0x31d7cf=BRIDGE_TMDB_CACHE_ORDER[_0x1aa9ad(0x274)](function(_0x4544da){var _0x2db113=_0x1aa9ad;return _0x4544da[_0x2db113(_0x5aebe5._0xd6a6b)]<=-0xa0a+0x322*-0x1+0x112c&&BRIDGE_TMDB_CACHE[_0x4544da]&&BRIDGE_TMDB_CACHE[_0x4544da][_0x2db113(_0x5aebe5._0x2b6142)+'t']>Date[_0x2db113(_0x5aebe5._0x4b9560)]();})[_0x1aa9ad(_0x10f956._0xf7602d)](function(_0x24243a){var _0x374e87=_0x1aa9ad;return Object[_0x374e87(0x334)]({'key':_0x24243a},BRIDGE_TMDB_CACHE[_0x24243a]);}),_0xf7b2c4=Object[_0x1aa9ad(_0x10f956._0x440b36)](BRIDGE_TMDB_NATIVE_CACHE)[_0x1aa9ad(_0x10f956._0xf7602d)](function(_0x464218){var _0x5cd634=_0x1aa9ad;return Object[_0x5cd634(0x334)]({'key':_0x464218},BRIDGE_TMDB_NATIVE_CACHE[_0x464218]);})[_0x1aa9ad(0x274)](bridgeValidNativeEntry),_0x3b3377={'version':0x2,'scope':bridgeTmdbSharedKey(),'entries':_0x31d7cf,'nativeEntries':_0xf7b2c4};while(JSON[_0x1aa9ad(_0x10f956._0x723793)+'y'](_0x3b3377)[_0x1aa9ad(_0x10f956._0x1ffb70)]>(0xfad*0x1+0x5d6+-0x7*0x2a5)*(0x2080*0x1+0x409*0x9+0x159b*-0x3)&&(_0x31d7cf[_0x1aa9ad(_0x10f956._0x1ffb70)]||_0xf7b2c4[_0x1aa9ad(_0x10f956._0xdb90a1)])){if(_0x31d7cf[_0x1aa9ad(_0x10f956._0x19512a)])_0x31d7cf[_0x1aa9ad(_0x10f956._0x4fdbed)]();else _0xf7b2c4[_0x1aa9ad(_0x10f956._0x4fdbed)]();}return Widget[_0x1aa9ad(0x1f0)+_0x1aa9ad(_0x10f956._0x45f6f7)][_0x1aa9ad(0x2eb)](BRIDGE_TMDB_SHARED_NAMESPACE,_0x1aa9ad(0x349)+'s',_0x3b3377);})[_0x7ed01d(_0x3c879d._0x178258)](function(){})[_0x7ed01d(_0x3c879d._0x2f0057)](function(){BRIDGE_TMDB_SHARED_WRITE=null;if(BRIDGE_TMDB_SHARED_DIRTY)bridgePersistTmdbShared();});}function bridgeArtworkKey(_0x57eb7a){var _0x31f303={_0x2fc585:0x28a,_0xfbb619:0x2a6,_0x4fbb46:0x372,_0x31399c:0x250},_0x1fbed9=_0x354bd9,_0x427a8a=JSON[_0x1fbed9(_0x31f303._0x2fc585)+'y']([_0x57eb7a['id'],_0x57eb7a[_0x1fbed9(_0x31f303._0xfbb619)],_0x57eb7a[_0x1fbed9(_0x31f303._0x4fbb46)+'e'],_0x57eb7a[_0x1fbed9(0x2fb)+_0x1fbed9(_0x31f303._0x31399c)]]);return _0x57eb7a['id']&&_0x427a8a[_0x1fbed9(0x2a3)]<=0x174c+0x1dc6+0x9*-0x502?_0x427a8a:'';}function bridgeSaveArtwork(_0x1391e9,_0x32e78f){var _0xafde64={_0x4aba51:0x20f,_0x474114:0x30b,_0x3d79ce:0x22d,_0xde9ecc:0x366,_0x10fc2e:0x24f,_0x3db561:0x23e,_0x734e0:0x2a3,_0x3a26fb:0x36a,_0x1a192f:0x1f5,_0x1dcb57:0x37e},_0x3a302d={_0x5a4903:0x37e},_0x12a210={_0x19ea1b:0x318,_0x4cdefd:0x2ba,_0x1037bd:0x350,_0x48660e:0x347},_0x2063db=_0x354bd9,_0x1dc7cf=bridgeArtworkKey(_0x1391e9);if(!_0x1dc7cf)return;var _0x2601c2={};[_0x2063db(_0xafde64._0x4aba51)+'th',_0x2063db(_0xafde64._0x474114)+_0x2063db(_0xafde64._0x3d79ce),_0x2063db(_0xafde64._0xde9ecc)+_0x2063db(_0xafde64._0x10fc2e),_0x2063db(_0xafde64._0x3db561)][_0x2063db(0x1f5)](function(_0x788752){var _0x55774d=_0x2063db,_0x3a5e6d=bridgeText(_0x32e78f[_0x788752]);if(_0x3a5e6d[_0x55774d(0x23c)](_0x55774d(_0x12a210._0x19ea1b)+_0x55774d(_0x12a210._0x4cdefd)+_0x55774d(_0x12a210._0x1037bd)+_0x55774d(_0x12a210._0x48660e))===0x1*-0x1f77+-0x5*0x2ef+0x2e22&&_0x3a5e6d[_0x55774d(0x2a3)]<=-0x23ae+0x16*0x197+-0x25a*-0x2)_0x2601c2[_0x788752]=_0x3a5e6d;});if(!Object[_0x2063db(0x36a)](_0x2601c2)[_0x2063db(_0xafde64._0x734e0)])return;Object[_0x2063db(_0xafde64._0x3a26fb)](BRIDGE_TMDB_ARTWORK)[_0x2063db(_0xafde64._0x1a192f)](function(_0xa31a14){var _0x57d23f=_0x2063db;if(_0xa31a14===_0x1dc7cf||BRIDGE_TMDB_ARTWORK[_0xa31a14][_0x57d23f(0x272)+'t']<=Date[_0x57d23f(_0x3a302d._0x5a4903)]())delete BRIDGE_TMDB_ARTWORK[_0xa31a14];}),BRIDGE_TMDB_ARTWORK[_0x1dc7cf]={'fields':_0x2601c2,'expiresAt':Date[_0x2063db(_0xafde64._0x1dcb57)]()+(0x79b51+0x29*-0x2525+0x2eb7c)};while(Object[_0x2063db(0x36a)](BRIDGE_TMDB_ARTWORK)[_0x2063db(_0xafde64._0x734e0)]>0x4bf+0x8f*0x17+-0x1178)delete BRIDGE_TMDB_ARTWORK[Object[_0x2063db(0x36a)](BRIDGE_TMDB_ARTWORK)[0x1c93+-0x44f+0x611*-0x4]];}function bridgeApplyArtwork(_0x4cacc7){var _0x41735e={_0x57bd71:0x272,_0x54b095:0x249},_0x4a5fc6=_0x354bd9,_0x23e68e=bridgeArtworkKey(_0x4cacc7),_0x5caac9=BRIDGE_TMDB_ARTWORK[_0x23e68e];if(!_0x5caac9)return _0x4cacc7;if(_0x5caac9[_0x4a5fc6(_0x41735e._0x57bd71)+'t']<=Date[_0x4a5fc6(0x37e)]())return delete BRIDGE_TMDB_ARTWORK[_0x23e68e],_0x4cacc7;return Object[_0x4a5fc6(0x334)]({},_0x4cacc7,_0x5caac9[_0x4a5fc6(_0x41735e._0x54b095)]);}function bridgeHasTmdb(){var _0x1d8399={_0x4a4665:0x348,_0x32f6e3:0x2b2,_0x54565e:0x327},_0x55167a=_0x354bd9;return!!(Widget[_0x55167a(0x348)]&&typeof Widget[_0x55167a(_0x1d8399._0x4a4665)][_0x55167a(_0x1d8399._0x32f6e3)]===_0x55167a(_0x1d8399._0x54565e));}function bridgeHasTimers(){var _0x3b826a={_0xf90365:0x327},_0x5195f1=_0x354bd9;return typeof setTimeout===_0x5195f1(_0x3b826a._0xf90365)&&typeof clearTimeout===_0x5195f1(0x327);}function bridgeTmdbLog(_0x460751,_0xf475d7){var _0x21cd72={_0x7eeebf:0x27e,_0x551a7f:0x327,_0x279b67:0x26c,_0x4695c5:0x20a,_0x5af54e:0x28a},_0x1527cf=_0x354bd9;try{typeof console!==_0x1527cf(0x301)+'d'&&typeof console[_0x1527cf(_0x21cd72._0x7eeebf)]===_0x1527cf(_0x21cd72._0x551a7f)&&console[_0x1527cf(_0x21cd72._0x7eeebf)](_0x1527cf(_0x21cd72._0x279b67)+_0x1527cf(_0x21cd72._0x4695c5)+'口\x20'+_0x460751+'\x20'+JSON[_0x1527cf(_0x21cd72._0x5af54e)+'y'](_0xf475d7));}catch(_0x4b3e4a){}}function _0xb106(){var _0x46c811=['vodId','toLowerC','NFKC','verified','播放器暂未提供\x20','zh,en,nu','filters','backdrop','img.yout','relatedI','Server','keys','parts','listModu','ady','NCOMPLET','类型不一致','nds','finally','mediaTyp','descript','季数或年份未确认','teger','hasOwnPr','trailers','poster_p','tems','http://','type','list','boolean','now','urceScop','mode','slice','查询失败','分类筛选已更新，','people','RY_FAILE','acceptsL','默认线路','sourceFi','language','then','请先开启\x20TMD','Paths','.tmdb-pu','object','find/','season_n','lter_','needsAli','statusCo','sharedCa','lastInde','到上限','POST','parse','forEach','promise','ear','ath','搜索无结果','EOUT','匹配结束','scope','eoutSeco','www.yout','images,c','nativeEn','ype','_INDEX_I','TMDB_QUE','rams','名称或别名未确认','childIte','TMDB_TIM','vi/','isFinite','y]\x20TMDB入','category','operty','详情后重试','btitle/','posterPa','air_date','eligible','premiere','sort','all','find','che','season','详情格式无效','fw/','资料查询繁忙，请','search','LDOWN','contentT','create','episodeI','row','tail','movie_re','_title','airDate','y]\x20TMDB\x20','RESOURCE','failedCo','\x20·\x20','umber','matchAll','TMDB_BUD','watch?v=','ster','资料编号相互冲突','deadline','timeoutC',':tmdb-pr','\x20请求失败，请稍','YouTube','isSafeIn','videos','/p/origi','tracks','Date','video','resource','catch','indexOf','tvbox-li','coverUrl','Key','ount','Count','replace','筛选列表加载失败','rows','episodes','分类请求失败，请','/season/','Subtitle','fields','keyword','资料查询暂不可用','link','en:','1711098XhkaHl','Path','ate','discover','ncomplet','from','join','资源匹配尚未完成','includes','rectory','vod','e_titles','isLive','globalPa','28415691zPggFX','catpawop',':v1','episode','imdbId','reason','tv_resul','Imdb','version','crew','/bridge/','params','cachedCo','flatMap','VAILABLE','B\x20详情补全','[MorePla','status','资料列表无效，请','match','稍后重试','d_credit','expiresA','shift','filter','eCount','widgetRe','8esaJiK','every','，请稍后重试','本页资料查询已达','concat','/combine','_name','log','详情请求失败，请','列表格式无效','Title','接，请从片单重新','expires','race','key','，请重新打开影片','tatus','SiteScop','\x20地址格式无效','stringif','unt','resolve','cast','max','project','年份不一致','MorePlay','siteId','PONSE','无法识别的详情链','media/su','credits','results','score','请重新选择','，使用猫源详情','profile_','fwTmdb','modules','资料查询失败，请','release_','value','moreplay','TMDB_COO','length','fwFallba','lang','title','ideos,re','同名作品无法确定','短缓存保留源入口','tmdbId','fallback','split','资料查询超时，请','genreId','imdb_id','file_pat','MOREPLAY','get','trim','number','size','storage','errorCod','\x20返回的资源列表','r_date_y','image.tm','reduce','json','资料补全暂不可用','保留猫源','code','search/','eference','ases','enumOpti','rating','episode_','tle','widget/s','entries','name','images','-tmdb:','3781827DqEtwu','enabled','status_c','still_pa','message','test','待核对别名候选过','page','media_ty','has','tmdbEnha','r_date','indexTim','TMDB\x20查询能','TMDB_UNA','error','redits,v','leId','characte','site','overview','index','subtitle','post','normaliz','nal','bridgeDi','channelI','some','GET','_path','set','videoUrl','matchedC','map','1800557LgnddS','ternativ','data','seasonNu','mber','ALID_RES','ons','资料服务暂不可用','http','candidat','ve-chann','exec','releaseD','ncement','此筛选入口已更新','original','lt.jpg','搜索格式无效','undefine','ion','moduleId','ndex','4914500PsoiNj','播放线路缺少有效','peoples','external','genre_id','1835FSezPX','detailPo','episodeN','seriesNa','genre','sults','remainin','alternat','TMDB_RAT','/hqdefau','call','ive_titl','commenda','request','https://','genreIte','E_LIMITE','searchPa','sourceDe','sourceTi','globals','_RESPONS','ink','后重试','开始匹配','peopleId','recommen','expired','_index_i','function','url','ube.com/','values','person/','min','add','TMDB_BUS','rage','页码无效','blic.v1','筛选的电影与剧集','titles','assign','搜索请求失败，请','ase','E_FAILED','isArray','noMatchC','tries','genres','emptyVal','teId','5808tIvKET','7949669kzWIDD','string','zh-CN','ode','tmdbReso','dations','detail','资源匹配失败，请','/p/','tmdb','response','prototyp','path','year','vote_ave','TMDB_INV','tions,al','db.org/t','tv/','date','push','refresh','查询超时','sourceSi','first_ai','parseInt','isIntege','movie','success','queries','server','omitValu'];_0xb106=function(){return _0x46c811;};return _0xb106();}function bridgeTmdbPause(_0x2ac5ff){var _0x483ff7={_0x3d2638:0x2ce,_0x3216b4:0x342,_0x8a433d:0x28e,_0xe950a5:0x37e},_0x1828fd=_0x354bd9,_0x56ef41=Number(_0x2ac5ff&&(_0x2ac5ff[_0x1828fd(0x1ef)+'de']||_0x2ac5ff[_0x1828fd(0x26d)]||_0x2ac5ff[_0x1828fd(_0x483ff7._0x3d2638)+_0x1828fd(_0x483ff7._0x3216b4)]));if(_0x56ef41===-0x1c2e+-0x26d6+0x4498||_0x56ef41===0x7*0x354+-0xa58+-0xcd2)return;BRIDGE_TMDB_RETRY_AT=Math[_0x1828fd(_0x483ff7._0x8a433d)](BRIDGE_TMDB_RETRY_AT,Date[_0x1828fd(_0x483ff7._0xe950a5)]()+(_0x56ef41===-0x16f5+0x9*-0x413+0x3d4d||_0x56ef41===0x131a+-0x1ff5+0x33d*0x4?-0x67*0x175+0x213b*0xd+-0x2f8c:-0x3*0x30ad+-0x12a*-0x3b+-0xc289*-0x1));}function bridgeWaitTmdb(_0x455a5b,_0x481c03){var _0x322ce6={_0x5eef4f:0x22f},_0x18016a={_0x196289:0x28e,_0x12823b:0x1f6,_0x3e7744:0x1e6},_0x2875e7={_0x4f4b8c:0x325,_0x2b73f9:0x270,_0x2d5cb3:0x207,_0xb896af:0x1fa},_0x4f6fc3=_0x354bd9,_0x30c087=Math[_0x4f6fc3(0x32c)](_0x455a5b[_0x4f6fc3(_0x322ce6._0x5eef4f)+'At'],_0x481c03||Infinity);if(!bridgeHasTimers())return _0x455a5b[_0x4f6fc3(0x1f6)][_0x4f6fc3(0x1e6)](function(_0x3a1390){var _0x525eff=_0x4f6fc3;if(Date[_0x525eff(0x37e)]()>_0x30c087){_0x455a5b[_0x525eff(_0x2875e7._0x4f4b8c)]=!![],bridgeTmdbPause();throw Object[_0x525eff(0x334)](new Error(_0x525eff(0x2ad)+_0x525eff(_0x2875e7._0x2b73f9)),{'code':_0x525eff(_0x2875e7._0x2d5cb3)+_0x525eff(_0x2875e7._0xb896af)});}return _0x3a1390;});return new Promise(function(_0x5b105c,_0x45b383){var _0x3d93ab={_0x4ca1c5:0x325,_0x21f630:0x334,_0x363e18:0x2ad,_0x277877:0x270,_0x428761:0x207,_0x41a8ce:0x1fa},_0x44e50c=_0x4f6fc3,_0x31221f=setTimeout(function(){var _0x3536ee=_0x1c64;_0x455a5b[_0x3536ee(_0x3d93ab._0x4ca1c5)]=!![],bridgeTmdbPause(),_0x45b383(Object[_0x3536ee(_0x3d93ab._0x21f630)](new Error(_0x3536ee(_0x3d93ab._0x363e18)+_0x3536ee(_0x3d93ab._0x277877)),{'code':_0x3536ee(_0x3d93ab._0x428761)+_0x3536ee(_0x3d93ab._0x41a8ce)}));},Math[_0x44e50c(_0x18016a._0x196289)](0xc*0x125+0x2080+-0x2e3b,_0x30c087-Date[_0x44e50c(0x37e)]()));_0x455a5b[_0x44e50c(_0x18016a._0x12823b)][_0x44e50c(_0x18016a._0x3e7744)](function(_0x56bc0e){clearTimeout(_0x31221f),_0x5b105c(_0x56bc0e);},function(_0x453cb0){clearTimeout(_0x31221f),_0x45b383(_0x453cb0);});});}async function bridgeReadTmdb(_0x360148,_0x4507c3,_0x14a332,_0x424b93){var _0x138072={_0x27b1d5:0x334,_0x505f4f:0x363,_0x2bc3a7:0x2da,_0x1ffc18:0x26a,_0x354b0d:0x28a,_0x41e4dc:0x37e,_0x1c6ea4:0x272,_0x2cd109:0x1f4,_0x843437:0x2bc,_0x3e644b:0x334,_0x8bb28e:0x279,_0x5cccb3:0x2a2,_0x31db32:0x21c,_0x25cee8:0x334,_0x4f5079:0x24b,_0x18d82b:0x207,_0x3b7cf6:0x1fa,_0x1a06fd:0x36a,_0x419926:0x334,_0x46655d:0x21a,_0x3617b4:0x270,_0x1e2040:0x310,_0x4009f4:0x334,_0x18a901:0x27a,_0x52dc7a:0x1f2,_0x401c47:0x2e9,_0x441464:0x28c,_0x275baf:0x1e6,_0x2c87b3:0x1f6},_0x7c8dbf={_0x1c9e42:0x1ef,_0x29d69a:0x26d,_0x6a7220:0x342,_0x12dd9b:0x29e,_0x5d17cc:0x270,_0x248023:0x2bf,_0x171473:0x2f4,_0x494d24:0x2f4,_0x5da8ed:0x293,_0x2bcacb:0x312,_0x3f695c:0x203,_0x1c3a06:0x359},_0x5d56e8={_0x3c7017:0x1ef,_0x31c949:0x26d,_0x139496:0x334,_0x25d71e:0x29e,_0x5daaa9:0x270,_0xa6ffb7:0x1ea,_0x2e7373:0x338,_0xc9712d:0x2f1,_0x125800:0x334,_0x3c5d47:0x270,_0x2d8f77:0x35b,_0x28af0e:0x1e1,_0x1d6fe8:0x2ce,_0x5a08fe:0x342,_0x4ffa44:0x28a,_0x49658a:0x37e,_0x3dc451:0x22f,_0x1049ed:0x2a3,_0x18e930:0x37e,_0x3235fa:0x353,_0x3740ef:0x2bb,_0x223ed2:0x273,_0x33c472:0x2bc},_0x450cd0={_0x1809a9:0x2a3},_0x5155d2={_0x41533b:0x348,_0x47dc23:0x2b2},_0x2cac29=_0x354bd9;if(!bridgeHasTmdb())throw Object[_0x2cac29(_0x138072._0x27b1d5)](new Error(_0x2cac29(_0x138072._0x505f4f)+_0x2cac29(0x2d9)+'力'),{'code':_0x2cac29(_0x138072._0x2bc3a7)+_0x2cac29(_0x138072._0x1ffc18)});await bridgeLoadTmdbShared();var _0x369db5=JSON[_0x2cac29(_0x138072._0x354b0d)+'y']([_0x360148,_0x4507c3]),_0x2fbd38=Date[_0x2cac29(_0x138072._0x41e4dc)](),_0x444a66=BRIDGE_TMDB_CACHE[_0x369db5];if(_0x444a66&&_0x444a66[_0x2cac29(_0x138072._0x1c6ea4)+'t']>_0x2fbd38)return JSON[_0x2cac29(_0x138072._0x2cd109)](_0x444a66[_0x2cac29(_0x138072._0x843437)]);if(_0x2fbd38<BRIDGE_TMDB_RETRY_AT)throw Object[_0x2cac29(_0x138072._0x3e644b)](new Error(_0x2cac29(0x2f6)+_0x2cac29(_0x138072._0x8bb28e)),{'code':_0x2cac29(_0x138072._0x5cccb3)+_0x2cac29(_0x138072._0x31db32)});if(_0x14a332&&_0x14a332<=_0x2fbd38)throw Object[_0x2cac29(_0x138072._0x25cee8)](new Error(_0x2cac29(_0x138072._0x4f5079)),{'code':_0x2cac29(_0x138072._0x18d82b)+_0x2cac29(_0x138072._0x3b7cf6)});if(BRIDGE_TMDB_PENDING[_0x369db5])return bridgeWaitTmdb(BRIDGE_TMDB_PENDING[_0x369db5],_0x14a332);if(Object[_0x2cac29(_0x138072._0x1a06fd)](BRIDGE_TMDB_PENDING)[_0x2cac29(0x2a3)]>=-0xd*-0x1ee+-0x27f+-0x168f)throw Object[_0x2cac29(_0x138072._0x419926)](new Error(_0x2cac29(_0x138072._0x46655d)+_0x2cac29(_0x138072._0x3617b4)),{'code':_0x2cac29(0x32e)+'Y'});if(_0x424b93){if(_0x424b93[_0x2cac29(_0x138072._0x1e2040)+'g']<=-0x2491+0x1*-0x185+-0xa*-0x3cf)throw Object[_0x2cac29(_0x138072._0x4009f4)](new Error(_0x2cac29(_0x138072._0x18a901)+_0x2cac29(_0x138072._0x52dc7a)),{'code':_0x2cac29(0x22b)+_0x2cac29(_0x138072._0x401c47)});_0x424b93[_0x2cac29(_0x138072._0x1e2040)+'g']--;}var _0x103354={'deadlineAt':Math[_0x2cac29(0x32c)](_0x2fbd38+BRIDGE_TMDB_WAIT_MS,_0x14a332||Infinity),'expired':![]},_0x2b917a=Promise[_0x2cac29(_0x138072._0x441464)]()[_0x2cac29(0x1e6)](function(){var _0x4a93d6=_0x2cac29;return Widget[_0x4a93d6(_0x5155d2._0x41533b)][_0x4a93d6(_0x5155d2._0x47dc23)](_0x360148,{'params':_0x4507c3});})[_0x2cac29(_0x138072._0x275baf)](function(_0x368bc0){var _0x1b5f2c={_0x3faf36:0x272,_0x456b9b:0x37e},_0x4cbc52=_0x2cac29,_0x2b9e9a=Number(_0x368bc0&&(_0x368bc0[_0x4cbc52(_0x5d56e8._0x3c7017)+'de']||_0x368bc0[_0x4cbc52(_0x5d56e8._0x31c949)]));if(_0x2b9e9a&&(_0x2b9e9a<-0x255+-0x1347+0x1664||_0x2b9e9a>=-0x22d0+0x1da3+-0x5*-0x145))throw Object[_0x4cbc52(_0x5d56e8._0x139496)](new Error(_0x4cbc52(_0x5d56e8._0x25d71e)+_0x4cbc52(_0x5d56e8._0x5daaa9)),{'statusCode':_0x2b9e9a});_0x368bc0&&typeof _0x368bc0===_0x4cbc52(_0x5d56e8._0xa6ffb7)&&!Array[_0x4cbc52(_0x5d56e8._0x2e7373)](_0x368bc0)&&!bridgeValidTmdbResponse(_0x360148,_0x368bc0)&&_0x368bc0[_0x4cbc52(0x35b)]!==![]&&_0x368bc0[_0x4cbc52(0x2f1)]&&typeof _0x368bc0[_0x4cbc52(_0x5d56e8._0xc9712d)]===_0x4cbc52(0x1ea)&&!Array[_0x4cbc52(0x338)](_0x368bc0[_0x4cbc52(0x2f1)])&&(_0x368bc0=_0x368bc0[_0x4cbc52(0x2f1)]);if(!bridgeValidTmdbResponse(_0x360148,_0x368bc0))throw Object[_0x4cbc52(_0x5d56e8._0x125800)](new Error(_0x4cbc52(_0x5d56e8._0x25d71e)+_0x4cbc52(_0x5d56e8._0x3c5d47)),{'code':_0x368bc0&&_0x368bc0[_0x4cbc52(_0x5d56e8._0x2d8f77)]===![]?_0x4cbc52(0x203)+_0x4cbc52(_0x5d56e8._0x28af0e)+'D':_0x4cbc52(0x34e)+_0x4cbc52(0x2f4)+_0x4cbc52(0x293),'status_code':Number(_0x368bc0&&_0x368bc0[_0x4cbc52(_0x5d56e8._0x1d6fe8)+_0x4cbc52(_0x5d56e8._0x5a08fe)])});var _0x29eade=JSON[_0x4cbc52(_0x5d56e8._0x4ffa44)+'y'](_0x368bc0);BRIDGE_TMDB_CACHE_ORDER=BRIDGE_TMDB_CACHE_ORDER[_0x4cbc52(0x274)](function(_0x38f974){var _0x3eb68b=_0x4cbc52,_0x27fb71=BRIDGE_TMDB_CACHE[_0x38f974];if(_0x38f974===_0x369db5||!_0x27fb71||_0x27fb71[_0x3eb68b(_0x1b5f2c._0x3faf36)+'t']<=Date[_0x3eb68b(_0x1b5f2c._0x456b9b)]())return delete BRIDGE_TMDB_CACHE[_0x38f974],![];return!![];});if(!_0x103354[_0x4cbc52(0x325)]&&Date[_0x4cbc52(_0x5d56e8._0x49658a)]()<=_0x103354[_0x4cbc52(_0x5d56e8._0x3dc451)+'At']&&_0x29eade[_0x4cbc52(_0x5d56e8._0x1049ed)]<=(0x143*-0x1a+-0x1a12+0x3be0)*(-0x49d*-0x6+0x29*-0x1a+-0x1384)){BRIDGE_TMDB_CACHE[_0x369db5]={'json':_0x29eade,'expiresAt':Date[_0x4cbc52(_0x5d56e8._0x18e930)]()+(-0x473d3+-0x192e8+0xa9a9b*0x1)},BRIDGE_TMDB_CACHE_ORDER[_0x4cbc52(_0x5d56e8._0x3235fa)](_0x369db5);var _0x1f9ede=BRIDGE_TMDB_CACHE_ORDER[_0x4cbc52(_0x5d56e8._0x3740ef)](function(_0x5c9e25,_0x586cb8){var _0x505982=_0x4cbc52;return _0x5c9e25+BRIDGE_TMDB_CACHE[_0x586cb8][_0x505982(0x2bc)][_0x505982(_0x450cd0._0x1809a9)];},0x3d2+0x12be+0xb48*-0x2);while(BRIDGE_TMDB_CACHE_ORDER[_0x4cbc52(_0x5d56e8._0x1049ed)]>0x81*-0x1b+0x522+-0x899*-0x1||_0x1f9ede>(0x368+-0xd7*0x5+0x2cb)*(0x16ec+0xe59*-0x1+-0x493)){var _0x4a8c58=BRIDGE_TMDB_CACHE_ORDER[_0x4cbc52(_0x5d56e8._0x223ed2)]();_0x1f9ede-=BRIDGE_TMDB_CACHE[_0x4a8c58][_0x4cbc52(_0x5d56e8._0x33c472)][_0x4cbc52(_0x5d56e8._0x1049ed)],delete BRIDGE_TMDB_CACHE[_0x4a8c58];}bridgePersistTmdbShared();}return _0x368bc0;})[_0x2cac29(0x23b)](function(_0x5dd647){var _0x128576=_0x2cac29;bridgeTmdbPause(_0x5dd647);var _0x37d398=Number(_0x5dd647&&(_0x5dd647[_0x128576(_0x7c8dbf._0x1c9e42)+'de']||_0x5dd647[_0x128576(_0x7c8dbf._0x29d69a)]||_0x5dd647[_0x128576(0x2ce)+_0x128576(_0x7c8dbf._0x6a7220)]));throw Object[_0x128576(0x334)](new Error(_0x128576(_0x7c8dbf._0x12dd9b)+_0x128576(_0x7c8dbf._0x5d17cc)),{'code':_0x5dd647&&_0x5dd647[_0x128576(_0x7c8dbf._0x248023)]===_0x128576(0x34e)+_0x128576(_0x7c8dbf._0x171473)+_0x128576(0x293)?_0x128576(0x34e)+_0x128576(_0x7c8dbf._0x494d24)+_0x128576(_0x7c8dbf._0x5da8ed):_0x37d398===0x11bb+-0x237f+0x1371||_0x37d398===-0x262c+0x15*0x163+0x926?_0x128576(_0x7c8dbf._0x2bcacb)+_0x128576(0x31a)+'D':_0x128576(_0x7c8dbf._0x3f695c)+_0x128576(0x1e1)+'D','statusCode':Number[_0x128576(_0x7c8dbf._0x1c3a06)+'r'](_0x37d398)&&_0x37d398>=-0x1adb*-0x1+-0x1d88+0x2ad&&_0x37d398<=0x1987+-0xafe+-0xc32?_0x37d398:0x2*0xd99+-0x199*0x11+-0x9});})[_0x2cac29(0x371)](function(){if(BRIDGE_TMDB_PENDING[_0x369db5]===_0x103354)delete BRIDGE_TMDB_PENDING[_0x369db5];});return _0x103354[_0x2cac29(_0x138072._0x2c87b3)]=_0x2b917a,BRIDGE_TMDB_PENDING[_0x369db5]=_0x103354,bridgeWaitTmdb(_0x103354,_0x14a332);}function bridgeTmdbFilterId(_0x451aef,_0x3ce503,_0x2a0de4){var _0x5d6a5a={_0x4c5d52:0x2d1,_0x16d177:0x234,_0x8e31c1:0x375,_0x56253f:0x2cb},_0x5d1037=_0x354bd9,_0x34a692=Number(_0x2a0de4);return/^(?:movie|tv)$/[_0x5d1037(_0x5d6a5a._0x4c5d52)](_0x451aef)&&Number[_0x5d1037(_0x5d6a5a._0x16d177)+_0x5d1037(_0x5d6a5a._0x8e31c1)](_0x34a692)&&_0x34a692>0x1*-0x1cdf+0xa70+0x1ad*0xb?_0x5d1037(0x2a1)+_0x5d1037(_0x5d6a5a._0x56253f)+_0x451aef+':'+_0x3ce503+':'+_0x34a692:'';}function bridgeTmdbFilter(_0x12eaca,_0x35cbc3){var _0x46e837={_0x131da4:0x26f,_0xe3ea0c:0x2fd},_0x116416=_0x354bd9,_0x485a1d=bridgeText(_0x12eaca)[_0x116416(_0x46e837._0x131da4)](/^moreplay-tmdb:(movie|tv):(genre|people):([1-9]\d{0,14})$/);if(!_0x485a1d||_0x485a1d[-0xc92+0xcd*-0x6+-0x2*-0x8b1]!==_0x35cbc3)throw new Error(_0x116416(_0x46e837._0xe3ea0c)+_0x116416(0x286)+'详情');return{'mediaType':_0x485a1d[-0x226*0xb+-0x1bf9+-0x1*-0x339c],'id':_0x485a1d[0x140f*0x1+-0xa16*0x1+-0x33*0x32]};}async function bridgeLoadTmdbList(_0x452786){var _0x4702fa={_0x2242a4:0x1e7,_0x40cca6:0x26b,_0x3e6ccd:0x2ae,_0x5e5568:0x30e,_0x1da66b:0x323,_0x42de2f:0x323,_0x196ace:0x1e0,_0x4194d1:0x372,_0x152f0d:0x332,_0x4228c3:0x36f,_0x25ad16:0x372,_0x41be51:0x2d3,_0x482e25:0x359,_0x514bee:0x330,_0x42b1db:0x32b,_0x20fb8c:0x27c,_0x2f759e:0x28d,_0x1c9c03:0x27b,_0x54e26a:0x338,_0x3c14ca:0x274,_0x3f740d:0x381,_0x2fc2c7:0x251,_0x550c34:0x341,_0x3ce22a:0x338,_0x377709:0x297,_0x16e452:0x26e,_0x4f47d4:0x270},_0x3b09c8={_0xee8756:0x338,_0xa340e1:0x309,_0x5760a9:0x234,_0x351885:0x375},_0x4c98ee=_0x354bd9;if(!bridgeTmdbEnabled(_0x452786))throw new Error(_0x4c98ee(_0x4702fa._0x2242a4)+_0x4c98ee(_0x4702fa._0x40cca6));var _0x10a950=_0x452786[_0x4c98ee(_0x4702fa._0x3e6ccd)]?bridgeTmdbFilter(_0x452786[_0x4c98ee(0x2ae)],_0x4c98ee(_0x4702fa._0x5e5568)):null,_0x117dbf=_0x452786[_0x4c98ee(_0x4702fa._0x1da66b)]?bridgeTmdbFilter(_0x452786[_0x4c98ee(_0x4702fa._0x42de2f)],_0x4c98ee(_0x4702fa._0x196ace)):null;if(_0x10a950&&_0x117dbf&&_0x10a950[_0x4c98ee(0x372)+'e']!==_0x117dbf[_0x4c98ee(_0x4702fa._0x4194d1)+'e'])throw new Error(_0x4c98ee(_0x4702fa._0x152f0d)+_0x4c98ee(_0x4702fa._0x4228c3));var _0x65cf58=(_0x10a950||_0x117dbf)[_0x4c98ee(_0x4702fa._0x25ad16)+'e'],_0x430250=_0x452786[_0x4c98ee(_0x4702fa._0x41be51)]==null||_0x452786[_0x4c98ee(_0x4702fa._0x41be51)]===''?-0x1c*0x10f+0x1003*-0x1+0xf38*0x3:Number(_0x452786[_0x4c98ee(_0x4702fa._0x41be51)]);if(!Number[_0x4c98ee(_0x4702fa._0x482e25)+'r'](_0x430250)||_0x430250<0x2b*0xe3+-0x230d+0x1*-0x313)throw new Error(_0x4c98ee(_0x4702fa._0x514bee));if(_0x430250>0xb90+-0x124*-0x2+-0xbe4)return[];if(_0x117dbf){var _0x37708e=await bridgeReadTmdb(_0x4c98ee(_0x4702fa._0x42b1db)+_0x117dbf['id']+(_0x4c98ee(_0x4702fa._0x20fb8c)+_0x4c98ee(0x271)+'s'),{'language':_0x4c98ee(0x341)}),_0x335906=(Array[_0x4c98ee(0x338)](_0x37708e[_0x4c98ee(_0x4702fa._0x2f759e)])?_0x37708e[_0x4c98ee(_0x4702fa._0x2f759e)]:[])[_0x4c98ee(_0x4702fa._0x1c9c03)](Array[_0x4c98ee(_0x4702fa._0x54e26a)](_0x37708e[_0x4c98ee(0x265)])?_0x37708e[_0x4c98ee(0x265)]:[]),_0x2b9925=Object[_0x4c98ee(0x21e)](null);return _0x335906=_0x335906[_0x4c98ee(_0x4702fa._0x3c14ca)](function(_0x49e846){var _0x2644c4=_0x4c98ee;if(!_0x49e846||_0x49e846[_0x2644c4(0x2d4)+'pe']!==_0x65cf58||_0x2b9925[_0x49e846['id']])return![];if(_0x10a950&&(!Array[_0x2644c4(_0x3b09c8._0xee8756)](_0x49e846[_0x2644c4(_0x3b09c8._0xa340e1)+'s'])||!_0x49e846[_0x2644c4(0x309)+'s'][_0x2644c4(0x2e8)](function(_0x5a0c6b){return String(_0x5a0c6b)===_0x10a950['id'];})))return![];if(!Number[_0x2644c4(_0x3b09c8._0x5760a9)+_0x2644c4(_0x3b09c8._0x351885)](Number(_0x49e846['id']))||Number(_0x49e846['id'])<=-0x7ed*0x2+-0x25f0+0x35ca||!bridgeCandidateTitle(_0x49e846,_0x65cf58))return![];return _0x2b9925[_0x49e846['id']]=!![],!![];}),bridgeRelatedItems(_0x335906[_0x4c98ee(_0x4702fa._0x3f740d)]((_0x430250-(0x2b*-0x74+-0x103b+0x477*0x8))*(0x1e2d+-0x715+0x3d6*-0x6),_0x430250*(0x18ff+0x6*0x50+-0x1acb*0x1)),_0x65cf58);}var _0xc28389=await bridgeReadTmdb(_0x4c98ee(_0x4702fa._0x2fc2c7)+'/'+_0x65cf58,{'language':_0x4c98ee(_0x4702fa._0x550c34),'with_genres':_0x10a950['id'],'page':_0x430250,'include_adult':![]});if(!Array[_0x4c98ee(_0x4702fa._0x3ce22a)](_0xc28389[_0x4c98ee(_0x4702fa._0x377709)]))throw new Error(_0x4c98ee(_0x4702fa._0x16e452)+_0x4c98ee(_0x4702fa._0x4f47d4));return bridgeRelatedItems(_0xc28389[_0x4c98ee(_0x4702fa._0x377709)],_0x65cf58);}function bridgeChineseNumber(_0x42db87){var _0x4796b9={_0x1ddf7c:0x2d1,_0x5a844c:0x2e8,_0x4fbc14:0x254,_0x29aaa9:0x34a,_0x513ac1:0x376,_0x591d7d:0x20c,_0x1c4104:0x314,_0x422c8e:0x34a,_0x2f6131:0x376,_0x58f913:0x314},_0x3340b9=_0x354bd9;const _0x3f7efc=bridgeText(_0x42db87),_0x1131ac={'零':0x0,'〇':0x0,'一':0x1,'二':0x2,'两':0x2,'三':0x3,'四':0x4,'五':0x5,'六':0x6,'七':0x7,'八':0x8,'九':0x9},_0x3eb602={'十':0xa,'百':0x64,'千':0x3e8};if(_0x3f7efc&&!/[十百千]/[_0x3340b9(_0x4796b9._0x1ddf7c)](_0x3f7efc)){if([..._0x3f7efc][_0x3340b9(_0x4796b9._0x5a844c)](_0xc3e3c3=>!Object[_0x3340b9(0x34a)+'e'][_0x3340b9(0x376)+_0x3340b9(0x20c)][_0x3340b9(0x314)](_0x1131ac,_0xc3e3c3)))return-0x2234+0x251b+-0x2e7;return Number([..._0x3f7efc][_0x3340b9(0x2ee)](_0x2b9ca5=>_0x1131ac[_0x2b9ca5])[_0x3340b9(_0x4796b9._0x4fbc14)](''))||0x135+-0xac5+-0x9*-0x110;}let _0x5373aa=-0x1e67*-0x1+-0x4a8+0x27*-0xa9,_0x3256e8=-0x1727+0x67*-0x13+0x1ecc;for(const _0x95beb of _0x3f7efc){if(Object[_0x3340b9(_0x4796b9._0x29aaa9)+'e'][_0x3340b9(_0x4796b9._0x513ac1)+_0x3340b9(_0x4796b9._0x591d7d)][_0x3340b9(_0x4796b9._0x1c4104)](_0x1131ac,_0x95beb))_0x3256e8=_0x1131ac[_0x95beb];else{if(Object[_0x3340b9(_0x4796b9._0x422c8e)+'e'][_0x3340b9(_0x4796b9._0x2f6131)+_0x3340b9(0x20c)][_0x3340b9(_0x4796b9._0x58f913)](_0x3eb602,_0x95beb))_0x5373aa+=(_0x3256e8||-0xb12+0x10b6+0x25*-0x27)*_0x3eb602[_0x95beb],_0x3256e8=0x1c2a+0x956+-0x2580;else return 0x72+0x1530+-0x15a2;}}return _0x5373aa+_0x3256e8;}function parseMetadataTitle(_0x3e783a,_0x13f099,_0xb951cf,_0x62eda5=![]){var _0x3fe7a0={_0x45a8f3:0x2ac,_0x4e6a80:0x2ee,_0x42fcb7:0x254,_0x49f7cc:0x2e4,_0x5c6500:0x361,_0x9dc774:0x242,_0x25bf37:0x2b3,_0x85ecba:0x381,_0x53315a:0x2d1,_0x121164:0x242,_0x1723f5:0x2b3,_0x2e20ed:0x32d,_0x531b7b:0x22a,_0x1e938b:0x2e1,_0x472669:0x2a3,_0x3a1f9c:0x242,_0x80eca6:0x2d1,_0x321125:0x1f1,_0x5ba41f:0x381,_0x42b3fe:0x2e1,_0x1a9bdd:0x2b3,_0x1a41eb:0x381,_0x44ff20:0x242,_0x306c30:0x26f,_0x1b912e:0x35a,_0xb4e56a:0x242,_0x5602fc:0x2b3,_0x229c73:0x381,_0x4b42e1:0x242,_0x33afdf:0x2b3,_0x157d1e:0x353,_0x48f7c0:0x381,_0x137b1e:0x26f,_0x220056:0x2b3,_0x3dd587:0x381,_0x326a00:0x2b3},_0x1b643b={_0x47ca15:0x22a,_0x25ed7e:0x32d},_0x3e4c38=_0x354bd9;const _0x4d1004=String(_0x3e783a==null?'':_0x3e783a),_0x185725=_0x62eda5?_0x4d1004[_0x3e4c38(_0x3fe7a0._0x45a8f3)](/([，：；！？～])/)[_0x3e4c38(_0x3fe7a0._0x4e6a80)](_0x3df41d=>/^[，：；！？～]$/[_0x3e4c38(0x2d1)](_0x3df41d)?_0x3df41d:_0x3df41d[_0x3e4c38(0x2e4)+'e'](_0x3e4c38(0x361)))[_0x3e4c38(_0x3fe7a0._0x42fcb7)](''):_0x4d1004[_0x3e4c38(_0x3fe7a0._0x49f7cc)+'e'](_0x3e4c38(_0x3fe7a0._0x5c6500)),_0x2e99ae=_0x185725[_0x3e4c38(_0x3fe7a0._0x9dc774)](/[\u200b-\u200d\ufeff]/g,'')[_0x3e4c38(_0x3fe7a0._0x25bf37)]()[_0x3e4c38(_0x3fe7a0._0x85ecba)](-0x137f+0x1ae5+-0x766,0x1*-0x5d9+0x1689+-0xcb0),_0x1897cd=/^(?:19|20)\d{2}$/[_0x3e4c38(_0x3fe7a0._0x53315a)](String(_0xb951cf||''))?String(_0xb951cf):'',_0x75e2f7=new Set(),_0x1bb56f=/(?:\d{3,4}p|[248]k|hdr10\+?|hdr|sdr|edr|dv|dolby[ ._-]*vision|杜比视界|杜比|(?:真彩|臻彩)(?:[ ._-]*(?:max|视听|影音))?(?:版)?|蓝光|原盘|原画|超清|高清|高码|超分|remux|web[ ._-]*dl|blu[ ._-]*ray|[hx][ .]?26[45]|hevc|avc|av1|\d{1,2}bit|\d{2,3}(?:fps|hz)|dts(?:[ ._-]*hd)?|atmos|ddp?(?:[ .]?\d[ .]\d)?|aac|flac)/gi,_0xde2fde=/(?:国英双语|国语|粤语|双语|中英字幕|简体字幕|繁体字幕|中文字幕|中字|修复版|未删减版?|导演剪辑版?|全集|完结|全\d+集|更新中|更新(?:至)?\d*集?)/g,_0x4b2499=/(?:第\s*[零〇一二两三四五六七八九十百\d]+\s*季|season\s*\d{1,3}|s\d{1,3}(?:e\d{1,4})?)/gi,_0x10b3e4=/(?:19|20)\d{2}(?:年|版)?/g,_0x20f107=/[\s._:：,，、|｜/\\·•+\-]/g,_0x273159=_0x429e60=>!_0x429e60[_0x3e4c38(0x242)](_0x1bb56f,'')[_0x3e4c38(0x242)](_0xde2fde,'')[_0x3e4c38(0x242)](_0x13f099===_0x3e4c38(0x35a)?/$^/:_0x4b2499,'')[_0x3e4c38(0x242)](_0x10b3e4,'')[_0x3e4c38(0x242)](_0x20f107,''),_0x1a0e97=_0x211a30=>{var _0x669120=_0x3e4c38;for(const _0x27f1c7 of _0x211a30[_0x669120(_0x1b643b._0x47ca15)](/(?:19|20)\d{2}/g))_0x75e2f7[_0x669120(_0x1b643b._0x25ed7e)](_0x27f1c7[-0x24e7+0x1d6f+0x3bc*0x2]);};let _0x1d1b84=_0x2e99ae[_0x3e4c38(_0x3fe7a0._0x121164)](/\.[a-z0-9]{2,4}$/i,_0x4ba8d2=>/\.(?:mkv|mp4|avi|mov|ts|m2ts|wmv)$/i[_0x3e4c38(0x2d1)](_0x4ba8d2)?'':_0x4ba8d2);_0x1d1b84=_0x1d1b84[_0x3e4c38(_0x3fe7a0._0x9dc774)](/\[([^\[\]]{1,96})\]|【([^【】]{1,96})】|\(([^()]{1,96})\)/g,(_0x3eebd2,_0x5c7701,_0x48bf88,_0x48f80e)=>{const _0x1505f2=_0x5c7701||_0x48bf88||_0x48f80e||'';if(!_0x273159(_0x1505f2))return _0x3eebd2;return _0x1a0e97(_0x1505f2),'\x20';});const _0x439581=_0x1d1b84[_0x3e4c38(_0x3fe7a0._0x1723f5)]()[_0x3e4c38(0x26f)](/^(.+\p{L})((?:19|20)\d{2})(?:年|版)?$/u);_0x439581&&(_0x1897cd===_0x439581[0x9*-0x20b+-0x10f5+0x235a]||!_0x1897cd&&_0x13f099==='tv')&&(_0x75e2f7[_0x3e4c38(_0x3fe7a0._0x2e20ed)](_0x439581[-0x2*-0x5a9+-0x17ca+0xc7a*0x1]),_0x1d1b84=_0x439581[-0x5*-0x160+0x1*-0x1369+-0x3*-0x42e]);const _0x3d2045=[..._0x1d1b84[_0x3e4c38(_0x3fe7a0._0x531b7b)](/[\s._|·•,\-]+/g)][_0x3e4c38(_0x3fe7a0._0x85ecba)](0x56+0x46+0xc*-0xd,-0x1*0x18e6+0x1131*0x1+-0x835*-0x1);for(const _0x34d449 of _0x3d2045){const _0x3d9bef=_0x1d1b84[_0x3e4c38(0x381)](_0x34d449[_0x3e4c38(_0x3fe7a0._0x1e938b)]+_0x34d449[0x745*-0x1+0xe9*0x1f+-0x14f2][_0x3e4c38(_0x3fe7a0._0x472669)]),_0x5ac110=_0x3d9bef[_0x3e4c38(_0x3fe7a0._0x3a1f9c)](/-[a-z0-9][a-z0-9._]{1,31}$/i,'');_0x1bb56f[_0x3e4c38(0x1f1)+'x']=0x1cdc+-0x61*0x13+-0x1*0x15a9;const _0x71d35c=_0x1bb56f[_0x3e4c38(_0x3fe7a0._0x80eca6)](_0x3d9bef);_0x1bb56f[_0x3e4c38(_0x3fe7a0._0x321125)+'x']=-0x1*-0x475+-0x1ff0+-0x1*-0x1b7b;const _0x83ba22=_0x273159(_0x3d9bef);if((_0x83ba22||_0x71d35c&&_0x273159(_0x5ac110))&&(_0x71d35c||!/^(?:19|20)\d{2}$/[_0x3e4c38(0x2d1)](_0x3d9bef)||_0x3d9bef===_0x1897cd)){if(_0x1d1b84[_0x3e4c38(_0x3fe7a0._0x5ba41f)](0xe62+0x1*0x1964+0x3*-0xd42,_0x34d449[_0x3e4c38(_0x3fe7a0._0x42b3fe)])[_0x3e4c38(_0x3fe7a0._0x1a9bdd)]()){_0x1a0e97(_0x83ba22?_0x3d9bef:_0x5ac110),_0x1d1b84=_0x1d1b84[_0x3e4c38(_0x3fe7a0._0x1a41eb)](0x2*-0x2c2+-0x5f7+0xb7b,_0x34d449[_0x3e4c38(_0x3fe7a0._0x1e938b)]);if(_0x71d35c)_0x1d1b84=_0x1d1b84[_0x3e4c38(_0x3fe7a0._0x44ff20)](/[._]+/g,'\x20');break;}}}const _0x44db70=_0x1d1b84[_0x3e4c38(_0x3fe7a0._0x306c30)](/^((?:19|20)\d{2})(?:年|版)?\s*[-|｜]\s*(.+)$/);_0x44db70&&(_0x75e2f7[_0x3e4c38(_0x3fe7a0._0x2e20ed)](_0x44db70[-0x86*0x32+-0xe1d+0x284a]),_0x1d1b84=_0x44db70[0x1*0x14b1+0x1877*0x1+-0x2d26]);if(_0x13f099!==_0x3e4c38(_0x3fe7a0._0x1b912e))_0x1d1b84=_0x1d1b84[_0x3e4c38(_0x3fe7a0._0x9dc774)](/\s*第\s*[零〇一二两三四五六七八九十百\d]+\s*季\s*$/,'');_0x1d1b84=_0x1d1b84[_0x3e4c38(_0x3fe7a0._0x44ff20)](/^[\s._|·•,\-]+|[\s._|·•,\-]+$/g,'')[_0x3e4c38(_0x3fe7a0._0xb4e56a)](/\s+/g,'\x20')[_0x3e4c38(_0x3fe7a0._0x5602fc)]()||_0x2e99ae;const _0x33f8f3=_0x1d1b84?[_0x1d1b84[_0x3e4c38(_0x3fe7a0._0x229c73)](0x7f*0x2f+0x56*-0xb+-0x139f*0x1,0x25a0+0x19a0+-0x3ea0)]:[],_0x2601d0=_0x1d1b84[_0x3e4c38(_0x3fe7a0._0x4b42e1)](/\s*(?:\[[^\[\]]{1,64}\]|【[^【】]{1,64}】|\([^()]{1,64}\))\s*$/,'')[_0x3e4c38(_0x3fe7a0._0x33afdf)]();if(_0x2601d0&&_0x2601d0!==_0x1d1b84)_0x33f8f3[_0x3e4c38(_0x3fe7a0._0x157d1e)](_0x2601d0[_0x3e4c38(_0x3fe7a0._0x48f7c0)](0x1158+-0x155*-0x1+0x2ab*-0x7,-0x258e+-0x83f*0x4+-0x2395*-0x2));const _0x1a3700=_0x1d1b84[_0x3e4c38(_0x3fe7a0._0x306c30)](/^(.+[\u3400-\u9fff])\s+([A-Za-zÀ-ž][A-Za-zÀ-ž\d\s'’:.!?&+_-]*)$/)||_0x1d1b84[_0x3e4c38(0x26f)](/^([A-Za-zÀ-ž][A-Za-zÀ-ž\d\s'’:.!?&+_-]*)\s+(.+[\u3400-\u9fff])$/),_0x3bc27c=_0x1d1b84[_0x3e4c38(_0x3fe7a0._0x137b1e)](/^(.+?)\s*\(([^()]+)\)$/),_0x33a422=_0x1a3700||_0x3bc27c;return{'title':_0x1d1b84,'year':_0x1897cd||(_0x75e2f7[_0x3e4c38(0x2b5)]===0x17c5*-0x1+-0x1560+0x2d26?[..._0x75e2f7][0x3*-0x97d+0xeac*0x2+0x9*-0x19]:''),'queries':[...new Set(_0x1a3700?[_0x1a3700[-0x1639+0x1e56+0x6*-0x15a][_0x3e4c38(_0x3fe7a0._0x220056)]()[_0x3e4c38(_0x3fe7a0._0x229c73)](0x12df+-0x17b4+0x4d5,0x14b6+0x129a*0x1+0x10*-0x26b),_0x1a3700[0x1ef1*-0x1+-0x256a+0x1*0x445d][_0x3e4c38(_0x3fe7a0._0x5602fc)]()[_0x3e4c38(_0x3fe7a0._0x3dd587)](-0xd82+0x1314+0x592*-0x1,-0xce+-0x1*-0x1dff+-0x1c91)]:_0x33f8f3)],'parts':_0x33a422?[_0x33a422[0x1*-0xa4c+-0x25f3+0x3040][_0x3e4c38(_0x3fe7a0._0x326a00)](),_0x33a422[0x33*0x7b+0x1aa5+-0x3324][_0x3e4c38(0x2b3)]()]:[]};}function metadataTitleMatches(_0x5644d6,_0x57b72f,_0x19a026,_0x1adb25){var _0x8a2850={_0x3f0510:0x338,_0x5f200f:0x274,_0x41a27c:0x381,_0x164eed:0x269,_0x24b9b5:0x2a6,_0x7dd77e:0x2e8,_0x20a0a4:0x36b,_0x236adf:0x2a3,_0x2bd93f:0x36b},_0x35b26b=_0x354bd9;const _0x5bde57=_0x1dcc22=>String(_0x1dcc22||'')[_0x35b26b(0x2e4)+'e'](_0x35b26b(0x361))[_0x35b26b(0x360)+_0x35b26b(0x336)]()[_0x35b26b(0x242)](/[^\p{L}\p{N}]/gu,''),_0x1567b0=(Array[_0x35b26b(_0x8a2850._0x3f0510)](_0x57b72f)?_0x57b72f:[])[_0x35b26b(_0x8a2850._0x5f200f)](_0x4e19c0=>typeof _0x4e19c0===_0x35b26b(0x340))[_0x35b26b(_0x8a2850._0x41a27c)](-0x11e6+0x163b+-0x455,-0x1863+0x2*-0x8bd+0x2a05),_0x3ee809=new Set(_0x1567b0[_0x35b26b(_0x8a2850._0x164eed)](_0x550a24=>[_0x5bde57(_0x550a24),_0x5bde57(parseMetadataTitle(_0x550a24,_0x19a026)[_0x35b26b(0x2a6)])])[_0x35b26b(_0x8a2850._0x5f200f)](Boolean)),_0x394f4f=parseMetadataTitle(_0x5644d6,_0x19a026,_0x1adb25);if([_0x5bde57(_0x5644d6),_0x5bde57(_0x394f4f[_0x35b26b(_0x8a2850._0x24b9b5)])][_0x35b26b(_0x8a2850._0x7dd77e)](_0x213b71=>_0x213b71&&_0x3ee809[_0x35b26b(0x2d5)](_0x213b71)))return!![];return _0x394f4f[_0x35b26b(_0x8a2850._0x20a0a4)][_0x35b26b(_0x8a2850._0x236adf)]===-0x23cb+0x21f8*-0x1+-0x35*-0x151&&_0x394f4f[_0x35b26b(_0x8a2850._0x2bd93f)][_0x35b26b(0x278)](_0x4eb584=>_0x3ee809[_0x35b26b(0x2d5)](_0x5bde57(parseMetadataTitle(_0x4eb584,_0x19a026,_0x1adb25)[_0x35b26b(0x2a6)])));}function bridgeYear(_0x42e49e){var _0x166d3c={_0x44d231:0x26f},_0x5f0f31=_0x354bd9,_0x5820a8=bridgeText(_0x42e49e)[_0x5f0f31(_0x166d3c._0x44d231)](/(?:19|20)\d{2}/);return _0x5820a8?Number[_0x5f0f31(0x358)](_0x5820a8[0x1e8c+0x221*-0x2+-0x1a4a],0x1a36+-0x1*0x10f+-0x191d*0x1):0x5*-0x6cd+0xf00+0x1301;}function bridgeCandidateTitle(_0x5e132a,_0x5d6763){var _0x48603c={_0x5ebb8a:0x2c9,_0x3f5626:0x2fe,_0x10f0e0:0x2a6,_0x3df02e:0x2fe,_0x392fef:0x223},_0x4f0570=_0x354bd9;return bridgeText(_0x5d6763==='tv'?_0x5e132a&&(_0x5e132a[_0x4f0570(_0x48603c._0x5ebb8a)]||_0x5e132a[_0x4f0570(_0x48603c._0x3f5626)+_0x4f0570(0x27d)]):_0x5e132a&&(_0x5e132a[_0x4f0570(_0x48603c._0x10f0e0)]||_0x5e132a[_0x4f0570(_0x48603c._0x3df02e)+_0x4f0570(_0x48603c._0x392fef)]));}function bridgeCandidateYear(_0x149a02,_0xc72498){var _0x3fd551={_0x158cdc:0x357,_0x6060ef:0x2d7,_0x4ac0b1:0x29f},_0x43cddc=_0x354bd9;return bridgeYear(_0xc72498==='tv'?_0x149a02&&_0x149a02[_0x43cddc(_0x3fd551._0x158cdc)+_0x43cddc(_0x3fd551._0x6060ef)]:_0x149a02&&_0x149a02[_0x43cddc(_0x3fd551._0x4ac0b1)+_0x43cddc(0x352)]);}function bridgeSourceSeason(_0x3b7843){var _0x29211e={_0x16fdf1:0x24c,_0x68a04d:0x217,_0x1bb314:0x217,_0x15df16:0x2f2,_0x1db21f:0x2f3,_0x236a49:0x26f,_0x59a113:0x2d1},_0x29bc2c=_0x354bd9,_0x2b7231=bridgeLinkContext(_0x3b7843[_0x29bc2c(_0x29211e._0x16fdf1)])||{},_0x4a6bc5=_0x3b7843[_0x29bc2c(_0x29211e._0x68a04d)]==null?_0x2b7231[_0x29bc2c(_0x29211e._0x1bb314)]==null?_0x2b7231[_0x29bc2c(_0x29211e._0x15df16)+_0x29bc2c(_0x29211e._0x1db21f)]:_0x2b7231[_0x29bc2c(_0x29211e._0x1bb314)]:_0x3b7843[_0x29bc2c(0x217)];if(_0x4a6bc5!=null&&Number[_0x29bc2c(0x359)+'r'](Number(_0x4a6bc5))&&Number(_0x4a6bc5)>=-0x1749*-0x1+0x2*-0x90b+-0x533&&Number(_0x4a6bc5)<=0x188e+-0xb*-0x9c+-0xa4a*0x3)return Number(_0x4a6bc5);var _0x5e8c04=bridgeText(_0x3b7843[_0x29bc2c(0x2a6)])[_0x29bc2c(_0x29211e._0x236a49)](/第\s*([\d零〇一二两三四五六七八九十百]+)\s*季|\bs(?:eason)?\s*(\d{1,2})\b/i);return _0x5e8c04?Number(_0x5e8c04[0x52b+0x10e*-0xf+0x1*0xaa9]||(/^\d+$/[_0x29bc2c(_0x29211e._0x59a113)](_0x5e8c04[0x119f+0x123*0x2+-0x13e4])?_0x5e8c04[0x93*-0x1d+-0x258f+-0x3637*-0x1]:bridgeChineseNumber(_0x5e8c04[0x234c+0x386+-0x26d1])))||-0x6*-0x308+-0x22e3+-0xf*-0x11d:0xd43+0x1b66+-0x5cf*0x7;}function bridgeSourceOriginalTitle(_0xef74fd){var _0x11435a={_0x5f35f8:0x2fe,_0x290443:0x281,_0x502ef7:0x2fe},_0x3b8fe0=_0x354bd9,_0xc50f76=typeof _0xef74fd[_0x3b8fe0(_0x11435a._0x5f35f8)+_0x3b8fe0(_0x11435a._0x290443)]===_0x3b8fe0(0x340)?bridgeText(_0xef74fd[_0x3b8fe0(_0x11435a._0x502ef7)+_0x3b8fe0(_0x11435a._0x290443)])[_0x3b8fe0(0x381)](0x1c42+0x1833+0x3475*-0x1,0x1235+-0x16d1+-0x24*-0x2f):'';return/https?:\/\/|catpawopen:|\/spider\/|\b(?:cookie|token|password|authorization|bearer)\b/i[_0x3b8fe0(0x2d1)](_0xc50f76)?'':_0xc50f76;}function bridgeSourceImdb(_0x4213dc){var _0x44ce83={_0x55145b:0x360,_0x6340af:0x336},_0x1f9241=_0x354bd9,_0x58065d=bridgeText(_0x4213dc[_0x1f9241(0x260)])[_0x1f9241(_0x44ce83._0x55145b)+_0x1f9241(_0x44ce83._0x6340af)]();return/^tt\d{7,10}$/[_0x1f9241(0x2d1)](_0x58065d)?_0x58065d:'';}function bridgeCandidateScore(_0x4c87ba,_0x2a094c,_0x252b55){var _0x2d311d={_0x40068c:0x2c9,_0x2c908c:0x2fe,_0x39eb4d:0x27d,_0x23f88a:0x2a6,_0x1bb20c:0x223,_0x129c5a:0x311,_0x3af37d:0x315,_0x27ec3d:0x333,_0x51bb31:0x338,_0x24831e:0x381,_0x1f2a05:0x2ee,_0x551a15:0x2fb,_0x5d969e:0x250,_0x5f3e6e:0x2a6,_0x4f789c:0x34c,_0x10d7a0:0x2a6,_0x28ef6d:0x2d4},_0x35221f={_0x5992cb:0x2a6},_0x5cdd23=_0x354bd9,_0x32d4f0=_0x252b55==='tv'?[_0x4c87ba&&_0x4c87ba[_0x5cdd23(_0x2d311d._0x40068c)],_0x4c87ba&&_0x4c87ba[_0x5cdd23(_0x2d311d._0x2c908c)+_0x5cdd23(_0x2d311d._0x39eb4d)]]:[_0x4c87ba&&_0x4c87ba[_0x5cdd23(_0x2d311d._0x23f88a)],_0x4c87ba&&_0x4c87ba[_0x5cdd23(_0x2d311d._0x2c908c)+_0x5cdd23(_0x2d311d._0x1bb20c)]],_0x4f894c=_0x4c87ba&&_0x4c87ba[_0x5cdd23(_0x2d311d._0x129c5a)+_0x5cdd23(_0x2d311d._0x3af37d)+'es'],_0x4d1a5b=_0x4f894c&&(_0x4f894c[_0x5cdd23(_0x2d311d._0x27ec3d)]||_0x4f894c[_0x5cdd23(0x297)]);if(Array[_0x5cdd23(_0x2d311d._0x51bb31)](_0x4d1a5b))_0x32d4f0=_0x32d4f0[_0x5cdd23(0x27b)](_0x4d1a5b[_0x5cdd23(_0x2d311d._0x24831e)](0x1*-0x2221+0x1c62+-0x1*-0x5bf,0x1ae6+0xd*-0x2db+0xa57)[_0x5cdd23(_0x2d311d._0x1f2a05)](function(_0x258b2){var _0x2ddca8=_0x5cdd23;return _0x258b2&&_0x258b2[_0x2ddca8(_0x35221f._0x5992cb)];}));var _0x21965b=bridgeYear(_0x2a094c[_0x5cdd23(_0x2d311d._0x551a15)+_0x5cdd23(_0x2d311d._0x5d969e)])||Number(parseMetadataTitle(_0x2a094c[_0x5cdd23(_0x2d311d._0x5f3e6e)],_0x252b55)[_0x5cdd23(_0x2d311d._0x4f789c)]);if(!(metadataTitleMatches(_0x2a094c[_0x5cdd23(_0x2d311d._0x10d7a0)],_0x32d4f0,_0x252b55,_0x21965b)||bridgeSourceOriginalTitle(_0x2a094c)&&metadataTitleMatches(bridgeSourceOriginalTitle(_0x2a094c),_0x32d4f0,_0x252b55,_0x21965b))||_0x4c87ba[_0x5cdd23(0x2d4)+'pe']&&_0x4c87ba[_0x5cdd23(_0x2d311d._0x28ef6d)+'pe']!==_0x252b55)return 0x166*0xd+-0x2693*-0x1+-0x38c1;var _0x3eae0b=0x5*0x5d1+0xa46+0x13*-0x20d,_0xaedaa6=bridgeCandidateYear(_0x4c87ba,_0x252b55);if(_0x21965b&&_0xaedaa6){if(_0x21965b===_0xaedaa6)_0x3eae0b+=-0x1f5a+0x2174+-0x101*0x2;else{if(!(_0x252b55==='tv'&&bridgeSourceSeason(_0x2a094c)>0x249a+-0x15d+0x52*-0x6e&&_0xaedaa6<_0x21965b))return 0x2a*-0xe3+0x57f+0x1fbf;}}return _0x3eae0b;}function bridgeTmdbMatchDetail(_0x4bdc45,_0x512b95,_0x12f7c3){var _0x2aee1a={_0x340778:0x372,_0x11b850:0x311,_0x2143d2:0x315},_0x5e28ce=_0x354bd9;return _0x12f7c3?bridgeReadTmdb(_0x4bdc45[_0x5e28ce(_0x2aee1a._0x340778)+'e']+'/'+_0x4bdc45['id'],{'language':_0x5e28ce(0x341),'append_to_response':_0x5e28ce(_0x2aee1a._0x11b850)+_0x5e28ce(_0x2aee1a._0x2143d2)+'es'},_0x512b95,_0x12f7c3):bridgeTmdbDetail(_0x4bdc45,_0x512b95);}async function bridgeFindTmdb(_0x488d5f,_0x159451,_0x399b71,_0x56efd2){var _0x269122={_0x3b16de:0x2f8,_0x2b39e7:0x275,_0x49f3ce:0x21e,_0x3e2f36:0x372,_0x4712d8:0x35a,_0x2b5881:0x35a,_0x5a7bc7:0x1eb,_0x421845:0x2af,_0x37f677:0x341,_0x141205:0x1f5,_0x5a8667:0x234,_0x37d86c:0x375,_0x1da5c2:0x2a3,_0x40cfc6:0x23c,_0x1fbee6:0x22e,_0x5629d9:0x36a,_0x597536:0x2ee,_0x5af23b:0x261,_0x11443e:0x22e,_0x871f98:0x2a3,_0xab3f24:0x275,_0x50e457:0x275,_0x12d147:0x1ef,_0x28b2c5:0x234,_0x305091:0x375,_0x4bc03b:0x21e,_0x28a4f8:0x214,_0x653b81:0x2ee,_0x13ca24:0x36a,_0x2528f5:0x2a3,_0x49a03f:0x2a3,_0x32cb49:0x2a3,_0x2502dd:0x315,_0x32ab54:0x338,_0x599073:0x297,_0x4ef9f4:0x261,_0x3343d5:0x205,_0x3ec047:0x372,_0xe4230b:0x36a,_0x29e6f6:0x213,_0x14161c:0x298,_0x4b6040:0x2a3,_0x2ad08a:0x2a8,_0x569ecf:0x2f8,_0x5cfa46:0x2a3,_0x38d509:0x2d2,_0x3cfa77:0x275,_0x1802f6:0x261,_0x915074:0x205},_0x3a0b84={_0x166ab8:0x298},_0x48393c={_0x1b139d:0x2a6,_0x128aa9:0x2fb,_0x1f6a37:0x35c,_0xf066bf:0x381,_0x4a0d84:0x253,_0x1f5565:0x2a6,_0x34fa94:0x2a3,_0x5b8469:0x341,_0x3cb535:0x34c,_0x435bc8:0x2b9,_0x441b23:0x1f7,_0x325602:0x34c,_0x205a8e:0x34c,_0x15dbab:0x2c0,_0x22ae0e:0x338,_0x4f25d5:0x297,_0x2c3628:0x1ea,_0x40c6c0:0x234,_0x2daefe:0x375,_0x2729bd:0x2d4},_0x34a2f8={_0x58d064:0x35a,_0x37de9d:0x222,_0x30a30f:0x30f,_0x1139a4:0x262,_0x574ca6:0x381,_0xdc52e9:0x1f5},_0xcb725b={_0x5a96c7:0x2f8},_0x36cf93=_0x354bd9;_0x56efd2=_0x56efd2||{},_0x56efd2[_0x36cf93(0x261)]=_0x36cf93(0x1f9),_0x56efd2[_0x36cf93(_0x269122._0x3b16de)+_0x36cf93(_0x269122._0x2b39e7)]=0x13fa*-0x1+-0x1*0x26ef+0x3ae9;var _0x17072b=Object[_0x36cf93(_0x269122._0x49f3ce)](null),_0x3febe4=0x897+-0x7b*-0x1+0x9*-0x102,_0x2e580b=![];function _0x2492c5(_0x1e8d38){var _0x53940c=_0x36cf93;if(!_0x17072b[_0x1e8d38])return _0x17072b[_0x1e8d38]=!![],_0x56efd2[_0x53940c(_0xcb725b._0x5a96c7)+_0x53940c(0x275)]++,!![];return![];}var _0x5e0c76=_0x488d5f[_0x36cf93(_0x269122._0x3e2f36)+'e']==='tv'?'tv':_0x488d5f[_0x36cf93(0x372)+'e']===_0x36cf93(_0x269122._0x4712d8)?_0x36cf93(0x35a):'',_0x2cf1f0=_0x5e0c76?[_0x5e0c76]:[_0x36cf93(_0x269122._0x2b5881),'tv'],_0x3883a1=Number(_0x488d5f[_0x36cf93(0x2aa)]),_0x4658c4=bridgeSourceImdb(_0x488d5f);if(_0x4658c4)try{var _0x1cf237=await bridgeReadTmdb(_0x36cf93(_0x269122._0x5a7bc7)+_0x4658c4,{'external_source':_0x36cf93(_0x269122._0x421845),'language':_0x36cf93(_0x269122._0x37f677)},_0x159451,_0x399b71),_0x5c5c2e=Object[_0x36cf93(_0x269122._0x49f3ce)](null),_0x44a862=[];_0x2cf1f0[_0x36cf93(_0x269122._0x141205)](function(_0x288160){var _0xc9afa0={_0x18ecde:0x234,_0x48e1b3:0x375,_0x5a47e5:0x2d4,_0x2eedae:0x353,_0x15d282:0x2fb,_0x4824a8:0x250,_0x2fa34c:0x2a6,_0x45e907:0x34c},_0x5579f7=_0x36cf93;(_0x288160===_0x5579f7(_0x34a2f8._0x58d064)?_0x1cf237[_0x5579f7(_0x34a2f8._0x37de9d)+_0x5579f7(_0x34a2f8._0x30a30f)]:_0x1cf237[_0x5579f7(_0x34a2f8._0x1139a4)+'ts'])[_0x5579f7(_0x34a2f8._0x574ca6)](0x1dfe+0x1bb0+-0x39ae,-0x1d53+-0x1d*0x76+0x1*0x2ac5)[_0x5579f7(_0x34a2f8._0xdc52e9)](function(_0x1e1386){var _0x595015=_0x5579f7,_0x5c6810=Number(_0x1e1386&&_0x1e1386['id']),_0x36d077=_0x288160+':'+_0x5c6810;if(!Number[_0x595015(_0xc9afa0._0x18ecde)+_0x595015(_0xc9afa0._0x48e1b3)](_0x5c6810)||_0x5c6810<=-0x1180+-0x303+0x59*0x3b||!bridgeCandidateTitle(_0x1e1386,_0x288160)||_0x1e1386[_0x595015(_0xc9afa0._0x5a47e5)+'pe']&&_0x1e1386[_0x595015(0x2d4)+'pe']!==_0x288160)return;_0x44a862[_0x595015(_0xc9afa0._0x2eedae)](_0x5c6810);var _0x5a8068=_0x2492c5(_0x36d077),_0x41d53c=bridgeCandidateYear(_0x1e1386,_0x288160),_0x1a4502=bridgeYear(_0x488d5f[_0x595015(_0xc9afa0._0x15d282)+_0x595015(_0xc9afa0._0x4824a8)])||Number(parseMetadataTitle(_0x488d5f[_0x595015(_0xc9afa0._0x2fa34c)],_0x288160)[_0x595015(_0xc9afa0._0x45e907)]);if(_0x1a4502&&_0x41d53c&&_0x1a4502!==_0x41d53c&&!(_0x288160==='tv'&&bridgeSourceSeason(_0x488d5f)>0xacf*0x1+0x1877*0x1+0x1*-0x2345&&_0x41d53c<_0x1a4502)){if(_0x5a8068)_0x3febe4++;return;}_0x5c5c2e[_0x36d077]={'id':_0x5c6810,'mediaType':_0x288160,'score':0x64,'year':_0x41d53c,'data':_0x1e1386,'verifiedImdb':_0x4658c4};});});if(_0x5e0c76&&Number[_0x36cf93(_0x269122._0x5a8667)+_0x36cf93(_0x269122._0x37d86c)](_0x3883a1)&&_0x3883a1>-0x2248+-0x3*-0x5ea+-0x2*-0x845&&_0x44a862[_0x36cf93(_0x269122._0x1da5c2)]&&_0x44a862[_0x36cf93(_0x269122._0x40cfc6)](_0x3883a1)<0x1*0x6a3+0x20*-0x11b+0x41b*0x7)return _0x56efd2[_0x36cf93(0x261)]=_0x36cf93(_0x269122._0x1fbee6),null;var _0x31ef4d=Object[_0x36cf93(_0x269122._0x5629d9)](_0x5c5c2e)[_0x36cf93(_0x269122._0x597536)](function(_0x58fadb){return _0x5c5c2e[_0x58fadb];});if(_0x31ef4d[_0x36cf93(0x2a3)]===0xaae*-0x2+0x235a+-0xdfd*0x1){if(Number[_0x36cf93(_0x269122._0x5a8667)+_0x36cf93(_0x269122._0x37d86c)](_0x3883a1)&&_0x3883a1>0x88a*0x1+0x1c9a*-0x1+0x1410&&_0x3883a1!==_0x31ef4d[0x18b4+0x3d7*0x9+-0x3b43*0x1]['id'])return _0x56efd2[_0x36cf93(_0x269122._0x5af23b)]=_0x36cf93(_0x269122._0x11443e),null;return _0x31ef4d[0xd2a+-0x262a+0x280*0xa];}_0x2e580b=_0x31ef4d[_0x36cf93(_0x269122._0x871f98)]>0x46+-0x242+0x1*0x1fd;if(_0x56efd2[_0x36cf93(_0x269122._0x3b16de)+_0x36cf93(_0x269122._0xab3f24)]&&_0x3febe4===_0x56efd2[_0x36cf93(0x2f8)+_0x36cf93(_0x269122._0x50e457)])return _0x56efd2[_0x36cf93(_0x269122._0x5af23b)]=_0x36cf93(0x290),null;}catch(_0x3fab7d){if(Number(_0x3fab7d&&_0x3fab7d[_0x36cf93(_0x269122._0x12d147)+'de'])!==0x2452+-0xcd7+-0x10b*0x15&&Number(_0x3fab7d&&_0x3fab7d[_0x36cf93(0x1ef)+'de'])!==-0x1*0x12cd+-0xe6d+0x215c)throw _0x3fab7d;}if(_0x5e0c76&&Number[_0x36cf93(_0x269122._0x28b2c5)+_0x36cf93(_0x269122._0x305091)](_0x3883a1)&&_0x3883a1>-0xb5a+0x1958+-0xc7*0x12&&!_0x2e580b)try{var _0x5532f7=await bridgeTmdbMatchDetail({'id':_0x3883a1,'mediaType':_0x5e0c76},_0x159451,_0x399b71),_0x3a1689=_0x5532f7&&Number(_0x5532f7['id'])===_0x3883a1?bridgeCandidateScore(_0x5532f7,_0x488d5f,_0x5e0c76):-0xdea*-0x2+-0x86*0x48+0x9dc*0x1;if(_0x3a1689)return{'id':_0x3883a1,'mediaType':_0x5e0c76,'score':_0x3a1689,'year':bridgeCandidateYear(_0x5532f7,_0x5e0c76),'detail':_0x5532f7};}catch(_0x199f36){}var _0x1a1c37=Object[_0x36cf93(_0x269122._0x4bc03b)](null),_0x340497=Object[_0x36cf93(0x21e)](null);await Promise[_0x36cf93(_0x269122._0x28a4f8)](_0x2cf1f0[_0x36cf93(_0x269122._0x653b81)](async function(_0x3444a8){var _0x12ab7c=_0x36cf93,_0x34904d=parseMetadataTitle(_0x488d5f[_0x12ab7c(_0x48393c._0x1b139d)],_0x3444a8,bridgeYear(_0x488d5f[_0x12ab7c(_0x48393c._0x128aa9)+_0x12ab7c(0x250)])),_0x3a8114=_0x34904d[_0x12ab7c(_0x48393c._0x1f6a37)][_0x12ab7c(_0x48393c._0xf066bf)](0x1a0+0x2064+-0xe*0x26e,0x1a01+0x1f1+-0x30*0x95),_0x102a03=bridgeSourceOriginalTitle(_0x488d5f);if(_0x102a03)_0x3a8114=Array[_0x12ab7c(_0x48393c._0x4a0d84)](new Set([_0x3a8114[-0x17*-0x113+-0x9b8+-0xefd],parseMetadataTitle(_0x102a03,_0x3444a8)[_0x12ab7c(_0x48393c._0x1f5565)]]))[_0x12ab7c(0x274)](Boolean);for(var _0x9617a4=-0x8d*0x36+-0x236f+0x412d;_0x9617a4<_0x3a8114[_0x12ab7c(_0x48393c._0x34fa94)];_0x9617a4++){var _0xdf149b={'query':_0x3a8114[_0x9617a4],'language':_0x12ab7c(_0x48393c._0x5b8469),'include_adult':![]};_0x34904d[_0x12ab7c(_0x48393c._0x3cb535)]&&!(_0x3444a8==='tv'&&bridgeSourceSeason(_0x488d5f)>0x1*-0x959+-0x3*0xbba+0x2c88)&&(_0xdf149b[_0x3444a8==='tv'?_0x12ab7c(0x357)+_0x12ab7c(_0x48393c._0x435bc8)+_0x12ab7c(_0x48393c._0x441b23):_0x12ab7c(_0x48393c._0x325602)]=_0x34904d[_0x12ab7c(_0x48393c._0x205a8e)]);var _0x2427df=await bridgeReadTmdb(_0x12ab7c(_0x48393c._0x15dbab)+_0x3444a8,_0xdf149b,_0x159451,_0x399b71),_0x113c69=_0x2427df&&Array[_0x12ab7c(_0x48393c._0x22ae0e)](_0x2427df[_0x12ab7c(0x297)])?_0x2427df[_0x12ab7c(_0x48393c._0x4f25d5)][_0x12ab7c(0x381)](0x153+0x3*0x9f9+-0x1f3e,-0x2386+-0x1123+-0x17*-0x24b):[],_0xf68294=![];for(var _0x376522=-0x15e3+0x2433+0x394*-0x4;_0x376522<_0x113c69[_0x12ab7c(0x2a3)];_0x376522++){var _0x2c0737=_0x113c69[_0x376522];if(!_0x2c0737||typeof _0x2c0737!==_0x12ab7c(_0x48393c._0x2c3628))continue;var _0x3aca4a=Number(_0x2c0737['id']),_0x8529cb=_0x3444a8+':'+_0x3aca4a,_0x2a069d=bridgeCandidateYear(_0x2c0737,_0x3444a8);if(!Number[_0x12ab7c(_0x48393c._0x40c6c0)+_0x12ab7c(_0x48393c._0x2daefe)](_0x3aca4a)||_0x3aca4a<=0x246e*0x1+0x91a*0x1+0xb62*-0x4||_0x2c0737[_0x12ab7c(0x2d4)+'pe']&&_0x2c0737[_0x12ab7c(_0x48393c._0x2729bd)+'pe']!==_0x3444a8)continue;var _0x183c54=_0x2492c5(_0x8529cb);if(_0x34904d[_0x12ab7c(_0x48393c._0x205a8e)]&&_0x2a069d&&Number(_0x34904d[_0x12ab7c(_0x48393c._0x325602)])!==_0x2a069d&&!(_0x3444a8==='tv'&&bridgeSourceSeason(_0x488d5f)>-0xa35+-0x2*0x76d+-0x191*-0x10&&_0x2a069d<Number(_0x34904d[_0x12ab7c(_0x48393c._0x325602)]))){if(_0x183c54)_0x3febe4++;continue;}var _0x503b5f=bridgeCandidateScore(_0x2c0737,_0x488d5f,_0x3444a8);if(_0x503b5f)_0x1a1c37[_0x8529cb]={'id':_0x3aca4a,'mediaType':_0x3444a8,'score':_0x503b5f,'year':_0x2a069d,'data':_0x2c0737},_0xf68294=!![];else _0x340497[_0x8529cb]={'id':_0x3aca4a,'mediaType':_0x3444a8,'year':_0x2a069d};}if(_0xf68294)break;}}));var _0x4f060d=Object[_0x36cf93(_0x269122._0x5629d9)](_0x340497);if(!Object[_0x36cf93(_0x269122._0x13ca24)](_0x1a1c37)[_0x36cf93(_0x269122._0x2528f5)]&&_0x4f060d[_0x36cf93(_0x269122._0x49a03f)]<=-0x58*0x61+-0xd2d+-0x2e87*-0x1)for(var _0xc7a59f=-0x262+-0x1734+0x1996;_0xc7a59f<_0x4f060d[_0x36cf93(_0x269122._0x32cb49)];_0xc7a59f++){var _0x373293=_0x340497[_0x4f060d[_0xc7a59f]],_0x36ce00=await bridgeTmdbMatchDetail(_0x373293,_0x159451,_0x399b71),_0x5e6ad4=_0x36ce00&&_0x36ce00[_0x36cf93(0x311)+_0x36cf93(_0x269122._0x2502dd)+'es'];if(!_0x36ce00||Number(_0x36ce00['id'])!==_0x373293['id']||!bridgeCandidateTitle(_0x36ce00,_0x373293[_0x36cf93(_0x269122._0x3e2f36)+'e'])||!_0x5e6ad4||!Array[_0x36cf93(_0x269122._0x32ab54)](_0x5e6ad4[_0x36cf93(0x333)]||_0x5e6ad4[_0x36cf93(_0x269122._0x599073)]))return _0x56efd2[_0x36cf93(_0x269122._0x4ef9f4)]=_0x36cf93(_0x269122._0x3343d5),null;var _0xd7ddb8=bridgeCandidateScore(_0x36ce00,_0x488d5f,_0x373293[_0x36cf93(0x372)+'e']);if(_0xd7ddb8)_0x1a1c37[_0x4f060d[_0xc7a59f]]={'id':_0x373293['id'],'mediaType':_0x373293[_0x36cf93(_0x269122._0x3e2f36)+'e'],'score':_0xd7ddb8,'year':_0x373293[_0x36cf93(0x34c)]||bridgeCandidateYear(_0x36ce00,_0x373293[_0x36cf93(_0x269122._0x3ec047)+'e']),'detail':_0x36ce00};}var _0x3fdee8=Object[_0x36cf93(_0x269122._0xe4230b)](_0x1a1c37)[_0x36cf93(0x2ee)](function(_0x5b32d2){return _0x1a1c37[_0x5b32d2];})[_0x36cf93(_0x269122._0x29e6f6)](function(_0x7825d9,_0x3b020f){var _0x3d3974=_0x36cf93;return _0x3b020f[_0x3d3974(_0x3a0b84._0x166ab8)]-_0x7825d9[_0x3d3974(0x298)];});if(_0x3fdee8[_0x36cf93(_0x269122._0x1da5c2)]&&(_0x3fdee8[_0x36cf93(_0x269122._0x871f98)]===0xefa+0x2*0xa69+-0x4d*0x77||_0x3fdee8[0xbf*-0x11+-0x10*-0x9d+0x1*0x2df][_0x36cf93(_0x269122._0x14161c)]>_0x3fdee8[-0x14bb+-0xe32+0x2*0x1177][_0x36cf93(_0x269122._0x14161c)]))return _0x3fdee8[-0x25*0x44+0x14b4+0x60*-0x1d];if(_0x3fdee8[_0x36cf93(_0x269122._0x4b6040)]>-0x612+-0xc06+0x1219||_0x2e580b)_0x56efd2[_0x36cf93(_0x269122._0x4ef9f4)]=_0x36cf93(_0x269122._0x2ad08a);else{if(_0x56efd2[_0x36cf93(_0x269122._0x569ecf)+_0x36cf93(0x275)]&&_0x3febe4===_0x56efd2[_0x36cf93(_0x269122._0x569ecf)+_0x36cf93(0x275)])_0x56efd2[_0x36cf93(_0x269122._0x5af23b)]=_0x36cf93(0x290);else{if(_0x4f060d[_0x36cf93(_0x269122._0x5cfa46)]>-0x1c82+0xaa0+-0x8f2*-0x2)_0x56efd2[_0x36cf93(_0x269122._0x4ef9f4)]=_0x36cf93(_0x269122._0x38d509)+'多';else{if(_0x56efd2[_0x36cf93(0x2f8)+_0x36cf93(_0x269122._0x3cfa77)])_0x56efd2[_0x36cf93(_0x269122._0x1802f6)]=_0x36cf93(_0x269122._0x915074);}}}return null;}function bridgeTmdbDetail(_0x2caf14,_0x41cf90){var _0x4c2439={_0x420373:0x372,_0x4ca30c:0x341,_0x5af3c3:0x1ff,_0x1322d1:0x2dc,_0x51e668:0x2a7,_0x34dd3f:0x316,_0x138bf4:0x2f0,_0xc41f07:0x364},_0x217de2=_0x354bd9;return bridgeReadTmdb(_0x2caf14[_0x217de2(_0x4c2439._0x420373)+'e']+'/'+_0x2caf14['id'],{'language':_0x217de2(_0x4c2439._0x4ca30c),'append_to_response':_0x217de2(_0x4c2439._0x5af3c3)+_0x217de2(_0x4c2439._0x1322d1)+_0x217de2(_0x4c2439._0x51e668)+_0x217de2(_0x4c2439._0x34dd3f)+_0x217de2(0x34f)+_0x217de2(_0x4c2439._0x138bf4)+_0x217de2(0x259),'include_image_language':_0x217de2(_0x4c2439._0xc41f07)+'ll'},_0x41cf90);}function bridgeTmdbPath(_0x3ee8ed){var _0x1d17c1=_0x354bd9,_0x1c8f71=bridgeText(_0x3ee8ed);return/^\/[A-Za-z0-9_-]+\.(?:jpg|jpeg|png|webp)$/i[_0x1d17c1(0x2d1)](_0x1c8f71)?_0x1c8f71:'';}function bridgeTmdbImage(_0x384d24){var _0x3cb483={_0x21c9d6:0x318,_0x196ba4:0x2ba,_0x42915f:0x236,_0x56a94e:0x2e5},_0x410ea2=_0x354bd9,_0xac3580=bridgeTmdbPath(_0x384d24);return _0xac3580?_0x410ea2(_0x3cb483._0x21c9d6)+_0x410ea2(_0x3cb483._0x196ba4)+_0x410ea2(0x350)+_0x410ea2(_0x3cb483._0x42915f)+_0x410ea2(_0x3cb483._0x56a94e)+_0xac3580:'';}function bridgeNativeEligible(_0x4ff0cb){var _0x407804={_0x5eb698:0x328,_0x3140ed:0x2e6,_0x591720:0x25a,_0x1e5c0f:0x338,_0x5d7b13:0x25f,_0xa782e2:0x2a6,_0x385e08:0x2a6,_0x37a01f:0x24c,_0x269bbb:0x2d1,_0x5a29ad:0x380,_0x4005e3:0x304,_0x208fb7:0x30c,_0x10a578:0x229,_0x454de1:0x221,_0xc6a40e:0x37b,_0x45885a:0x239,_0x46b289:0x292,_0x11b58d:0x2d1,_0x4dc929:0x20b,_0xcc015c:0x281},_0x1e57d2=_0x354bd9;if(!_0x4ff0cb||_0x4ff0cb[_0x1e57d2(0x37b)]!==_0x1e57d2(_0x407804._0x5eb698)||_0x4ff0cb[_0x1e57d2(_0x407804._0x3140ed)+_0x1e57d2(0x257)]===!![]||_0x4ff0cb[_0x1e57d2(_0x407804._0x591720)]===!![]||Array[_0x1e57d2(_0x407804._0x1e5c0f)](_0x4ff0cb[_0x1e57d2(0x206)+'ms'])||_0x4ff0cb[_0x1e57d2(_0x407804._0x5d7b13)]!=null||!bridgeText(_0x4ff0cb[_0x1e57d2(_0x407804._0xa782e2)])||bridgeText(_0x4ff0cb[_0x1e57d2(_0x407804._0x385e08)])[_0x1e57d2(0x2a3)]>-0x154b+0x87b*-0x2+0x175*0x1d)return![];var _0x55b063=bridgeLinkContext(_0x4ff0cb[_0x1e57d2(_0x407804._0x37a01f)]);if(!_0x55b063||!/^(?:vod|tvbox-vod)$/[_0x1e57d2(_0x407804._0x269bbb)](_0x55b063[_0x1e57d2(_0x407804._0x5a29ad)])||_0x55b063[_0x1e57d2(0x21f)+_0x1e57d2(_0x407804._0x4005e3)]!=null||_0x55b063[_0x1e57d2(_0x407804._0x208fb7)+_0x1e57d2(_0x407804._0x10a578)]!=null||BRIDGE_REX_PROFILES?.[_0x1e57d2(0x31c)+_0x1e57d2(_0x407804._0x454de1)](_0x55b063,_0x4ff0cb)||/^(?:audio|music|live|song|album|albumList|playlist)$/[_0x1e57d2(0x2d1)](bridgeText(_0x4ff0cb[_0x1e57d2(0x372)+'e'])))return![];if(BRIDGE_REX_PROFILES?.[_0x1e57d2(_0x407804._0xc6a40e)](_0x55b063,_0x4ff0cb)===_0x1e57d2(_0x407804._0x45885a))return!![];var _0x1faa52=bridgeSiteModule(_0x55b063[_0x1e57d2(_0x407804._0x46b289)]);return!/听书|有声|音乐|儿歌|童谣|电台|广播|直播|audiobook|radio|music|nursery(?:\s+rhymes?)?/i[_0x1e57d2(_0x407804._0x11b58d)](bridgeText(_0x55b063[_0x1e57d2(_0x407804._0x4dc929)+_0x1e57d2(_0x407804._0xcc015c)])+'\x20'+bridgeText(_0x1faa52&&_0x1faa52[_0x1e57d2(0x2a6)]));}function bridgeNativeKey(_0x1dbc90){var _0x5d89e2={_0x37cb14:0x2a6,_0x31eab4:0x372,_0x462852:0x2fb,_0x2d7fde:0x250,_0x224159:0x2aa,_0x59a77:0x353},_0x541d1f=_0x354bd9,_0x5ae489=[_0x1dbc90[_0x541d1f(_0x5d89e2._0x37cb14)],_0x1dbc90[_0x541d1f(_0x5d89e2._0x31eab4)+'e']||'',bridgeYear(_0x1dbc90[_0x541d1f(_0x5d89e2._0x462852)+_0x541d1f(_0x5d89e2._0x2d7fde)]),bridgeSourceSeason(_0x1dbc90),bridgeText(_0x1dbc90[_0x541d1f(_0x5d89e2._0x224159)])],_0x2582c1=bridgeSourceImdb(_0x1dbc90),_0xb78ad=bridgeSourceOriginalTitle(_0x1dbc90);if(_0x2582c1||_0xb78ad)_0x5ae489[_0x541d1f(_0x5d89e2._0x59a77)]([_0x2582c1,_0xb78ad]);return JSON[_0x541d1f(0x28a)+'y'](_0x5ae489);}function bridgeValidNativeEntry(_0x4a4304){var _0x52af84={_0x343c6b:0x285,_0x1da746:0x2a3,_0x54b478:0x340,_0x57e869:0x2bc,_0x63eb6e:0x2a3,_0x211627:0x209,_0x468792:0x272,_0x25de7c:0x37e,_0x4cc3fb:0x272,_0x1f74fd:0x37e,_0x33f36d:0x1f4,_0x3f0b82:0x1f4,_0x406b64:0x2bc,_0x15d74c:0x2a3,_0x385037:0x340,_0x5aed9a:0x23c,_0x39f82e:0x2d1,_0x57e90d:0x2a3,_0x2b2509:0x338,_0x43dc12:0x340,_0x8c5de7:0x340,_0x1d1bf1:0x234,_0x57e4db:0x375,_0x4497ed:0x2aa,_0x27222c:0x2d1,_0x26d5fe:0x37b,_0x8248ef:0x372,_0x40d65a:0x2a6,_0x32dd8e:0x20f,_0x44c7fc:0x366,_0x2e0055:0x24f,_0x4dd7e6:0x2fb,_0x1dc325:0x373,_0x75e7ec:0x302,_0x32ad47:0x2c4,_0x8f5078:0x340,_0x191c4d:0x2a3,_0x56faa7:0x373,_0xfbf144:0x302,_0x23e23f:0x340,_0x5e518a:0x373,_0x1af486:0x2a3,_0x52e71c:0x2fb,_0x4e7bff:0x250,_0x15d83e:0x2fb,_0x34193d:0x2a3,_0x3af213:0x278},_0x5469f0={_0x345803:0x2d1},_0x277f7d={_0x1bdb14:0x23c},_0x16022a=_0x354bd9;try{if(!_0x4a4304||typeof _0x4a4304[_0x16022a(0x285)]!==_0x16022a(0x340)||_0x4a4304[_0x16022a(_0x52af84._0x343c6b)][_0x16022a(_0x52af84._0x1da746)]>0x2503*0x1+-0x426+-0x18dd||/https?:\/\/|catpawopen:|\/bridge\/|\/spider\//i[_0x16022a(0x2d1)](_0x4a4304[_0x16022a(_0x52af84._0x343c6b)])||typeof _0x4a4304[_0x16022a(0x2bc)]!==_0x16022a(_0x52af84._0x54b478)||_0x4a4304[_0x16022a(_0x52af84._0x57e869)][_0x16022a(_0x52af84._0x63eb6e)]>0xc7d*0x3+-0x45e+-0x1119||!Number[_0x16022a(_0x52af84._0x211627)](_0x4a4304[_0x16022a(_0x52af84._0x468792)+'t'])||_0x4a4304[_0x16022a(_0x52af84._0x468792)+'t']<=Date[_0x16022a(_0x52af84._0x25de7c)]()||_0x4a4304[_0x16022a(_0x52af84._0x4cc3fb)+'t']>Date[_0x16022a(_0x52af84._0x1f74fd)]()+(-0x13102*-0x2+-0x80d57+-0xa3f33*-0x1))return![];var _0x496c92=JSON[_0x16022a(_0x52af84._0x33f36d)](_0x4a4304[_0x16022a(0x285)]),_0x245380=JSON[_0x16022a(_0x52af84._0x3f0b82)](_0x4a4304[_0x16022a(_0x52af84._0x406b64)]);if(!Array[_0x16022a(0x338)](_0x496c92)||_0x496c92[_0x16022a(_0x52af84._0x15d74c)]!==0xd67*0x1+-0x26eb+0x1*0x1989&&_0x496c92[_0x16022a(_0x52af84._0x63eb6e)]!==0x1a4f+-0x8ed*0x1+-0x1*0x115c||typeof _0x496c92[0xa58+0x72*-0x1d+0x292]!==_0x16022a(_0x52af84._0x385037)||!_0x496c92[-0x2409+0x375*0x9+0x4ec]||_0x496c92[-0xbca+0x14bd*-0x1+0x1*0x2087][_0x16022a(0x2a3)]>0xfc2+0x456+-0x1018||['',_0x16022a(0x35a),'tv'][_0x16022a(_0x52af84._0x5aed9a)](_0x496c92[-0x13c8+0x1*0x259+0x1170])<-0x2583+0x257+0x232c||!Number[_0x16022a(0x359)+'r'](_0x496c92[-0x958*-0x2+0x39*-0x91+-0x489*-0x3])||_0x496c92[-0xf*0x1ba+0x1135+0x8b3]<-0x1*-0xb46+0x970*-0x1+0x2*-0xeb||_0x496c92[0x26c4+0xc83*-0x3+-0x139]>0x1c7c+0x19fa+-0x2e43||!Number[_0x16022a(0x359)+'r'](_0x496c92[0x5*-0x383+0x21*-0xdc+0x2dee])||_0x496c92[-0x1*-0x146f+0x1c72+-0x30de]<0x2b+-0x1f50+-0x1f25*-0x1||_0x496c92[0xaef*-0x3+-0x7*-0x3+0x15*0x18f]>0x252e+-0x1c7*0xd+-0x1f*0x71||typeof _0x496c92[0x5e6*-0x1+0x2171*0x1+0x1b*-0x105]!==_0x16022a(0x340)||!/^(?:[1-9]\d{0,14})?$/[_0x16022a(_0x52af84._0x39f82e)](_0x496c92[0x2*-0x1f7+-0x117e+0x1570]))return![];if(_0x496c92[_0x16022a(_0x52af84._0x57e90d)]===0x262c*0x1+-0x2337*-0x1+-0x7*0xa7b&&(!Array[_0x16022a(_0x52af84._0x2b2509)](_0x496c92[-0x1*0x260b+-0x1672+-0xa*-0x60d])||_0x496c92[-0x2317*-0x1+0x43*-0x11+-0x1e9f][_0x16022a(_0x52af84._0x15d74c)]!==0x2*-0x470+-0x2ad+0x1*0xb8f||typeof _0x496c92[-0xb23*0x1+0x11c3+-0x69b][0x4a*-0x11+-0x8b9*-0x3+-0x1541]!==_0x16022a(_0x52af84._0x43dc12)||!/^(?:tt\d{7,10})?$/[_0x16022a(0x2d1)](_0x496c92[-0x28*0x61+0x2a1+0x124*0xb][-0x1*-0x4a3+-0x842+-0x39f*-0x1])||typeof _0x496c92[0x1*-0x1d79+0x1*0x1196+0xbe8][-0x2403+0xd*0x86+0x1*0x1d36]!==_0x16022a(_0x52af84._0x8c5de7)||_0x496c92[-0xcf5+-0x2288+-0x17c1*-0x2][-0x2a*-0x70+0x3b2*-0x8+0x5*0x23d][_0x16022a(_0x52af84._0x63eb6e)]>-0x1*0x236b+0x13c1+0x11aa||bridgeSourceOriginalTitle({'originalTitle':_0x496c92[-0x2*-0xe73+0x17ad+0x7*-0x782][0x99d+-0x63d+-0x35f]})!==_0x496c92[0x6cc+-0x1271+-0x5d5*-0x2][-0x11dd*-0x1+-0x2304+0x1128]))return![];if(!_0x245380||_0x245380[_0x16022a(0x37b)]!==_0x16022a(0x348)||!Number[_0x16022a(_0x52af84._0x1d1bf1)+_0x16022a(_0x52af84._0x57e4db)](_0x245380['id'])||_0x245380['id']<=-0xa2*0xc+-0x3*-0x33d+-0x21f||_0x245380['id']!==_0x245380[_0x16022a(_0x52af84._0x4497ed)]||!/^(?:movie|tv)$/[_0x16022a(_0x52af84._0x27222c)](_0x245380[_0x16022a(0x372)+'e'])||_0x496c92[0x10*-0x58+-0x1924+-0x20b*-0xf]&&_0x496c92[-0x622+0xb15+-0x4f2]!==_0x245380[_0x16022a(0x372)+'e'])return![];var _0x1329ba=['id',_0x16022a(0x2aa),_0x16022a(_0x52af84._0x26d5fe),_0x16022a(_0x52af84._0x8248ef)+'e',_0x16022a(_0x52af84._0x40d65a),_0x16022a(_0x52af84._0x32dd8e)+'th',_0x16022a(_0x52af84._0x44c7fc)+_0x16022a(_0x52af84._0x2e0055),_0x16022a(_0x52af84._0x4dd7e6)+_0x16022a(0x250),_0x16022a(_0x52af84._0x1dc325)+_0x16022a(_0x52af84._0x75e7ec),_0x16022a(_0x52af84._0x32ad47)];if(Object[_0x16022a(0x36a)](_0x245380)[_0x16022a(0x2e8)](function(_0x469095){var _0x47207e=_0x16022a;return _0x1329ba[_0x47207e(_0x277f7d._0x1bdb14)](_0x469095)<-0x1*0x21ee+0x132*0x19+0x40c;}))return![];if(!bridgeText(_0x245380[_0x16022a(0x2a6)])||typeof _0x245380[_0x16022a(0x2a6)]!==_0x16022a(_0x52af84._0x8f5078)||_0x245380[_0x16022a(0x2a6)][_0x16022a(_0x52af84._0x191c4d)]>-0xf8*-0x26+0xb43*-0x3+-0x107||typeof _0x245380[_0x16022a(_0x52af84._0x56faa7)+_0x16022a(_0x52af84._0xfbf144)]!==_0x16022a(_0x52af84._0x23e23f)||_0x245380[_0x16022a(_0x52af84._0x5e518a)+_0x16022a(_0x52af84._0x75e7ec)][_0x16022a(_0x52af84._0x1af486)]>-0x233+0xc5*-0x27+-0x1*-0x2836||typeof _0x245380[_0x16022a(_0x52af84._0x52e71c)+_0x16022a(_0x52af84._0x4e7bff)]!==_0x16022a(_0x52af84._0x43dc12)||_0x245380[_0x16022a(_0x52af84._0x15d83e)+_0x16022a(_0x52af84._0x4e7bff)][_0x16022a(_0x52af84._0x34193d)]>0x79*0xb+0x1d3e+-0x2251||_0x245380[_0x16022a(_0x52af84._0x32ad47)]!=null&&!(_0x245380[_0x16022a(_0x52af84._0x32ad47)]>-0x955*-0x2+-0x1bc5+0x91b&&_0x245380[_0x16022a(_0x52af84._0x32ad47)]<=-0x1d5e*-0x1+0x40+-0xeca*0x2))return![];return[_0x16022a(_0x52af84._0x32dd8e)+'th',_0x16022a(_0x52af84._0x44c7fc)+_0x16022a(_0x52af84._0x2e0055)][_0x16022a(_0x52af84._0x3af213)](function(_0x3d7969){var _0xdcb8f3=_0x16022a;return typeof _0x245380[_0x3d7969]===_0xdcb8f3(0x340)&&(_0x245380[_0x3d7969]===''||bridgeTmdbPath(_0x245380[_0x3d7969])||/^https:\/\/image\.tmdb\.org\/t\/p\/(?:w500|w780)\/[A-Za-z0-9_-]+\.(?:jpg|jpeg|png|webp)$/i[_0xdcb8f3(_0x5469f0._0x345803)](_0x245380[_0x3d7969]));});}catch(_0x194d6b){return![];}}function bridgeCachedNative(_0x5af0cb){var _0x653cca={_0x215efc:0x272,_0x1a5435:0x37e,_0x19fecd:0x2bc},_0xa75f3d=_0x354bd9,_0x2a1d7f=bridgeNativeKey(_0x5af0cb),_0x36cb0f=BRIDGE_TMDB_NATIVE_CACHE[_0x2a1d7f];if(_0x36cb0f&&_0x36cb0f[_0xa75f3d(_0x653cca._0x215efc)+'t']>Date[_0xa75f3d(_0x653cca._0x1a5435)]())return JSON[_0xa75f3d(0x1f4)](_0x36cb0f[_0xa75f3d(_0x653cca._0x19fecd)]);if(_0x36cb0f)delete BRIDGE_TMDB_NATIVE_CACHE[_0x2a1d7f];return undefined;}function bridgeCacheNative(_0x42d8cc,_0x2263f5,_0x53a008){var _0x46c7eb={_0x4f6253:0x28a,_0x570291:0x2a3,_0x31e66a:0x2a3,_0x4f64fb:0x37e,_0x26a217:0x2a3,_0x572c6c:0x36a,_0x1fbc44:0x1f5,_0x5b8f54:0x261,_0x4f6ce6:0x261,_0x2f84de:0x2f8,_0x2f3012:0x275,_0x211199:0x2a3,_0x1af066:0x36a,_0x4be0e9:0x2bc,_0x2f96f5:0x2a3},_0x201141={_0x4754fe:0x272,_0x4bfa22:0x2a3,_0x18f5dc:0x2a3},_0x5a9695=_0x354bd9,_0x3aaecb=JSON[_0x5a9695(_0x46c7eb._0x4f6253)+'y'](_0x2263f5);if(_0x42d8cc[_0x5a9695(_0x46c7eb._0x570291)]>-0x1*-0x22eb+-0xf31+-0xbba||_0x3aaecb[_0x5a9695(_0x46c7eb._0x31e66a)]>-0xf98*0x2+-0x2245*-0x1+0xceb)return;var _0x5f2b9a=Date[_0x5a9695(_0x46c7eb._0x4f64fb)](),_0x28e0f6=_0x42d8cc[_0x5a9695(_0x46c7eb._0x26a217)]+_0x3aaecb[_0x5a9695(0x2a3)];Object[_0x5a9695(_0x46c7eb._0x572c6c)](BRIDGE_TMDB_NATIVE_CACHE)[_0x5a9695(_0x46c7eb._0x1fbc44)](function(_0x277697){var _0x29bdad=_0x5a9695,_0x5d8959=BRIDGE_TMDB_NATIVE_CACHE[_0x277697];if(_0x277697===_0x42d8cc||_0x5d8959[_0x29bdad(_0x201141._0x4754fe)+'t']<=_0x5f2b9a)delete BRIDGE_TMDB_NATIVE_CACHE[_0x277697];else _0x28e0f6+=_0x277697[_0x29bdad(_0x201141._0x4bfa22)]+_0x5d8959[_0x29bdad(0x2bc)][_0x29bdad(_0x201141._0x18f5dc)];}),BRIDGE_TMDB_NATIVE_CACHE[_0x42d8cc]={'json':_0x3aaecb,'expiresAt':_0x5f2b9a+(_0x2263f5?-0x659b+0x1ab*0x95+0x400f4:0x62cc*0x2+0x86*0x163+-0x10a3a)};!_0x2263f5&&_0x53a008&&(BRIDGE_TMDB_NATIVE_CACHE[_0x42d8cc][_0x5a9695(_0x46c7eb._0x5b8f54)]=_0x53a008[_0x5a9695(_0x46c7eb._0x4f6ce6)],BRIDGE_TMDB_NATIVE_CACHE[_0x42d8cc][_0x5a9695(_0x46c7eb._0x2f84de)+_0x5a9695(_0x46c7eb._0x2f3012)]=_0x53a008[_0x5a9695(_0x46c7eb._0x2f84de)+_0x5a9695(_0x46c7eb._0x2f3012)]);while(Object[_0x5a9695(0x36a)](BRIDGE_TMDB_NATIVE_CACHE)[_0x5a9695(_0x46c7eb._0x211199)]>-0x1949*-0x1+-0x833+-0x1096||_0x28e0f6>(-0x7d9+-0x2cd*0x5+-0x2*-0xb2d)*(-0x1a*-0xcd+-0x9d*-0x2+-0x6*0x302)){var _0x3f5a01=Object[_0x5a9695(_0x46c7eb._0x1af066)](BRIDGE_TMDB_NATIVE_CACHE)[0x2*0x823+0x963*-0x3+0xbe3];_0x28e0f6-=_0x3f5a01[_0x5a9695(_0x46c7eb._0x26a217)]+BRIDGE_TMDB_NATIVE_CACHE[_0x3f5a01][_0x5a9695(_0x46c7eb._0x4be0e9)][_0x5a9695(_0x46c7eb._0x2f96f5)],delete BRIDGE_TMDB_NATIVE_CACHE[_0x3f5a01];}if(_0x2263f5)bridgePersistTmdbShared();}async function bridgeNativeItem(_0x305c0e,_0x46874e,_0x3d22d3){var _0x5b8843={_0x3276d6:0x37e,_0x2c3276:0x22f,_0x29a37d:0x2fb,_0x19638b:0x2a6,_0x7196b0:0x372,_0x322f9c:0x34c,_0x23bcd2:0x34c,_0x13476c:0x372,_0x231e88:0x261,_0x4ead4d:0x290,_0x521a39:0x351,_0x1f67df:0x247,_0x1e9a52:0x341,_0x266f10:0x1ec,_0x442448:0x229,_0x2ac624:0x210,_0x2c63cd:0x261,_0x2b82de:0x374,_0x41d81d:0x345,_0x464f98:0x2f1,_0x36e654:0x362,_0x308d63:0x263,_0x2d2ff0:0x372,_0x5a8a75:0x378,_0x5ef999:0x1f8,_0x5d131d:0x366,_0x5d5e41:0x372,_0x577868:0x357,_0x654f49:0x29f,_0x270fc0:0x352,_0x580ddd:0x381,_0x594ea4:0x34d,_0x132eaa:0x32f,_0x318429:0x2c4},_0x52a969=_0x354bd9,_0x583b3e=bridgeNativeKey(_0x305c0e),_0xecba64=bridgeCachedNative(_0x305c0e);if(_0xecba64!==undefined)return _0xecba64;if(Date[_0x52a969(_0x5b8843._0x3276d6)]()>=_0x46874e[_0x52a969(_0x5b8843._0x2c3276)+'At'])return null;var _0x5dd4cc=await bridgeFindTmdb(_0x305c0e,_0x46874e[_0x52a969(_0x5b8843._0x2c3276)+'At'],_0x46874e,_0x3d22d3);if(!_0x5dd4cc)return bridgeCacheNative(_0x583b3e,null,_0x3d22d3),null;var _0x28920f=bridgeYear(_0x305c0e[_0x52a969(_0x5b8843._0x29a37d)+_0x52a969(0x250)])||Number(parseMetadataTitle(_0x305c0e[_0x52a969(_0x5b8843._0x19638b)],_0x5dd4cc[_0x52a969(_0x5b8843._0x7196b0)+'e'])[_0x52a969(_0x5b8843._0x322f9c)]);if(_0x28920f&&_0x5dd4cc[_0x52a969(_0x5b8843._0x23bcd2)]&&_0x28920f!==_0x5dd4cc[_0x52a969(_0x5b8843._0x322f9c)]){var _0x46d836=bridgeSourceSeason(_0x305c0e);if(_0x5dd4cc[_0x52a969(_0x5b8843._0x13476c)+'e']!=='tv'||_0x46d836<=0x1401+0x116*-0x2+0x4*-0x475){if(_0x3d22d3)_0x3d22d3[_0x52a969(_0x5b8843._0x231e88)]=_0x52a969(_0x5b8843._0x4ead4d);return null;}var _0x211721=await bridgeReadTmdb(_0x52a969(_0x5b8843._0x521a39)+_0x5dd4cc['id']+_0x52a969(_0x5b8843._0x1f67df)+_0x46d836,{'language':_0x52a969(_0x5b8843._0x1e9a52)},_0x46874e[_0x52a969(_0x5b8843._0x2c3276)+'At'],_0x46874e);if(Number(_0x211721[_0x52a969(_0x5b8843._0x266f10)+_0x52a969(_0x5b8843._0x442448)])!==_0x46d836||bridgeYear(_0x211721[_0x52a969(_0x5b8843._0x2ac624)])!==_0x28920f){if(_0x3d22d3)_0x3d22d3[_0x52a969(_0x5b8843._0x2c63cd)]=_0x52a969(_0x5b8843._0x2b82de);return null;}}if(Date[_0x52a969(0x37e)]()>=_0x46874e[_0x52a969(0x22f)+'At'])return null;var _0x1cf220=_0x5dd4cc[_0x52a969(_0x5b8843._0x41d81d)]||_0x5dd4cc[_0x52a969(_0x5b8843._0x464f98)];if(!_0x1cf220||Number(_0x1cf220['id'])!==_0x5dd4cc['id']||!_0x5dd4cc[_0x52a969(_0x5b8843._0x36e654)+_0x52a969(_0x5b8843._0x308d63)]&&!bridgeCandidateScore(_0x1cf220,_0x305c0e,_0x5dd4cc[_0x52a969(0x372)+'e']))return null;var _0x1c66b9={'id':_0x5dd4cc['id'],'tmdbId':_0x5dd4cc['id'],'type':_0x52a969(0x348),'mediaType':_0x5dd4cc[_0x52a969(_0x5b8843._0x2d2ff0)+'e'],'title':bridgeCandidateTitle(_0x1cf220,_0x5dd4cc[_0x52a969(_0x5b8843._0x2d2ff0)+'e'])[_0x52a969(0x381)](0xfe0+0x1*-0x162+0xe*-0x109,-0x154b+-0x12ed+0x2*0x151c),'posterPath':bridgeTmdbPath(_0x1cf220[_0x52a969(_0x5b8843._0x5a8a75)+_0x52a969(_0x5b8843._0x5ef999)]),'backdropPath':bridgeTmdbPath(_0x1cf220[_0x52a969(_0x5b8843._0x5d131d)+_0x52a969(0x2ea)]),'releaseDate':bridgeText(_0x5dd4cc[_0x52a969(_0x5b8843._0x5d5e41)+'e']==='tv'?_0x1cf220[_0x52a969(_0x5b8843._0x577868)+_0x52a969(0x2d7)]:_0x1cf220[_0x52a969(_0x5b8843._0x654f49)+_0x52a969(_0x5b8843._0x270fc0)])[_0x52a969(0x381)](-0xa34+-0x1227+0x11*0x1ab,0x1bd0+-0x172a+0x243*-0x2),'description':bridgeText(_0x1cf220[_0x52a969(0x2e0)])[_0x52a969(_0x5b8843._0x580ddd)](0x1*-0x266f+0x3*0xcb9+0x44,0x3b*0x4d+-0xed4+0x515)},_0x37ccdd=Number(_0x1cf220[_0x52a969(_0x5b8843._0x594ea4)+_0x52a969(_0x5b8843._0x132eaa)]);if(_0x37ccdd>0x2100+0x3b*-0x2+-0x208a&&_0x37ccdd<=-0xbdf+-0x211d+0xf02*0x3)_0x1c66b9[_0x52a969(_0x5b8843._0x318429)]=_0x37ccdd;return bridgeCacheNative(_0x583b3e,_0x1c66b9),_0x1c66b9;}async function bridgeNativeItems(_0x4c06ad,_0x2a857d){var _0x2c0b2e={_0x4ebac3:0x31c,_0x47c603:0x221,_0x613bde:0x2a3,_0x4f2642:0x264,_0x4767f0:0x381,_0x41cc6f:0x2be,_0x212433:0x26a,_0x393424:0x37e,_0xe1873b:0x1f5,_0x16e311:0x214,_0x1642cb:0x32c,_0x245f71:0x213,_0x1e76a8:0x1fb,_0x349e5b:0x334,_0x12e1d1:0x310,_0x396849:0x274,_0x13c4f3:0x2a3,_0x156f1e:0x28e},_0x2dc343={_0x511931:0x37b},_0x4cb2c0={_0x26675d:0x2a3,_0x29432d:0x355,_0x4c50f9:0x37e,_0x49ac22:0x22f,_0xeeefba:0x240,_0x21124e:0x261,_0x30223a:0x355,_0x4a51ba:0x240,_0x2d4c07:0x227,_0x75e7b2:0x28b,_0x203577:0x2bf,_0x2ee9f4:0x207,_0x56b02f:0x1fa,_0x532651:0x355,_0x363a5a:0x382,_0x493ca6:0x2b7,_0x49141f:0x2d1,_0x385b38:0x2bf,_0x58cf58:0x203,_0x249f80:0x1ef},_0x1feedf={_0x39dd23:0x241,_0x4b14ab:0x268,_0x3cd4db:0x28b,_0x28791a:0x339,_0x494b6c:0x240,_0x20dcf3:0x353},_0x2f7aad={_0x46b1b2:0x2ed,_0x594b2c:0x240,_0xea7827:0x20f,_0x424787:0x242,_0x511722:0x24f,_0x5a16c9:0x242,_0x4b09c5:0x334,_0x5d09f6:0x23e,_0x2f8178:0x24f,_0x3a07c4:0x24f},_0x4cd152={_0x5a7e56:0x1f9,_0x219832:0x205,_0x5c1966:0x290,_0xcbea1:0x2d2,_0x2e8841:0x22e,_0x3fec30:0x374,_0x5caec7:0x355,_0x439689:0x2a9,_0x80ddd:0x23c,_0x29dcc7:0x261,_0x53ca3f:0x2a9,_0x4bfe71:0x32c,_0x42f843:0x2f8,_0x4ee16e:0x275},_0x349d22=_0x354bd9;_0x4c06ad=BRIDGE_REX_PROFILES?.[_0x349d22(0x28f)](_0x4c06ad,_0x2a857d)||_0x4c06ad;if(BRIDGE_REX_PROFILES?.[_0x349d22(_0x2c0b2e._0x4ebac3)+_0x349d22(_0x2c0b2e._0x47c603)](_0x2a857d))return _0x4c06ad;var _0x6210a=bridgeTmdbEnabled(_0x2a857d),_0x31ec63=bridgeDetailPreference(_0x4c06ad,_0x6210a);if(!_0x6210a||!_0x4c06ad[_0x349d22(_0x2c0b2e._0x613bde)])return _0x31ec63;bridgeTmdbLog(_0x349d22(0x322),{'moduleVersion':bridgeText(WidgetMetadata[_0x349d22(_0x2c0b2e._0x4f2642)])[_0x349d22(_0x2c0b2e._0x4767f0)](-0x509*0x6+-0xb93+0x1*0x29c9,0x47d*-0x7+-0x19*0x37+0x627*0x6),'itemCount':_0x4c06ad[_0x349d22(_0x2c0b2e._0x613bde)],'nativeApi':bridgeHasTmdb(),'scriptTimers':bridgeHasTimers()});if(!bridgeHasTmdb())return bridgeTmdbLog(_0x349d22(_0x2c0b2e._0x41cc6f),{'reason':_0x349d22(0x2da)+_0x349d22(_0x2c0b2e._0x212433),'itemCount':_0x4c06ad[_0x349d22(_0x2c0b2e._0x613bde)]}),_0x31ec63;BRIDGE_TMDB_NATIVE_ACTIVE++;try{var _0x53085b=_0x31ec63[_0x349d22(_0x2c0b2e._0x4767f0)](),_0x49d95a=0x84e*-0x2+0x67f*-0x6+0x3796,_0x476561=[],_0x1a2631=[],_0x3725ba=Date[_0x349d22(_0x2c0b2e._0x393424)](),_0x3a25bb={'deadlineAt':_0x3725ba+BRIDGE_TMDB_NATIVE_WAIT_MS,'remaining':BRIDGE_TMDB_NATIVE_REQUEST_LIMIT},_0x5d70dc={'eligibleCount':0x0,'cachedCount':0x0,'matchedCount':0x0,'noMatchCount':0x0,'timeoutCount':0x0,'failedCount':0x0,'errorCode':'','statusCode':0x0},_0xd5274=bridgePreferenceScope(serverFromParams(_0x2a857d));function _0x479ab7(_0x3fdf30,_0x21334e){var _0x4e3b19=_0x349d22,_0x5d6287=[_0x4e3b19(_0x4cd152._0x5a7e56),_0x4e3b19(_0x4cd152._0x219832),_0x4e3b19(_0x4cd152._0x5c1966),_0x4e3b19(0x2a8),_0x4e3b19(_0x4cd152._0xcbea1)+'多',_0x4e3b19(_0x4cd152._0x2e8841),_0x4e3b19(_0x4cd152._0x3fec30),_0x4e3b19(_0x4cd152._0x5caec7),_0x4e3b19(0x382),_0x4e3b19(_0x4cd152._0x439689)],_0x40f938=_0x5d6287[_0x4e3b19(_0x4cd152._0x80ddd)](_0x21334e&&_0x21334e[_0x4e3b19(_0x4cd152._0x29dcc7)])>=0x2607+-0xd9a+-0x186d?_0x21334e[_0x4e3b19(0x261)]:_0x4e3b19(_0x4cd152._0x53ca3f);_0x1a2631[_0x4e3b19(0x353)]({'row':_0x3fdf30+(0x1*0x114e+0x71*-0x42+0xbd5),'reason':_0x40f938,'candidateCount':Math[_0x4e3b19(_0x4cd152._0x4bfe71)](0x20e8+0x45d*0x7+-0x3f23,Math[_0x4e3b19(0x28e)](0x6*-0x5e7+0x3*-0xbf5+-0xed*-0x4d,Number(_0x21334e&&_0x21334e[_0x4e3b19(_0x4cd152._0x42f843)+_0x4e3b19(_0x4cd152._0x4ee16e)])||0x2521+-0x40f+-0x2112))});}function _0x58a62b(_0x4383c8,_0x1e2f36){var _0xce3789=_0x349d22;_0x5d70dc[_0xce3789(_0x2f7aad._0x46b1b2)+_0xce3789(_0x2f7aad._0x594b2c)]++;var _0x3302e4=bridgeTmdbPath(_0x1e2f36[_0xce3789(_0x2f7aad._0xea7827)+'th'][_0xce3789(_0x2f7aad._0x424787)](/^https:\/\/image\.tmdb\.org\/t\/p\/w500/i,'')),_0x1dae95=bridgeTmdbPath(_0x1e2f36[_0xce3789(0x366)+_0xce3789(_0x2f7aad._0x511722)][_0xce3789(_0x2f7aad._0x5a16c9)](/^https:\/\/image\.tmdb\.org\/t\/p\/w780/i,''));_0x53085b[_0x4383c8]=Object[_0xce3789(_0x2f7aad._0x4b09c5)]({},_0x1e2f36,{'posterPath':_0x3302e4,'backdropPath':_0x1dae95,'coverUrl':_0x3302e4?undefined:_0x31ec63[_0x4383c8][_0xce3789(_0x2f7aad._0x5d09f6)]||_0x31ec63[_0x4383c8][_0xce3789(_0x2f7aad._0xea7827)+'th'],'backdropPaths':!_0x1dae95&&_0x31ec63[_0x4383c8][_0xce3789(0x366)+_0xce3789(_0x2f7aad._0x2f8178)]?[_0x31ec63[_0x4383c8][_0xce3789(0x366)+_0xce3789(_0x2f7aad._0x3a07c4)]]:undefined});}await bridgeLoadTmdbShared(),_0x4c06ad[_0x349d22(_0x2c0b2e._0xe1873b)](function(_0x5e033d,_0x23e6f9){var _0x3efefa=_0x349d22;if(!bridgeNativeEligible(_0x5e033d))return;_0x5d70dc[_0x3efefa(0x211)+_0x3efefa(_0x1feedf._0x39dd23)]++;var _0x556068=bridgeCachedNative(_0x5e033d);if(_0x556068!==undefined){_0x5d70dc[_0x3efefa(_0x1feedf._0x4b14ab)+_0x3efefa(_0x1feedf._0x3cd4db)]++;if(_0x556068)_0x58a62b(_0x23e6f9,_0x556068);else _0x5d70dc[_0x3efefa(_0x1feedf._0x28791a)+_0x3efefa(_0x1feedf._0x494b6c)]++,_0x479ab7(_0x23e6f9,BRIDGE_TMDB_NATIVE_CACHE[bridgeNativeKey(_0x5e033d)]);}else _0x476561[_0x3efefa(_0x1feedf._0x20dcf3)](_0x23e6f9);});async function _0x2d0c16(){var _0x9aa985=_0x349d22;while(_0x49d95a<_0x476561[_0x9aa985(_0x4cb2c0._0x26675d)]&&BRIDGE_TMDB_PREFS[_0xd5274]!==![]){var _0x331103=_0x476561[_0x49d95a++],_0x230ca3={'reason':_0x9aa985(_0x4cb2c0._0x29432d),'candidateCount':0x0};try{var _0xea1f=await bridgeNativeItem(_0x4c06ad[_0x331103],_0x3a25bb,_0x230ca3);if(_0xea1f)_0x58a62b(_0x331103,_0xea1f);else{if(Date[_0x9aa985(_0x4cb2c0._0x4c50f9)]()>=_0x3a25bb[_0x9aa985(_0x4cb2c0._0x49ac22)+'At'])_0x5d70dc[_0x9aa985(0x230)+_0x9aa985(_0x4cb2c0._0xeeefba)]++,_0x230ca3[_0x9aa985(_0x4cb2c0._0x21124e)]=_0x9aa985(_0x4cb2c0._0x30223a);else _0x5d70dc[_0x9aa985(0x339)+_0x9aa985(_0x4cb2c0._0x4a51ba)]++;_0x479ab7(_0x331103,_0x230ca3);}}catch(_0x243a28){_0x5d70dc[_0x9aa985(_0x4cb2c0._0x2d4c07)+_0x9aa985(_0x4cb2c0._0x75e7b2)]++,_0x230ca3[_0x9aa985(_0x4cb2c0._0x21124e)]=_0x243a28&&_0x243a28[_0x9aa985(_0x4cb2c0._0x203577)]===_0x9aa985(_0x4cb2c0._0x2ee9f4)+_0x9aa985(_0x4cb2c0._0x56b02f)?_0x9aa985(_0x4cb2c0._0x532651):_0x9aa985(_0x4cb2c0._0x363a5a),_0x479ab7(_0x331103,_0x230ca3),!_0x5d70dc[_0x9aa985(_0x4cb2c0._0x493ca6)+'e']&&(_0x5d70dc[_0x9aa985(0x2b7)+'e']=/^(?:TMDB_UNAVAILABLE|TMDB_TIMEOUT|TMDB_COOLDOWN|TMDB_BUSY|TMDB_BUDGET|TMDB_RATE_LIMITED|TMDB_QUERY_FAILED|TMDB_INVALID_RESPONSE)$/[_0x9aa985(_0x4cb2c0._0x49141f)](_0x243a28&&_0x243a28[_0x9aa985(_0x4cb2c0._0x385b38)])?_0x243a28[_0x9aa985(0x2bf)]:_0x9aa985(_0x4cb2c0._0x58cf58)+_0x9aa985(0x1e1)+'D',_0x5d70dc[_0x9aa985(_0x4cb2c0._0x249f80)+'de']=Number(_0x243a28&&_0x243a28[_0x9aa985(0x1ef)+'de'])||0x957+0x7f*0x26+0x1*-0x1c31);}}}await Promise[_0x349d22(_0x2c0b2e._0x16e311)](Array[_0x349d22(0x253)]({'length':Math[_0x349d22(_0x2c0b2e._0x1642cb)](0x678*-0x3+-0x1*0xa6c+0x1dd8,_0x476561[_0x349d22(_0x2c0b2e._0x613bde)])},_0x2d0c16));var _0x1927dc=BRIDGE_TMDB_PREFS[_0xd5274]===![];return _0x1a2631[_0x349d22(_0x2c0b2e._0x245f71)](function(_0x208b32,_0x442c0b){var _0x39aeb4=_0x349d22;return _0x208b32[_0x39aeb4(0x220)]-_0x442c0b[_0x39aeb4(0x220)];}),bridgeTmdbLog(_0x349d22(_0x2c0b2e._0x1e76a8),Object[_0x349d22(_0x2c0b2e._0x349e5b)](_0x5d70dc,{'queryCount':BRIDGE_TMDB_NATIVE_REQUEST_LIMIT-_0x3a25bb[_0x349d22(_0x2c0b2e._0x12e1d1)+'g'],'pageBudgetMs':BRIDGE_TMDB_NATIVE_WAIT_MS,'requestLimit':BRIDGE_TMDB_NATIVE_REQUEST_LIMIT,'deliveredNativeCount':_0x1927dc?0xba*0x12+-0x155+0x1f*-0x61:_0x53085b[_0x349d22(_0x2c0b2e._0x396849)](function(_0x42a21c){var _0x3e4cd9=_0x349d22;return _0x42a21c&&_0x42a21c[_0x3e4cd9(_0x2dc343._0x511931)]===_0x3e4cd9(0x348);})[_0x349d22(_0x2c0b2e._0x13c4f3)],'disabledDuringQuery':_0x1927dc,'durationMs':Math[_0x349d22(0x28e)](0xe9+0xddc+0x13*-0xc7,Date[_0x349d22(_0x2c0b2e._0x393424)]()-_0x3725ba),'fallbackRows':_0x1a2631[_0x349d22(_0x2c0b2e._0x4767f0)](-0x2c3*0x4+-0x61*0x62+-0x1817*-0x2,-0x1c9*0x13+-0x12b7*0x2+0x4779),'omittedFallbackRows':Math[_0x349d22(_0x2c0b2e._0x156f1e)](-0x155*0x1c+-0x108c+0x1aec*0x2,_0x1a2631[_0x349d22(0x2a3)]-(-0x1d*0x25+-0x1a69+-0x6*-0x51f))})),_0x1927dc?bridgeDetailPreference(_0x4c06ad,![]):_0x53085b;}finally{BRIDGE_TMDB_NATIVE_ACTIVE--;if(!BRIDGE_TMDB_NATIVE_ACTIVE&&BRIDGE_TMDB_SHARED_DIRTY)bridgePersistTmdbShared();}}function bridgeRelatedItems(_0x49a0a4,_0x77f6f){var _0x2c3ed5={_0x462f85:0x338,_0x158510:0x274,_0x5d20ad:0x2ee,_0x3a9288:0x274},_0x2dac8b={_0x137e88:0x234,_0x1fcfe6:0x375,_0x4b0b0f:0x2a6},_0x91390e={_0x296d37:0x378,_0x432e5f:0x1f8,_0x50f0d4:0x2ea,_0x3a53d9:0x357,_0x31ab55:0x2d7,_0x666915:0x29f,_0x16aba5:0x34d,_0x434031:0x32f,_0x3e529c:0x2e0},_0x114971={_0x33f84f:0x1ea},_0x2d4b4e=_0x354bd9,_0x4cc365=Array[_0x2d4b4e(_0x2c3ed5._0x462f85)](_0x49a0a4)?_0x49a0a4:[];return _0x4cc365[_0x2d4b4e(_0x2c3ed5._0x158510)](function(_0x3e9eee){var _0x3a1640=_0x2d4b4e;return _0x3e9eee&&typeof _0x3e9eee===_0x3a1640(_0x114971._0x33f84f)&&!Array[_0x3a1640(0x338)](_0x3e9eee);})[_0x2d4b4e(_0x2c3ed5._0x5d20ad)](function(_0x2b0dac){var _0x3d04ff=_0x2d4b4e;return{'id':Number(_0x2b0dac['id']),'type':_0x3d04ff(0x348),'mediaType':_0x77f6f,'title':bridgeCandidateTitle(_0x2b0dac,_0x77f6f),'posterPath':bridgeTmdbPath(_0x2b0dac[_0x3d04ff(_0x91390e._0x296d37)+_0x3d04ff(_0x91390e._0x432e5f)]),'backdropPath':bridgeTmdbPath(_0x2b0dac[_0x3d04ff(0x366)+_0x3d04ff(_0x91390e._0x50f0d4)]),'releaseDate':_0x77f6f==='tv'?bridgeText(_0x2b0dac[_0x3d04ff(_0x91390e._0x3a53d9)+_0x3d04ff(_0x91390e._0x31ab55)]):bridgeText(_0x2b0dac[_0x3d04ff(_0x91390e._0x666915)+_0x3d04ff(0x352)]),'rating':Number(_0x2b0dac[_0x3d04ff(_0x91390e._0x16aba5)+_0x3d04ff(_0x91390e._0x434031)])>-0x3*-0xb31+-0x1111*0x1+-0x1082?Number(_0x2b0dac[_0x3d04ff(_0x91390e._0x16aba5)+_0x3d04ff(_0x91390e._0x434031)]):undefined,'description':bridgeText(_0x2b0dac[_0x3d04ff(_0x91390e._0x3e529c)])};})[_0x2d4b4e(_0x2c3ed5._0x3a9288)](function(_0x277f33){var _0x3c0745=_0x2d4b4e;return Number[_0x3c0745(_0x2dac8b._0x137e88)+_0x3c0745(_0x2dac8b._0x1fcfe6)](_0x277f33['id'])&&_0x277f33['id']>-0x203a+-0x1*0x4d1+0x250b&&!!_0x277f33[_0x3c0745(_0x2dac8b._0x4b0b0f)];});}function bridgeMergeTmdbDetail(_0x5cad6f,_0x4b7e8a,_0x21bb44){var _0x547877={_0x58af0f:0x338,_0x178997:0x366,_0x4863b7:0x296,_0x52dec9:0x28d,_0x122f91:0x235,_0x12f671:0x297,_0x439c57:0x297,_0xf76b6d:0x324,_0x16644b:0x344,_0x18be7e:0x372,_0x3f183e:0x2a6,_0x425051:0x30b,_0x5f5c89:0x378,_0x2a117b:0x1f8,_0x31aa86:0x20f,_0x4fb585:0x378,_0xc30fff:0x20f,_0x4c169a:0x24f,_0xc2cbba:0x2ea,_0x5edfaa:0x366,_0xa95e6:0x20f,_0x28e69c:0x2ee,_0x524b1d:0x274,_0xf628f8:0x2a3,_0x392a2f:0x366,_0x22b58f:0x1e8,_0x1a0a68:0x357,_0x4264be:0x29f,_0x2d8f98:0x352,_0x45b693:0x2fb,_0x2d4496:0x250,_0x5beb4f:0x2c4,_0x352ed0:0x34d,_0x44d139:0x32f,_0x1b0b5c:0x373,_0x513332:0x302,_0x486147:0x2ee,_0x57acdd:0x319,_0x191fef:0x319,_0x474f1b:0x307,_0x483587:0x307,_0x546155:0x274,_0x36dc2a:0x2a3,_0x1d8d9b:0x377,_0x4bf765:0x2a3,_0x4b8f7d:0x368,_0x2569b9:0x379,_0x36d1f2:0x368,_0x21f1e1:0x2a3},_0xaf4bde={_0x5e61d4:0x367,_0x588658:0x329,_0x203bc7:0x285,_0x18e666:0x1fe,_0x23ad06:0x318,_0x5036e0:0x22c,_0x210e8a:0x285},_0x41db2e={_0xaf8dcc:0x2df,_0x3936b2:0x285},_0x483b3c={_0x3eaf58:0x2a6},_0x362399={_0xe1f68b:0x1e0,_0x38f8a:0x2c9,_0x375d47:0x29b,_0x1b177e:0x34b,_0x29d7e0:0x2de},_0x5ad5c7={_0x1d946e:0x2a6},_0x49cd12={_0x2d3366:0x30e,_0x11fed6:0x2c9},_0x257463={_0x1723ea:0x2b0},_0x34ec01=_0x354bd9,_0x2779c7={},_0x558d7e;for(_0x558d7e in _0x5cad6f)_0x2779c7[_0x558d7e]=_0x5cad6f[_0x558d7e];var _0x25acf4=_0x4b7e8a[_0x34ec01(0x2ca)]&&Array[_0x34ec01(_0x547877._0x58af0f)](_0x4b7e8a[_0x34ec01(0x2ca)][_0x34ec01(_0x547877._0x178997)+'s'])?_0x4b7e8a[_0x34ec01(0x2ca)][_0x34ec01(_0x547877._0x178997)+'s']:[],_0x31881c=_0x4b7e8a[_0x34ec01(_0x547877._0x4863b7)]&&Array[_0x34ec01(0x338)](_0x4b7e8a[_0x34ec01(_0x547877._0x4863b7)][_0x34ec01(_0x547877._0x52dec9)])?_0x4b7e8a[_0x34ec01(_0x547877._0x4863b7)][_0x34ec01(_0x547877._0x52dec9)]:[],_0x20b11a=_0x4b7e8a[_0x34ec01(0x235)]&&Array[_0x34ec01(_0x547877._0x58af0f)](_0x4b7e8a[_0x34ec01(_0x547877._0x122f91)][_0x34ec01(_0x547877._0x12f671)])?_0x4b7e8a[_0x34ec01(_0x547877._0x122f91)][_0x34ec01(_0x547877._0x439c57)]:[],_0xe67e8=_0x4b7e8a[_0x34ec01(0x324)+_0x34ec01(0x344)]&&Array[_0x34ec01(_0x547877._0x58af0f)](_0x4b7e8a[_0x34ec01(_0x547877._0xf76b6d)+_0x34ec01(0x344)][_0x34ec01(_0x547877._0x12f671)])?_0x4b7e8a[_0x34ec01(_0x547877._0xf76b6d)+_0x34ec01(_0x547877._0x16644b)][_0x34ec01(_0x547877._0x439c57)]:[];_0x2779c7[_0x34ec01(_0x547877._0x18be7e)+'e']=_0x21bb44,_0x2779c7[_0x34ec01(0x2a6)]=_0x5cad6f[_0x34ec01(_0x547877._0x3f183e)]||bridgeCandidateTitle(_0x4b7e8a,_0x21bb44),_0x2779c7[_0x34ec01(_0x547877._0x425051)+_0x34ec01(0x22d)]=bridgeTmdbImage(_0x4b7e8a[_0x34ec01(_0x547877._0x5f5c89)+_0x34ec01(_0x547877._0x2a117b)])||_0x5cad6f[_0x34ec01(_0x547877._0x31aa86)+'th'],_0x2779c7[_0x34ec01(_0x547877._0x31aa86)+'th']=bridgeTmdbImage(_0x4b7e8a[_0x34ec01(_0x547877._0x4fb585)+_0x34ec01(0x1f8)])||_0x5cad6f[_0x34ec01(_0x547877._0xc30fff)+'th'],_0x2779c7[_0x34ec01(_0x547877._0x178997)+_0x34ec01(_0x547877._0x4c169a)]=bridgeTmdbImage(_0x4b7e8a[_0x34ec01(_0x547877._0x178997)+_0x34ec01(_0x547877._0xc2cbba)])||_0x5cad6f[_0x34ec01(_0x547877._0x5edfaa)+_0x34ec01(_0x547877._0x4c169a)]||_0x5cad6f[_0x34ec01(_0x547877._0xa95e6)+'th'];var _0x556d7c=_0x25acf4[_0x34ec01(_0x547877._0x28e69c)](function(_0x67a58a){var _0x3b9b8e=_0x34ec01;return bridgeTmdbImage(_0x67a58a&&_0x67a58a[_0x3b9b8e(_0x257463._0x1723ea)+'h']);})[_0x34ec01(_0x547877._0x524b1d)](Boolean);if(_0x556d7c[_0x34ec01(_0x547877._0xf628f8)])_0x2779c7[_0x34ec01(_0x547877._0x392a2f)+_0x34ec01(_0x547877._0x22b58f)]=_0x556d7c;var _0x24202d=_0x21bb44==='tv'?bridgeText(_0x4b7e8a[_0x34ec01(_0x547877._0x1a0a68)+_0x34ec01(0x2d7)]):bridgeText(_0x4b7e8a[_0x34ec01(_0x547877._0x4264be)+_0x34ec01(_0x547877._0x2d8f98)]);if(!bridgeText(_0x5cad6f[_0x34ec01(_0x547877._0x45b693)+_0x34ec01(_0x547877._0x2d4496)])&&_0x24202d)_0x2779c7[_0x34ec01(_0x547877._0x45b693)+_0x34ec01(0x250)]=_0x24202d;if(!(Number(_0x5cad6f[_0x34ec01(0x2c4)])>-0xf*0x241+-0x23b9*0x1+0x4588)&&Number(_0x4b7e8a[_0x34ec01(0x34d)+_0x34ec01(0x32f)])>0x1904+0x9e9*-0x3+0x4b7)_0x2779c7[_0x34ec01(_0x547877._0x5beb4f)]=Number(_0x4b7e8a[_0x34ec01(_0x547877._0x352ed0)+_0x34ec01(_0x547877._0x44d139)]);_0x2779c7[_0x34ec01(_0x547877._0x1b0b5c)+_0x34ec01(_0x547877._0x513332)]=bridgeText(_0x5cad6f[_0x34ec01(_0x547877._0x1b0b5c)+_0x34ec01(_0x547877._0x513332)])||bridgeText(_0x4b7e8a[_0x34ec01(0x2e0)]);var _0x1ed1aa=(Array[_0x34ec01(0x338)](_0x4b7e8a[_0x34ec01(0x33b)])?_0x4b7e8a[_0x34ec01(0x33b)]:[])[_0x34ec01(_0x547877._0x486147)](function(_0x767dc2){var _0x9889ec=_0x34ec01;return{'id':bridgeTmdbFilterId(_0x21bb44,_0x9889ec(_0x49cd12._0x2d3366),_0x767dc2&&_0x767dc2['id']),'title':bridgeText(_0x767dc2&&_0x767dc2[_0x9889ec(_0x49cd12._0x11fed6)])};})[_0x34ec01(0x274)](function(_0x320066){var _0x355b93=_0x34ec01;return!!_0x320066['id']&&!!_0x320066[_0x355b93(_0x5ad5c7._0x1d946e)];});if(_0x1ed1aa[_0x34ec01(_0x547877._0xf628f8)]&&!(_0x5cad6f[_0x34ec01(_0x547877._0x57acdd)+'ms']&&_0x5cad6f[_0x34ec01(_0x547877._0x191fef)+'ms'][_0x34ec01(_0x547877._0xf628f8)]))_0x2779c7[_0x34ec01(_0x547877._0x57acdd)+'ms']=_0x1ed1aa;var _0x48ffa6=_0x31881c[_0x34ec01(0x2ee)](function(_0x26d8d){var _0xd7bcdc=_0x34ec01;return{'id':bridgeTmdbFilterId(_0x21bb44,_0xd7bcdc(_0x362399._0xe1f68b),_0x26d8d&&_0x26d8d['id']),'title':bridgeText(_0x26d8d&&_0x26d8d[_0xd7bcdc(_0x362399._0x38f8a)]),'avatar':bridgeTmdbImage(_0x26d8d&&_0x26d8d[_0xd7bcdc(_0x362399._0x375d47)+_0xd7bcdc(_0x362399._0x1b177e)]),'role':bridgeText(_0x26d8d&&_0x26d8d[_0xd7bcdc(_0x362399._0x29d7e0)+'r'])};})[_0x34ec01(_0x547877._0x524b1d)](function(_0x571f5a){var _0x24a0a4=_0x34ec01;return!!_0x571f5a['id']&&!!_0x571f5a[_0x24a0a4(_0x483b3c._0x3eaf58)];});if(_0x48ffa6[_0x34ec01(0x2a3)]&&!(_0x5cad6f[_0x34ec01(_0x547877._0x474f1b)]&&_0x5cad6f[_0x34ec01(_0x547877._0x483587)][_0x34ec01(0x2a3)]))_0x2779c7[_0x34ec01(_0x547877._0x474f1b)]=_0x48ffa6;var _0x83a20e=_0x20b11a[_0x34ec01(_0x547877._0x546155)](function(_0x4ea6bb){var _0x367b5d=_0x34ec01;return _0x4ea6bb&&_0x4ea6bb[_0x367b5d(_0x41db2e._0xaf8dcc)]===_0x367b5d(0x233)&&_0x4ea6bb[_0x367b5d(_0x41db2e._0x3936b2)];})[_0x34ec01(0x2ee)](function(_0x4104e3){var _0x52a92f=_0x34ec01;return{'coverUrl':_0x52a92f(0x318)+_0x52a92f(_0xaf4bde._0x5e61d4)+_0x52a92f(_0xaf4bde._0x588658)+_0x52a92f(0x208)+_0x4104e3[_0x52a92f(_0xaf4bde._0x203bc7)]+(_0x52a92f(0x313)+_0x52a92f(0x2ff)),'videoUrl':_0x52a92f(0x318)+_0x52a92f(_0xaf4bde._0x18e666)+_0x52a92f(_0xaf4bde._0x588658)+_0x52a92f(0x22c)+_0x4104e3[_0x52a92f(_0xaf4bde._0x203bc7)],'url':_0x52a92f(_0xaf4bde._0x23ad06)+_0x52a92f(_0xaf4bde._0x18e666)+_0x52a92f(_0xaf4bde._0x588658)+_0x52a92f(_0xaf4bde._0x5036e0)+_0x4104e3[_0x52a92f(_0xaf4bde._0x210e8a)]};});if(_0x83a20e[_0x34ec01(_0x547877._0x36dc2a)]&&!(_0x5cad6f[_0x34ec01(0x377)]&&_0x5cad6f[_0x34ec01(_0x547877._0x1d8d9b)][_0x34ec01(_0x547877._0x4bf765)]))_0x2779c7[_0x34ec01(_0x547877._0x1d8d9b)]=_0x83a20e;var _0x38f1ed=bridgeRelatedItems(_0xe67e8,_0x21bb44);if(_0x38f1ed[_0x34ec01(_0x547877._0x36dc2a)]&&!(_0x5cad6f[_0x34ec01(_0x547877._0x4b8f7d)+_0x34ec01(_0x547877._0x2569b9)]&&_0x5cad6f[_0x34ec01(_0x547877._0x36d1f2)+_0x34ec01(_0x547877._0x2569b9)][_0x34ec01(_0x547877._0x21f1e1)]))_0x2779c7[_0x34ec01(0x368)+_0x34ec01(_0x547877._0x2569b9)]=_0x38f1ed;return _0x2779c7;}function bridgeEpisodeNumbering(_0x2689e8,_0x60bccc){var _0x1fc58b={_0x59ad80:0x24c,_0x2dbe47:0x217,_0x5b7236:0x217,_0x5ca32d:0x25f,_0x4309bd:0x25f,_0x8e8cf7:0x25f,_0x23e0b7:0x359,_0x44ca6f:0x359},_0x4a12d5=_0x354bd9;if(!_0x2689e8||typeof _0x2689e8!==_0x4a12d5(0x1ea))return null;var _0x14db5d=bridgeLinkContext(_0x2689e8[_0x4a12d5(_0x1fc58b._0x59ad80)])||{},_0xb3098f=_0x2689e8[_0x4a12d5(_0x1fc58b._0x2dbe47)]==null?_0x14db5d[_0x4a12d5(_0x1fc58b._0x2dbe47)]:_0x2689e8[_0x4a12d5(_0x1fc58b._0x5b7236)];if(_0xb3098f==null&&bridgeSourceSeason(_0x60bccc)>0x1835+-0x1a12+-0x35*-0x9)_0xb3098f=bridgeSourceSeason(_0x60bccc);var _0x417506=_0x2689e8[_0x4a12d5(_0x1fc58b._0x5ca32d)]==null?_0x14db5d[_0x4a12d5(_0x1fc58b._0x4309bd)]:_0x2689e8[_0x4a12d5(_0x1fc58b._0x8e8cf7)];return _0xb3098f!=null&&_0x417506!=null&&Number[_0x4a12d5(_0x1fc58b._0x23e0b7)+'r'](Number(_0xb3098f))&&Number(_0xb3098f)>=0x1f2*0x1+0x13ea+0x1*-0x15dc&&Number(_0xb3098f)<=0xa18+-0x21be+0x180a&&Number[_0x4a12d5(_0x1fc58b._0x44ca6f)+'r'](Number(_0x417506))&&Number(_0x417506)>-0x4b1+0x1ae1+-0x1630?{'season':Number(_0xb3098f),'episode':Number(_0x417506)}:null;}async function bridgeTvArtwork(_0xe26915,_0x19f315,_0x51f984,_0x69b152){var _0x41cc5e={_0x3cfa51:0x338,_0x83de78:0x21f,_0x5c2cbc:0x1f5,_0x3ca33f:0x21e,_0x518ab5:0x214,_0x38c997:0x2ee,_0x3ef3c1:0x2fb,_0x3353a9:0x250,_0x566f09:0x34c,_0x437e4b:0x210,_0x3a991a:0x378,_0x531919:0x334,_0x21b073:0x378,_0xdaf60d:0x1f8,_0x3000ac:0x2e8},_0x17c12d={_0xeabd4f:0x217,_0x32011f:0x217,_0x1c08b7:0x245,_0x494b48:0x274,_0x1b529d:0x2a3,_0x4da4b8:0x2cf,_0x4768bd:0x378,_0x184813:0x1f8,_0x203ead:0x20f,_0x15deed:0x20f,_0x20bbc4:0x22d},_0x7dd7a2={_0x5f49c6:0x25f},_0x306005={_0x528604:0x351,_0x1ee482:0x247,_0x23e805:0x341,_0x31ff02:0x1ec,_0x1e926f:0x229,_0x26f6ae:0x245},_0x2fe123={_0x1e4e26:0x23c,_0x138126:0x2a3,_0x4e15ed:0x353,_0x429832:0x217},_0x314e5b=_0x354bd9,_0x4a49c4=bridgeSourceSeason(_0xe26915),_0x4ec877=_0x4a49c4>0x23df+0x11b*0xa+-0x2eed?[_0x4a49c4]:[],_0x21dea5=Array[_0x314e5b(_0x41cc5e._0x3cfa51)](_0xe26915[_0x314e5b(_0x41cc5e._0x83de78)+_0x314e5b(0x379)])?_0xe26915[_0x314e5b(_0x41cc5e._0x83de78)+_0x314e5b(0x379)]:[];_0x21dea5[_0x314e5b(_0x41cc5e._0x5c2cbc)](function(_0xc0d8c5){var _0x514aa0=_0x314e5b,_0x1a966c=bridgeEpisodeNumbering(_0xc0d8c5,_0xe26915);if(_0x1a966c&&_0x4ec877[_0x514aa0(_0x2fe123._0x1e4e26)](_0x1a966c[_0x514aa0(0x217)])<0x1317+0x37*-0x5+-0x2*0x902&&_0x4ec877[_0x514aa0(_0x2fe123._0x138126)]<-0x99a+-0x24b*-0x7+0x670*-0x1)_0x4ec877[_0x514aa0(_0x2fe123._0x4e15ed)](_0x1a966c[_0x514aa0(_0x2fe123._0x429832)]);});var _0x7227a0=Object[_0x314e5b(_0x41cc5e._0x3ca33f)](null);await Promise[_0x314e5b(_0x41cc5e._0x518ab5)](_0x4ec877[_0x314e5b(_0x41cc5e._0x38c997)](async function(_0x237cd3){var _0x3eefa0=_0x314e5b;try{var _0x5b6d2e=await bridgeReadTmdb(_0x3eefa0(_0x306005._0x528604)+_0x51f984['id']+_0x3eefa0(_0x306005._0x1ee482)+_0x237cd3,{'language':_0x3eefa0(_0x306005._0x23e805)},_0x69b152);if(Number(_0x5b6d2e[_0x3eefa0(_0x306005._0x31ff02)+_0x3eefa0(_0x306005._0x1e926f)])===_0x237cd3&&Array[_0x3eefa0(0x338)](_0x5b6d2e[_0x3eefa0(_0x306005._0x26f6ae)]))_0x7227a0[_0x237cd3]=_0x5b6d2e;}catch(_0x1516f1){}}));var _0x127519=bridgeYear(_0xe26915[_0x314e5b(_0x41cc5e._0x3ef3c1)+_0x314e5b(_0x41cc5e._0x3353a9)]),_0x3550c2=_0x51f984[_0x314e5b(_0x41cc5e._0x566f09)]||bridgeCandidateYear(_0x19f315,'tv');if(_0x127519&&_0x3550c2&&_0x127519!==_0x3550c2&&(!_0x7227a0[_0x4a49c4]||bridgeYear(_0x7227a0[_0x4a49c4][_0x314e5b(_0x41cc5e._0x437e4b)])!==_0x127519))return _0xe26915;var _0x3060fa=_0x7227a0[_0x4a49c4],_0x29090f=bridgeMergeTmdbDetail(_0xe26915,_0x3060fa&&bridgeTmdbImage(_0x3060fa[_0x314e5b(_0x41cc5e._0x3a991a)+_0x314e5b(0x1f8)])?Object[_0x314e5b(_0x41cc5e._0x531919)]({},_0x19f315,{'poster_path':_0x3060fa[_0x314e5b(_0x41cc5e._0x21b073)+_0x314e5b(_0x41cc5e._0xdaf60d)]}):_0x19f315,'tv'),_0x24e1d9=_0x21dea5[_0x314e5b(_0x41cc5e._0x38c997)](function(_0x4934ac){var _0x2af464=_0x314e5b,_0x300386=bridgeEpisodeNumbering(_0x4934ac,_0xe26915);if(!_0x300386||!_0x7227a0[_0x300386[_0x2af464(_0x17c12d._0xeabd4f)]])return _0x4934ac;var _0x30ac69=_0x7227a0[_0x300386[_0x2af464(_0x17c12d._0x32011f)]][_0x2af464(_0x17c12d._0x1c08b7)][_0x2af464(_0x17c12d._0x494b48)](function(_0x59d65d){var _0x1e92b4=_0x2af464;return Number(_0x59d65d[_0x1e92b4(0x2c5)+_0x1e92b4(0x2b4)])===_0x300386[_0x1e92b4(_0x7dd7a2._0x5f49c6)]&&(_0x59d65d[_0x1e92b4(0x1ec)+_0x1e92b4(0x229)]==null||Number(_0x59d65d[_0x1e92b4(0x1ec)+_0x1e92b4(0x229)])===_0x300386[_0x1e92b4(0x217)]);});if(_0x30ac69[_0x2af464(_0x17c12d._0x1b529d)]!==-0x1f*0x6+-0x280*0xf+0x263b)return _0x4934ac;var _0x1c0295=bridgeTmdbImage(_0x30ac69[0x1*-0x796+0x256a*0x1+-0x775*0x4][_0x2af464(_0x17c12d._0x4da4b8)+'th']);if(!_0x1c0295)return _0x4934ac;var _0x513795=bridgeTmdbImage(_0x7227a0[_0x300386[_0x2af464(0x217)]][_0x2af464(_0x17c12d._0x4768bd)+_0x2af464(_0x17c12d._0x184813)])||_0x29090f[_0x2af464(_0x17c12d._0x203ead)+'th'],_0x38ad3a=Object[_0x2af464(0x334)]({},_0x4934ac,{'coverUrl':_0x1c0295,'backdropPath':_0x1c0295,'posterPath':_0x513795||_0x4934ac[_0x2af464(_0x17c12d._0x15deed)+'th'],'detailPoster':_0x513795||_0x4934ac[_0x2af464(0x30b)+_0x2af464(_0x17c12d._0x20bbc4)]});return bridgeSaveArtwork(_0x4934ac,_0x38ad3a),_0x38ad3a;});if(_0x24e1d9[_0x314e5b(_0x41cc5e._0x3000ac)](function(_0x2db627,_0x55e3bd){return _0x2db627!==_0x21dea5[_0x55e3bd];}))_0x29090f[_0x314e5b(0x21f)+_0x314e5b(0x379)]=_0x24e1d9;return _0x29090f;}async function bridgeEnrichDetail(_0xaff649){var _0x540d6f={_0x2abcc8:0x338,_0xa35151:0x2e6,_0x598d4b:0x257,_0x445121:0x206,_0x46a89f:0x24c,_0x356d0b:0x37e,_0x37781d:0x24c,_0x32b5e5:0x345,_0x312e0b:0x372,_0x1a4575:0x362,_0x24da36:0x263,_0x268eff:0x34c,_0x310db4:0x372,_0x25e14a:0x372},_0x3fa99c=_0x354bd9;if(!_0xaff649||Array[_0x3fa99c(_0x540d6f._0x2abcc8)](_0xaff649)||_0xaff649[_0x3fa99c(_0x540d6f._0xa35151)+_0x3fa99c(_0x540d6f._0x598d4b)]===!![]||Array[_0x3fa99c(_0x540d6f._0x2abcc8)](_0xaff649[_0x3fa99c(_0x540d6f._0x445121)+'ms'])||!_0xaff649[_0x3fa99c(_0x540d6f._0x46a89f)]||!bridgeHasTmdb())return _0xaff649;var _0x251cc3=Date[_0x3fa99c(_0x540d6f._0x356d0b)]()+BRIDGE_TMDB_WAIT_MS,_0x1fb21f=await bridgeFindTmdb(_0xaff649,_0x251cc3);if(!_0x1fb21f||BRIDGE_TMDB_PREFS[bridgePreferenceScope(serverFromLink(_0xaff649[_0x3fa99c(_0x540d6f._0x37781d)]))]===![])return _0xaff649;var _0x3069f8=_0x1fb21f[_0x3fa99c(_0x540d6f._0x32b5e5)]||await bridgeTmdbDetail(_0x1fb21f,_0x251cc3);if(!_0x3069f8||Number(_0x3069f8['id'])!==_0x1fb21f['id']||BRIDGE_TMDB_PREFS[bridgePreferenceScope(serverFromLink(_0xaff649[_0x3fa99c(0x24c)]))]===![])return _0xaff649;if(bridgeCandidateTitle(_0x3069f8,_0x1fb21f[_0x3fa99c(_0x540d6f._0x312e0b)+'e'])&&!_0x1fb21f[_0x3fa99c(_0x540d6f._0x1a4575)+_0x3fa99c(_0x540d6f._0x24da36)]&&!bridgeCandidateScore(_0x3069f8,_0xaff649,_0x1fb21f[_0x3fa99c(_0x540d6f._0x312e0b)+'e']))return _0xaff649;var _0x59f015=bridgeCandidateYear(_0x3069f8,_0x1fb21f[_0x3fa99c(_0x540d6f._0x312e0b)+'e']);if(_0x1fb21f[_0x3fa99c(_0x540d6f._0x268eff)]&&_0x59f015&&_0x1fb21f[_0x3fa99c(_0x540d6f._0x268eff)]!==_0x59f015)return _0xaff649;var _0x5e7695=_0x1fb21f[_0x3fa99c(_0x540d6f._0x310db4)+'e']==='tv'?await bridgeTvArtwork(_0xaff649,_0x3069f8,_0x1fb21f,_0x251cc3):bridgeMergeTmdbDetail(_0xaff649,_0x3069f8,_0x1fb21f[_0x3fa99c(_0x540d6f._0x25e14a)+'e']);if(_0x5e7695!==_0xaff649)bridgeSaveArtwork(_0xaff649,_0x5e7695);return _0x5e7695;}async function loadList(_0x3f7f1b){var _0x27abbb={_0x446639:0x2ae,_0x3f0eea:0x31c,_0x483aad:0x221,_0x5a0824:0x21d,_0x552228:0x201,_0x1b23b5:0x292,_0x104898:0x267,_0x3fe836:0x20b,_0x2f9a3a:0x2a0,_0x33a001:0x2c3,_0x486c7f:0x2f5,_0x2a36ae:0x2e8,_0xa7d53f:0x334,_0x1df459:0x37c,_0xeebc7:0x338,_0x2b00ca:0x280,_0x4a901a:0x2ae,_0x249b5a:0x323,_0x41a87c:0x243,_0x4a60fb:0x246},_0x40dfac={_0xfc7a7d:0x2a0},_0x2031e8=_0x354bd9;_0x3f7f1b=_0x3f7f1b||{};try{var _0x9d24c=bridgeText(_0x3f7f1b[_0x2031e8(_0x27abbb._0x446639)])||bridgeText(_0x3f7f1b[_0x2031e8(0x323)]);if(_0x9d24c&&BRIDGE_REX_PROFILES?.[_0x2031e8(_0x27abbb._0x3f0eea)+_0x2031e8(_0x27abbb._0x483aad)](_0x3f7f1b))return[];if(WidgetMetadata[_0x2031e8(_0x27abbb._0x5a0824)+_0x2031e8(_0x27abbb._0x552228)]&&!_0x9d24c){var _0x47d45b=bridgeSiteModule(bridgeText(_0x3f7f1b[_0x2031e8(_0x27abbb._0x1b23b5)])),_0x30f557=_0x47d45b&&_0x47d45b[_0x2031e8(_0x27abbb._0x104898)][0x481*0x7+0xc5*-0x3+-0x1d37],_0x44676b=bridgeText(_0x3f7f1b[_0x2031e8(_0x27abbb._0x3fe836)+'Id'])||_0x30f557&&_0x30f557[_0x2031e8(_0x27abbb._0x2f9a3a)];if(!_0x30f557||!_0x30f557[_0x2031e8(_0x27abbb._0x33a001)+_0x2031e8(_0x27abbb._0x486c7f)][_0x2031e8(_0x27abbb._0x2a36ae)](function(_0x5ae802){var _0x3781bc=_0x2031e8;return _0x5ae802[_0x3781bc(_0x40dfac._0xfc7a7d)]===_0x44676b;}))return[];_0x3f7f1b=Object[_0x2031e8(_0x27abbb._0xa7d53f)]({},_0x3f7f1b,{'categoryId':_0x44676b});}if(!BRIDGE_REX_PROFILES?.[_0x2031e8(0x31c)+_0x2031e8(_0x27abbb._0x483aad)](_0x3f7f1b)){await bridgeRememberPreference(_0x3f7f1b);if(bridgeTmdbEnabled(_0x3f7f1b)&&bridgeHasTmdb())bridgeLoadTmdbShared()[_0x2031e8(0x23b)](function(){});if(_0x9d24c)return await bridgeLoadTmdbList(_0x3f7f1b);}var _0x97096e=await callBridge(bridgeNetworkRoute(_0x3f7f1b),_0x2031e8(_0x27abbb._0x1df459),{'params':bridgeSourceParams(_0x3f7f1b,!![])});if(!Array[_0x2031e8(_0x27abbb._0xeebc7)](_0x97096e))throw new Error(_0x2031e8(_0x27abbb._0x2b00ca));return await bridgeNativeItems(_0x97096e,_0x3f7f1b);}catch(_0x34720b){if(bridgeText(_0x3f7f1b[_0x2031e8(_0x27abbb._0x4a901a)])||bridgeText(_0x3f7f1b[_0x2031e8(_0x27abbb._0x249b5a)]))throw new Error(_0x2031e8(_0x27abbb._0x41a87c)+_0x2031e8(0x286)+_0x2031e8(0x20d));throw new Error(_0x2031e8(_0x27abbb._0x4a60fb)+_0x2031e8(0x270));}}async function loadDetail(_0x1987fe){var _0x2e98dc={_0x4c0cdd:0x380,_0x2c9b33:0x20b,_0x1ecf03:0x20b,_0x3429c3:0x23d,_0x45cdb5:0x35f,_0x4ee21d:0x258,_0x11c961:0x21d,_0x3cfefe:0x201,_0x2e73e3:0x1e2,_0x5338e2:0x320,_0x3fd630:0x31c,_0xed06f8:0x221,_0xe274ae:0x345,_0x38d861:0x1ea,_0x57208b:0x218,_0x3c36aa:0x28f,_0x18b64f:0x221,_0x269397:0x24c,_0x297638:0x27e,_0x19b9b9:0x26c,_0x18eaa9:0x2bd,_0xd1dc81:0x29a,_0x4df2f2:0x27f,_0x1d05cc:0x270},_0x4ed9af=_0x354bd9,_0x33076c=bridgeLinkContext(_0x1987fe),_0xb9bf2c=_0x33076c&&_0x33076c[_0x4ed9af(_0x2e98dc._0x4c0cdd)],_0x5b128d=/^tvbox-(?:vod|episode|live-channel)$/[_0x4ed9af(0x2d1)](_0xb9bf2c),_0x2d1ec3=_0x33076c&&(_0xb9bf2c===_0x4ed9af(_0x2e98dc._0x2c9b33)?_0x33076c[_0x4ed9af(_0x2e98dc._0x1ecf03)+'Id']:_0xb9bf2c===_0x4ed9af(_0x2e98dc._0x3429c3)+_0x4ed9af(0x2f9)+'el'?_0x33076c[_0x4ed9af(0x2e7)+'d']:_0x33076c[_0x4ed9af(_0x2e98dc._0x45cdb5)]),_0x141354=serverFromLink(_0x1987fe)||(_0x5b128d?bridgeServer():'');if(!_0x141354||!_0x33076c||!bridgeText(_0x33076c[_0x4ed9af(0x292)])||!bridgeText(_0x2d1ec3)||!(_0x5b128d||_0xb9bf2c===_0x4ed9af(_0x2e98dc._0x4ee21d)||_0xb9bf2c===_0x4ed9af(_0x2e98dc._0x2c9b33)))throw new Error(_0x4ed9af(0x294)+_0x4ed9af(0x282)+'打开');if(WidgetMetadata[_0x4ed9af(_0x2e98dc._0x11c961)+_0x4ed9af(_0x2e98dc._0x3cfefe)]&&!BRIDGE_REX_PROFILES[_0x4ed9af(_0x2e98dc._0x2e73e3)+_0x4ed9af(_0x2e98dc._0x5338e2)](_0x33076c))return[];try{var _0x51e12d=BRIDGE_REX_PROFILES?.[_0x4ed9af(_0x2e98dc._0x3fd630)+_0x4ed9af(_0x2e98dc._0xed06f8)](_0x33076c);if(!_0x51e12d)bridgeLoadPreference();var _0xd34d86=await callBridge(bridgeNetworkRoute(null,_0x1987fe),_0x4ed9af(_0x2e98dc._0xe274ae),{'link':bridgeRequestLink(_0x1987fe)});if(_0xd34d86==null)return[];if(typeof _0xd34d86!==_0x4ed9af(_0x2e98dc._0x38d861))throw new Error(_0x4ed9af(_0x2e98dc._0x57208b));_0xd34d86=BRIDGE_REX_PROFILES?.[_0x4ed9af(_0x2e98dc._0x3c36aa)](_0xd34d86,_0x33076c,!![])||_0xd34d86;if(_0x51e12d||BRIDGE_REX_PROFILES?.[_0x4ed9af(_0x2e98dc._0x3fd630)+_0x4ed9af(_0x2e98dc._0x18b64f)](bridgeLinkContext(_0xd34d86[_0x4ed9af(_0x2e98dc._0x269397)])||_0x33076c,_0xd34d86))return _0xd34d86;var _0x4067cd=await bridgeDetailEnabled(_0x1987fe);if(!_0x4067cd)return bridgeDetailPreference(_0xd34d86,![]);try{var _0x3f39cc=await bridgeEnrichDetail(_0xd34d86);return _0x4067cd=await bridgeDetailEnabled(_0x1987fe),bridgeDetailPreference(_0x4067cd?_0x3f39cc:_0xd34d86,_0x4067cd);}catch(_0x39ec08){return console[_0x4ed9af(_0x2e98dc._0x297638)](_0x4ed9af(_0x2e98dc._0x19b9b9)+_0x4ed9af(0x225)+_0x4ed9af(_0x2e98dc._0x18eaa9)+_0x4ed9af(_0x2e98dc._0xd1dc81)),bridgeDetailPreference(_0xd34d86,await bridgeDetailEnabled(_0x1987fe));}}catch(_0x21b52e){throw new Error(_0x4ed9af(_0x2e98dc._0x4df2f2)+_0x4ed9af(_0x2e98dc._0x1d05cc));}}function bridgeSiteModule(_0x35cc3a){var _0x564ed7={_0x1689f1:0x29d,_0x1664ff:0x215},_0x4ba517={_0x4aa9bf:0x267,_0x5827af:0x2c9,_0x426693:0x2a0},_0x141059=_0x354bd9;return(WidgetMetadata[_0x141059(_0x564ed7._0x1689f1)]||[])[_0x141059(_0x564ed7._0x1664ff)](function(_0x29c497){var _0x564503=_0x141059,_0x75df4e=_0x29c497[_0x564503(0x267)]&&_0x29c497[_0x564503(_0x4ba517._0x4aa9bf)][-0x1*-0x70d+-0x6cb+0x3*-0x16];return _0x75df4e&&_0x75df4e[_0x564503(_0x4ba517._0x5827af)]===_0x564503(0x292)&&_0x75df4e[_0x564503(_0x4ba517._0x426693)]===_0x35cc3a;});}function bridgeResourceParams(_0x1b0449){var _0x5b824c={_0x49611e:0x292,_0x17f2f1:0x303,_0x424f83:0x36c,_0x572ca3:0x2fe,_0x582bbd:0x288,_0xf1d1da:0x24c,_0x127bfd:0x2ee,_0x23f9eb:0x215,_0x1c1c9d:0x21d,_0x53fc1c:0x201,_0x3ad406:0x1e2,_0xa513c1:0x320,_0x2f0a23:0x31b,_0x2dbeea:0x204,_0x446a7c:0x348,_0x9ed0c8:0x2d1,_0x579607:0x37b,_0x51ee3a:0x372},_0x5b749b=_0x354bd9,_0x3c40f2=bridgeSourceParams(_0x1b0449);delete _0x3c40f2[_0x5b749b(_0x5b824c._0x49611e)],delete _0x3c40f2[_0x5b749b(_0x5b824c._0x17f2f1)],delete _0x3c40f2[_0x5b749b(_0x5b824c._0x424f83)+_0x5b749b(0x2dd)],delete _0x3c40f2[_0x5b749b(_0x5b824c._0x572ca3)+_0x5b749b(_0x5b824c._0x582bbd)+'e'];var _0x489a6a=[_0x3c40f2[_0x5b749b(_0x5b824c._0xf1d1da)],_0x3c40f2[_0x5b749b(0x2ec)],_0x3c40f2['id']][_0x5b749b(_0x5b824c._0x127bfd)](bridgeLinkContext)[_0x5b749b(_0x5b824c._0x23f9eb)](Boolean);if(WidgetMetadata[_0x5b749b(_0x5b824c._0x1c1c9d)+_0x5b749b(_0x5b824c._0x53fc1c)]){if(_0x489a6a&&!BRIDGE_REX_PROFILES[_0x5b749b(_0x5b824c._0x3ad406)+_0x5b749b(_0x5b824c._0xa513c1)](_0x489a6a))return null;var _0x10eaf1=BRIDGE_REX_PROFILES[_0x5b749b(_0x5b824c._0x2f0a23)+_0x5b749b(_0x5b824c._0x2dbeea)](_0x3c40f2);if(!_0x489a6a&&!_0x10eaf1)return null;if(_0x10eaf1)_0x3c40f2=_0x10eaf1;}if(!_0x489a6a&&_0x3c40f2[_0x5b749b(0x37b)]===_0x5b749b(_0x5b824c._0x446a7c)&&/^(?:movie|tv)$/[_0x5b749b(_0x5b824c._0x9ed0c8)](bridgeText(_0x3c40f2[_0x5b749b(0x372)+'e'])))_0x3c40f2[_0x5b749b(_0x5b824c._0x579607)]=_0x3c40f2[_0x5b749b(_0x5b824c._0x51ee3a)+'e'];return _0x3c40f2;}async function bridgeResourceLookup(_0x5b02f1,_0x477578){var _0x106035={_0x962ed8:0x2ec,_0x2a26a7:0x2e8,_0x5c0406:0x2c9,_0x1c48e2:0x24a,_0x2066ad:0x37b,_0x359a44:0x348,_0x37f8a5:0x372,_0x4e3668:0x360,_0xdaee32:0x336,_0x22764b:0x2d1,_0x15d069:0x2aa,_0x560586:0x2d1,_0x1b7ef5:0x34c,_0x16c4cc:0x212,_0x3ed024:0x238,_0x2bc937:0x2fb,_0x337471:0x250,_0x40bc09:0x224,_0x4bfc09:0x338,_0x11cd1f:0x2a3,_0x83948b:0x1ee,_0x5819f4:0x2c2,_0x1954ce:0x2aa,_0x6ce6cd:0x217,_0x5ec7eb:0x37e,_0x140e6a:0x2a6,_0x238a95:0x2aa,_0x2f5591:0x2d4,_0x3533ce:0x2aa,_0x43693b:0x345,_0xfa2e2f:0x2f1,_0x4f6ed3:0x311,_0xa0446a:0x2fe,_0x3e3938:0x27d,_0x49cdca:0x223,_0x328b32:0x338,_0x4bd07c:0x333,_0x4d95f0:0x297,_0x4bcede:0x381,_0x3a0625:0x253,_0x2e1e74:0x2ee,_0x57c7b9:0x213,_0x4bdef8:0x35a,_0x746829:0x334,_0x5e8c74:0x34c,_0x560bdc:0x2ee,_0x299c73:0x2a3},_0x1d789d={_0x56848a:0x33d},_0x4204bb={_0x282f70:0x2d1},_0x43824b={_0x461f4c:0x2d1},_0x11c0a0=_0x354bd9;if(!bridgeHasTmdb()||!bridgeHasTimers()||[_0x5b02f1[_0x11c0a0(0x24c)],_0x5b02f1[_0x11c0a0(_0x106035._0x962ed8)],_0x5b02f1['id']][_0x11c0a0(_0x106035._0x2a26a7)](bridgeLinkContext))return _0x477578(_0x5b02f1);var _0x3c3236=bridgeText(_0x5b02f1[_0x11c0a0(0x30d)+'me']||_0x5b02f1[_0x11c0a0(0x2a6)]||_0x5b02f1[_0x11c0a0(_0x106035._0x5c0406)]||_0x5b02f1[_0x11c0a0(_0x106035._0x1c48e2)]),_0x4cc91d=bridgeText(_0x5b02f1[_0x11c0a0(_0x106035._0x2066ad)]===_0x11c0a0(_0x106035._0x359a44)?_0x5b02f1[_0x11c0a0(_0x106035._0x37f8a5)+'e']:_0x5b02f1[_0x11c0a0(_0x106035._0x2066ad)])[_0x11c0a0(_0x106035._0x4e3668)+_0x11c0a0(_0x106035._0xdaee32)](),_0x1ecd58=/^(?:tv|series)$/[_0x11c0a0(0x2d1)](_0x4cc91d)?'tv':/^(?:movie|film)$/[_0x11c0a0(_0x106035._0x22764b)](_0x4cc91d)?_0x11c0a0(0x35a):'',_0x5547af=/^[1-9]\d{0,11}$/[_0x11c0a0(_0x106035._0x22764b)](bridgeText(_0x5b02f1[_0x11c0a0(_0x106035._0x15d069)]))&&!!_0x1ecd58;if(!_0x5547af&&(!/[a-z]/i[_0x11c0a0(_0x106035._0x560586)](_0x3c3236)||/[\u3400-\u9fff]/[_0x11c0a0(_0x106035._0x560586)](_0x3c3236))||_0x3c3236&&!bridgeSourceOriginalTitle({'originalTitle':_0x3c3236}))return _0x477578(_0x5b02f1);var _0x5f2bc0=_0x5b02f1[_0x11c0a0(_0x106035._0x1b7ef5)]||_0x5b02f1[_0x11c0a0(_0x106035._0x16c4cc)+_0x11c0a0(_0x106035._0x3ed024)]||_0x5b02f1[_0x11c0a0(_0x106035._0x2bc937)+_0x11c0a0(_0x106035._0x337471)]||_0x1ecd58===_0x11c0a0(0x35a)&&_0x5b02f1[_0x11c0a0(_0x106035._0x40bc09)],_0x51ff77=_0x3c3236&&!(_0x5547af&&_0x1ecd58===_0x11c0a0(0x35a)&&!bridgeYear(_0x5f2bc0))?await _0x477578(_0x5b02f1,!![]):null,_0x2820e6=_0x51ff77&&(_0x51ff77[_0x11c0a0(0x244)]||_0x51ff77);if(_0x2820e6&&(!Array[_0x11c0a0(_0x106035._0x4bfc09)](_0x2820e6)||_0x2820e6[_0x11c0a0(_0x106035._0x11cd1f)]&&!_0x51ff77[_0x11c0a0(_0x106035._0x83948b)+_0x11c0a0(_0x106035._0x5819f4)]))return _0x2820e6;try{var _0x7c6bcd={'title':_0x3c3236,'mediaType':_0x1ecd58,'tmdbId':_0x5b02f1[_0x11c0a0(_0x106035._0x1954ce)],'imdbId':_0x5b02f1[_0x11c0a0(0x260)],'season':_0x5b02f1[_0x11c0a0(_0x106035._0x6ce6cd)],'releaseDate':_0x5f2bc0},_0x54cd0c=Date[_0x11c0a0(_0x106035._0x5ec7eb)]()+(0x18db+0x2*-0x5cb+-0x381),_0x13fc41={'remaining':0x3},_0x488b72;if(_0x5547af){var _0x3823d0=await bridgeTmdbMatchDetail({'id':Number(_0x5b02f1[_0x11c0a0(0x2aa)]),'mediaType':_0x1ecd58},_0x54cd0c,_0x13fc41);if(!_0x7c6bcd[_0x11c0a0(_0x106035._0x140e6a)])_0x7c6bcd[_0x11c0a0(0x2a6)]=bridgeSourceOriginalTitle({'originalTitle':bridgeCandidateTitle(_0x3823d0,_0x1ecd58)});if(!_0x3823d0||Number(_0x3823d0['id'])!==Number(_0x5b02f1[_0x11c0a0(_0x106035._0x238a95)])||_0x3823d0[_0x11c0a0(_0x106035._0x2f5591)+'pe']&&_0x3823d0[_0x11c0a0(_0x106035._0x2f5591)+'pe']!==_0x1ecd58||!bridgeCandidateScore(_0x3823d0,_0x7c6bcd,_0x1ecd58))_0x488b72=null;else _0x488b72={'id':Number(_0x5b02f1[_0x11c0a0(_0x106035._0x3533ce)]),'mediaType':_0x1ecd58,'detail':_0x3823d0};}else _0x488b72=await bridgeFindTmdb(_0x7c6bcd,_0x54cd0c,_0x13fc41);if(!_0x488b72)return _0x2820e6||_0x477578(_0x5b02f1);var _0x53bf57=_0x488b72[_0x11c0a0(_0x106035._0x43693b)]||_0x488b72[_0x11c0a0(_0x106035._0xfa2e2f)]||{},_0x2fb539=_0x53bf57[_0x11c0a0(_0x106035._0x4f6ed3)+_0x11c0a0(0x315)+'es'],_0x10cfe1=[bridgeCandidateTitle(_0x53bf57,_0x488b72[_0x11c0a0(0x372)+'e']),_0x488b72[_0x11c0a0(0x372)+'e']==='tv'?_0x53bf57[_0x11c0a0(_0x106035._0xa0446a)+_0x11c0a0(_0x106035._0x3e3938)]:_0x53bf57[_0x11c0a0(_0x106035._0xa0446a)+_0x11c0a0(_0x106035._0x49cdca)]];if(_0x2fb539&&Array[_0x11c0a0(_0x106035._0x328b32)](_0x2fb539[_0x11c0a0(_0x106035._0x4bd07c)]||_0x2fb539[_0x11c0a0(_0x106035._0x4d95f0)]))_0x10cfe1=_0x10cfe1[_0x11c0a0(0x27b)]((_0x2fb539[_0x11c0a0(0x333)]||_0x2fb539[_0x11c0a0(_0x106035._0x4d95f0)])[_0x11c0a0(_0x106035._0x4bcede)](0xb*0x2b8+-0x1*-0x1a56+-0x2e*0x139,0xaf5+0x92*0x25+-0x1ff1)[_0x11c0a0(0x2ee)](function(_0x2e77a9){var _0x550feb=_0x11c0a0;return _0x2e77a9&&_0x2e77a9[_0x550feb(0x2a6)];}));_0x10cfe1=Array[_0x11c0a0(_0x106035._0x3a0625)](new Set(_0x10cfe1[_0x11c0a0(_0x106035._0x2e1e74)](function(_0x247cf5){return bridgeSourceOriginalTitle({'originalTitle':_0x247cf5});})[_0x11c0a0(0x274)](Boolean)))[_0x11c0a0(_0x106035._0x57c7b9)](function(_0x23bc57,_0x42c0ae){var _0x201448=_0x11c0a0;return Number(/[\u3400-\u9fff]/[_0x201448(_0x43824b._0x461f4c)](_0x42c0ae))-Number(/[\u3400-\u9fff]/[_0x201448(_0x43824b._0x461f4c)](_0x23bc57));})[_0x11c0a0(_0x106035._0x4bcede)](0x240b*0x1+-0x1*-0x2271+-0x467c,0x22e6+-0x427+0x10f*-0x1d);var _0x44f68c=_0x488b72[_0x11c0a0(_0x106035._0x37f8a5)+'e']===_0x11c0a0(_0x106035._0x4bdef8)&&bridgeCandidateYear(_0x53bf57,_0x11c0a0(_0x106035._0x4bdef8));if(_0x10cfe1[_0x11c0a0(_0x106035._0x11cd1f)]&&(!_0x3c3236||_0x10cfe1[_0x11c0a0(_0x106035._0x2a26a7)](function(_0x2bf602){var _0x5797d1=_0x11c0a0;return/[\u3400-\u9fff]/[_0x5797d1(_0x4204bb._0x282f70)](_0x2bf602);}))){var _0x4c99f4=Object[_0x11c0a0(_0x106035._0x746829)]({},_0x5b02f1,{'type':_0x488b72[_0x11c0a0(_0x106035._0x37f8a5)+'e'],'searchTitles':_0x10cfe1},!_0x3c3236?{'seriesName':_0x10cfe1[0x171*0x1+-0x1beb+0x1a7a]}:{},_0x44f68c&&!_0x5b02f1[_0x11c0a0(_0x106035._0x5e8c74)]?{'year':String(_0x44f68c)}:{});if(!_0x2820e6?.[_0x11c0a0(_0x106035._0x11cd1f)])return _0x477578(_0x4c99f4);var _0x315cf9=await _0x477578(_0x4c99f4,![],_0x2820e6[_0x11c0a0(_0x106035._0x560bdc)](function(_0x43ec72){var _0x1c764a=_0x11c0a0;return _0x43ec72[_0x1c764a(0x356)+_0x1c764a(_0x1d789d._0x56848a)];}));return _0x2820e6[_0x11c0a0(0x27b)](_0x315cf9);}}catch(_0x30c412){if(_0x2820e6?.[_0x11c0a0(_0x106035._0x299c73)])return _0x2820e6;}return _0x2820e6||_0x477578(_0x5b02f1);}async function searchSubtitle(_0x36ece1){var _0x286d91={_0x55b3cd:0x2e2,_0x53c0f1:0x2ec,_0x81890a:0x35d,_0x4f4975:0x215,_0x33a4c2:0x381,_0x1f3404:0x2a3,_0x2e1587:0x26f,_0x5ed643:0x2d1,_0x517ff8:0x24c,_0x477933:0x2e8,_0x1509d1:0x2aa,_0x38cac7:0x338},_0x86d57={_0x1578ff:0x23c},_0x1e86dd=_0x354bd9;_0x36ece1=_0x36ece1||{};var _0x2e81c0=bridgeText(_0x36ece1[_0x1e86dd(_0x286d91._0x55b3cd)+_0x1e86dd(0x23f)]),_0x5d9c1e=bridgeText(_0x36ece1[_0x1e86dd(_0x286d91._0x53c0f1)]||_0x36ece1[_0x1e86dd(0x328)]),_0x5d0f8d=bridgeNetworkRoute(_0x36ece1),_0x16a78e=[_0x5d0f8d[_0x1e86dd(_0x286d91._0x81890a)],_0x5d0f8d[_0x1e86dd(0x2ab)]][_0x1e86dd(_0x286d91._0x4f4975)](function(_0x23d74f){var _0x295e9a=_0x1e86dd;return _0x23d74f&&_0x5d9c1e[_0x295e9a(_0x86d57._0x1578ff)](_0x23d74f+'/')===-0x5e3+0x3*-0x5f3+0x17bc;});!_0x2e81c0&&_0x16a78e&&(_0x2e81c0=(_0x5d9c1e[_0x1e86dd(_0x286d91._0x33a4c2)](_0x16a78e[_0x1e86dd(_0x286d91._0x1f3404)])[_0x1e86dd(_0x286d91._0x2e1587)](/^\/bridge\/(?:media|fw)\/play\/([A-Za-z0-9_-]{32})(?:[?#]|$)/)||[])[-0x2*0x1121+-0xeca*-0x1+-0x1379*-0x1]);var _0x118461;if(/^[A-Za-z0-9_-]{32}$/[_0x1e86dd(_0x286d91._0x5ed643)](_0x2e81c0||''))_0x118461={'subtitleKey':_0x2e81c0};else{if(/^https?:\/\//i[_0x1e86dd(0x2d1)](_0x5d9c1e))_0x118461={'playbackUrl':_0x5d9c1e};else{var _0x20d75d=bridgeResourceParams(_0x36ece1);if(!_0x20d75d||!([_0x20d75d[_0x1e86dd(_0x286d91._0x517ff8)],_0x20d75d['id'],_0x20d75d[_0x1e86dd(0x2ec)]][_0x1e86dd(_0x286d91._0x477933)](bridgeLinkContext)||/^[1-9]\d{0,11}$/[_0x1e86dd(_0x286d91._0x5ed643)](bridgeText(_0x20d75d[_0x1e86dd(_0x286d91._0x1509d1)]))||/^tt\d{7,10}$/[_0x1e86dd(0x2d1)](bridgeText(_0x20d75d[_0x1e86dd(0x260)]))))return[];_0x118461={'params':_0x20d75d};}}var _0x568a47=await callBridge(_0x5d0f8d,_0x1e86dd(0x2e2)+'s',_0x118461);return Array[_0x1e86dd(_0x286d91._0x38cac7)](_0x568a47)?_0x568a47:[];}async function loadSubtitle(_0x21e4c2){var _0x7dd6b4={_0x449ea8:0x21d,_0x41f300:0x201,_0x1f6760:0x2e2,_0x4342ac:0x2d1,_0x2d73a1:0x266,_0xf262:0x2ee},_0x1f24af={_0x132318:0x328,_0x123872:0x2a6,_0x19799d:0x2c9,_0x233f01:0x1e5},_0x58bb2d={_0x28ae07:0x328,_0x470456:0x340,_0x513cdc:0x2d1,_0x2e6699:0x328},_0x31df4e=_0x354bd9;_0x21e4c2=_0x21e4c2||{};var _0x22d779=!WidgetMetadata[_0x31df4e(_0x7dd6b4._0x449ea8)+_0x31df4e(_0x7dd6b4._0x41f300)]?bridgeText(_0x21e4c2[_0x31df4e(_0x7dd6b4._0x1f6760)+'Id']||_0x21e4c2['id']):'';if(/^[A-Za-z0-9_-]{32}\/\d{1,5}\.(?:srt|vtt|ass|ssa)$/[_0x31df4e(_0x7dd6b4._0x4342ac)](_0x22d779))return await bridgeReachableServer(bridgeNetworkRoute(_0x21e4c2))+(_0x31df4e(_0x7dd6b4._0x2d73a1)+_0x31df4e(0x295)+_0x31df4e(0x20e))+_0x22d779;return(await searchSubtitle(_0x21e4c2))[_0x31df4e(0x274)](function(_0x1260bb){var _0x403068=_0x31df4e;return _0x1260bb&&typeof _0x1260bb[_0x403068(_0x58bb2d._0x28ae07)]===_0x403068(_0x58bb2d._0x470456)&&/^https?:\/\//i[_0x403068(_0x58bb2d._0x513cdc)](_0x1260bb[_0x403068(_0x58bb2d._0x2e6699)]);})[_0x31df4e(_0x7dd6b4._0xf262)](function(_0x20ddd7){var _0x33fab4=_0x31df4e;return{'id':_0x20ddd7['id'],'url':_0x20ddd7[_0x33fab4(_0x1f24af._0x132318)],'title':bridgeText(_0x20ddd7[_0x33fab4(_0x1f24af._0x123872)]||_0x20ddd7[_0x33fab4(_0x1f24af._0x19799d)])||'字幕','lang':bridgeText(_0x20ddd7[_0x33fab4(0x2a5)]||_0x20ddd7[_0x33fab4(_0x1f24af._0x233f01)])};});}async function loadResource(_0x32297a){var _0x4f03df={_0x756a17:0x24c,_0x28289c:0x2ec,_0x474859:0x2ee,_0x52cc9f:0x2d1,_0x147e7f:0x354,_0x282221:0x31c,_0x40f27e:0x221,_0x3851cf:0x338,_0x1c3e54:0x291,_0xdfa338:0x2a3,_0x44a9b5:0x2bf,_0x9cea50:0x226,_0x9d93b0:0x202,_0x25484b:0x255,_0x266ff4:0x279,_0x4b65db:0x346,_0x55e152:0x270},_0x36abbf={_0x1c5de4:0x31d,_0x1f251a:0x2c6,_0x1d98e9:0x2c9,_0x54e978:0x1e3,_0x999e39:0x334,_0x5aa4a7:0x23c,_0x2e896a:0x228},_0x449de1={_0x220347:0x1ea,_0x27c565:0x2d1,_0x352b55:0x328},_0x887631={_0x22a885:0x23a},_0x2e5495=_0x354bd9;try{var _0x54db50=bridgeResourceParams(_0x32297a);if(!_0x54db50)return[];var _0x20c7b1=bridgeNetworkRoute(_0x32297a),_0x5eefcd=[_0x54db50[_0x2e5495(_0x4f03df._0x756a17)],_0x54db50[_0x2e5495(_0x4f03df._0x28289c)],_0x54db50['id']][_0x2e5495(_0x4f03df._0x474859)](bridgeLinkContext)[_0x2e5495(0x215)](Boolean),_0x3004b5=/^(?:1|true)$/i[_0x2e5495(_0x4f03df._0x52cc9f)](bridgeText(_0x54db50[_0x2e5495(_0x4f03df._0x147e7f)]));delete _0x54db50[_0x2e5495(_0x4f03df._0x147e7f)];var _0x3a3b75=function(_0x514101,_0x334e01,_0x20d98d){var _0x3a8bb6=_0x2e5495;return callBridge(_0x20c7b1,_0x3a8bb6(_0x887631._0x22a885),{'params':_0x514101,'refresh':_0x3004b5,'prepareDirect':!![],'moduleRequest':!![],'includeResourceCoverage':_0x334e01,'skipSearchSites':_0x20d98d});},_0x3b6ad2=BRIDGE_REX_PROFILES?.[_0x2e5495(_0x4f03df._0x282221)+_0x2e5495(_0x4f03df._0x40f27e)](_0x5eefcd||_0x54db50);if(!_0x3b6ad2)await bridgeRememberPreference(_0x32297a);var _0x33473f=await(_0x3b6ad2?_0x3a3b75(_0x54db50):bridgeResourceLookup(_0x54db50,_0x3a3b75));if(!Array[_0x2e5495(_0x4f03df._0x3851cf)](_0x33473f))throw new Error(_0x2e5495(_0x4f03df._0x1c3e54)+_0x2e5495(0x2b8)+'无效');var _0x2d8555=_0x33473f[_0x2e5495(0x274)](function(_0x5f35c4){var _0x2e80f2=_0x2e5495;return _0x5f35c4&&typeof _0x5f35c4===_0x2e80f2(_0x449de1._0x220347)&&/^https?:\/\//i[_0x2e80f2(_0x449de1._0x27c565)](bridgeText(_0x5f35c4[_0x2e80f2(_0x449de1._0x352b55)]));});if(_0x33473f[_0x2e5495(0x2a3)]&&!_0x2d8555[_0x2e5495(_0x4f03df._0xdfa338)])throw new Error(_0x2e5495(0x306)+'地址');return _0x2d8555[_0x2e5495(0x2ee)](function(_0x3ca382){var _0x5eb0db=_0x2e5495,_0x4be088=bridgeText(_0x3ca382[_0x5eb0db(_0x36abbf._0x1c5de4)+_0x5eb0db(_0x36abbf._0x1f251a)]),_0x4a2d6b=bridgeText(_0x3ca382[_0x5eb0db(_0x36abbf._0x1d98e9)])||_0x5eb0db(_0x36abbf._0x54e978);return Object[_0x5eb0db(_0x36abbf._0x999e39)]({},_0x3ca382,{'name':_0x4be088&&_0x4a2d6b!==_0x4be088&&_0x4a2d6b[_0x5eb0db(_0x36abbf._0x5aa4a7)](_0x4be088+_0x5eb0db(_0x36abbf._0x2e896a))!==0x1*0x168b+-0xf9d+-0x6ee?_0x4be088+_0x5eb0db(_0x36abbf._0x2e896a)+_0x4a2d6b:_0x4a2d6b});});}catch(_0x46ba5c){if(_0x46ba5c&&_0x46ba5c[_0x2e5495(_0x4f03df._0x44a9b5)]===_0x2e5495(_0x4f03df._0x9cea50)+_0x2e5495(_0x4f03df._0x9d93b0)+_0x2e5495(0x36e)+'E')throw new Error(_0x2e5495(_0x4f03df._0x25484b)+_0x2e5495(_0x4f03df._0x266ff4));throw new Error(_0x2e5495(_0x4f03df._0x4b65db)+_0x2e5495(_0x4f03df._0x55e152));}}async function search(_0x2fdf0c){var _0x29c95b={_0x33d3f:0x21d,_0x30e008:0x221,_0x804bb3:0x23b,_0x3f5b15:0x21b,_0x60b584:0x338,_0x3da2d3:0x300,_0x3c2082:0x335,_0x5e369f:0x270},_0x508a64=_0x354bd9;try{var _0x9e0899=bridgeNetworkRoute(_0x2fdf0c);if(WidgetMetadata[_0x508a64(_0x29c95b._0x33d3f)+_0x508a64(0x201)]){_0x2fdf0c=BRIDGE_REX_PROFILES[_0x508a64(0x31b)+_0x508a64(0x204)](_0x2fdf0c);if(!_0x2fdf0c)return[];}if(!BRIDGE_REX_PROFILES?.[_0x508a64(0x31c)+_0x508a64(_0x29c95b._0x30e008)](_0x2fdf0c)){await bridgeRememberPreference(_0x2fdf0c);if(bridgeTmdbEnabled(_0x2fdf0c)&&bridgeHasTmdb())bridgeLoadTmdbShared()[_0x508a64(_0x29c95b._0x804bb3)](function(){});}var _0x60ce02=await callBridge(_0x9e0899,_0x508a64(_0x29c95b._0x3f5b15),{'params':bridgeSourceParams(_0x2fdf0c)});if(!Array[_0x508a64(_0x29c95b._0x60b584)](_0x60ce02))throw new Error(_0x508a64(_0x29c95b._0x3da2d3));return await bridgeNativeItems(_0x60ce02,_0x2fdf0c);}catch(_0x2b5bc6){throw new Error(_0x508a64(_0x29c95b._0x3c2082)+_0x508a64(_0x29c95b._0x5e369f));}}

var BRIDGE_REX_SITE_TYPES = {"nodejs_wogg":{"defaultType":"video","categories":{"1":"video","2":"video","3":"video","4":"video","5":"music","6":"shortDrama","44":"video"}},"nodejs_duoduo":{"defaultType":"video","categories":{"1":"video","2":"video","3":"video","4":"video","5":"shortDrama","20":"video"}},"nodejs_guazi":{"defaultType":"video","categories":{"1":"video","2":"video","3":"video","4":"video","64":"shortDrama","70":"video","71":"video","72":"music","73":"video","74":"shortDrama"}},"nodejs_wexDuBoKu":{"defaultType":"video","categories":{"1":"video","2":"video","3":"video","4":"video","13":"video","14":"video","15":"video","20":"video","21":"shortDrama"}},"nodejs_appv7dashixiong":{"defaultType":"video","categories":{"1":"video","2":"video","3":"video","4":"video","58":"video","62":"video","63":"shortDrama","64":"shortDrama"}},"nodejs_appv7fenzhu":{"defaultType":"video","categories":{"20":"video","30":"video","36":"video","37":"video","38":"video","41":"shortDrama","42":"video","43":"video"}},"nodejs_appv7zhuijudaren":{"defaultType":"video","categories":{"1":"video","2":"video","3":"video","4":"video","27":"video","28":"shortDrama","29":"video"}},"nodejs_appv7xiaoyouzi":{"defaultType":"video","categories":{"1":"video","2":"video","3":"video","4":"video","25":"video","26":"shortDrama","27":"shortDrama"}},"nodejs_appv7mengtaiqi":{"defaultType":"video","categories":{"1":"video","2":"video","3":"video","4":"video","5":"video","20":"video","22":"shortDrama"}},"nodejs_appv7xiaohuangren":{"defaultType":"video","categories":{"1":"video","2":"video","3":"video","4":"video","21":"video","22":"shortDrama"}},"nodejs_bobo":{"defaultType":"video","categories":{"1":"video","2":"video","3":"video","4":"video","26":"shortDrama"}},"nodejs_wexaitiantang":{"defaultType":"video","categories":{"6":"video","7":"video","8":"video","9":"video","10":"video","11":"video","12":"video","13":"video","14":"video","15":"video","16":"video","20":"video","21":"video","22":"video","23":"video","24":"video","25":"video","26":"video","27":"video","28":"video","29":"video","30":"video","31":"video","32":"video","33":"video","34":"video","36":"shortDrama","37":"video"}},"nodejs_juxiafan":{"defaultType":"video","categories":{"1":"video","2":"video","3":"video","4":"video","20":"shortDrama","21":"video","22":"shortDrama","23":"video"}},"nodejs_manjuhuolong":{"defaultType":"shortDrama","categories":{"manju":"shortDrama","rank_hot_play_comics":"shortDrama","rank_hot_play_drama":"shortDrama","rank_hot_search":"shortDrama"}},"nodejs_manjuqimao":{"defaultType":"shortDrama","categories":{"0":"shortDrama"}},"nodejs_manjuhongguo":{"defaultType":"shortDrama","categories":{"rank_home":"shortDrama","short_play":"shortDrama","comic_series":"shortDrama","ai_short_play":"shortDrama","rank_recommend":"shortDrama","rank_hot":"shortDrama","rank_zhenguo":"shortDrama","rank_new":"shortDrama","rank_search":"shortDrama","rank_must_watch":"shortDrama","rank_collect":"shortDrama","rank_human_recommend":"shortDrama","rank_human_hot":"shortDrama","rank_human_new":"shortDrama","rank_human_search":"shortDrama","rank_human_must_watch":"shortDrama","rank_human_collect":"shortDrama","rank_comic_recommend":"shortDrama","rank_comic_hot":"shortDrama","rank_comic_new":"shortDrama","rank_comic_search":"shortDrama","rank_ai_recommend":"shortDrama","rank_ai_hot":"shortDrama","rank_ai_new":"shortDrama","rank_ai_search":"shortDrama","rank_ai_must_watch":"shortDrama","rank_ai_collect":"shortDrama"}},"nodejs_manjuxifan":{"defaultType":"shortDrama","categories":{"all":"shortDrama","board_recommend":"shortDrama","board_all":"shortDrama","board_hot":"shortDrama","board_new":"shortDrama","board_search":"shortDrama"}},"nodejs_hema":{"defaultType":"video","categories":{"drama_all":"shortDrama","manju_all":"shortDrama","rank_hot":"video","rank_rise":"video","rank_new":"video","rank_search":"video"}},"nodejs_baiduduanju":{"defaultType":"shortDrama","categories":{"3":"shortDrama","4":"shortDrama","1001":"shortDrama","1002":"shortDrama","1003":"shortDrama","1006":"shortDrama","2001":"shortDrama","2002":"shortDrama","2005":"shortDrama","2006":"shortDrama","2007":"shortDrama","2008":"shortDrama","2009":"shortDrama","2010":"shortDrama","2011":"shortDrama","2013":"shortDrama","2014":"shortDrama","2015":"shortDrama","2017":"shortDrama","2018":"shortDrama","2019":"shortDrama","2020":"shortDrama"}},"nodejs_duanjuqimiao":{"defaultType":"shortDrama","categories":{"0":"shortDrama","3":"shortDrama","12":"shortDrama","17":"shortDrama","27":"shortDrama","30":"shortDrama","31":"shortDrama","37":"shortDrama","41":"shortDrama","62":"shortDrama","72":"shortDrama","92":"shortDrama","106":"shortDrama","107":"shortDrama","108":"shortDrama","113":"shortDrama","117":"shortDrama","118":"shortDrama","125":"shortDrama","128":"shortDrama","133":"shortDrama","156":"shortDrama","161":"shortDrama","188":"shortDrama","189":"shortDrama","191":"shortDrama","196":"shortDrama","239":"shortDrama","248":"shortDrama","259":"shortDrama","300":"shortDrama","305":"shortDrama","312":"shortDrama","313":"shortDrama","317":"shortDrama","327":"shortDrama","335":"shortDrama","342":"shortDrama","343":"shortDrama","345":"shortDrama","357":"shortDrama","371":"shortDrama","402":"shortDrama","403":"shortDrama","419":"video","423":"shortDrama","427":"shortDrama","464":"shortDrama","465":"shortDrama","467":"shortDrama","480":"shortDrama","483":"shortDrama","492":"shortDrama","501":"shortDrama","507":"shortDrama","524":"shortDrama","526":"shortDrama","527":"shortDrama","528":"shortDrama","530":"shortDrama","533":"shortDrama","544":"shortDrama","556":"shortDrama","557":"shortDrama","558":"shortDrama","564":"shortDrama","565":"shortDrama","566":"shortDrama","568":"shortDrama","569":"shortDrama","570":"shortDrama","571":"shortDrama","572":"shortDrama","573":"shortDrama","576":"shortDrama","581":"shortDrama","582":"shortDrama","583":"shortDrama","586":"shortDrama","590":"shortDrama","592":"shortDrama","593":"shortDrama","594":"shortDrama","598":"shortDrama","608":"shortDrama","609":"shortDrama","610":"shortDrama","612":"shortDrama","613":"shortDrama","614":"shortDrama","617":"shortDrama","622":"shortDrama","630":"shortDrama","636":"shortDrama","638":"shortDrama","670":"shortDrama","671":"shortDrama","700":"shortDrama","702":"shortDrama","706":"shortDrama","707":"shortDrama","708":"shortDrama","710":"shortDrama","712":"shortDrama","713":"shortDrama","714":"shortDrama","717":"shortDrama","718":"shortDrama","719":"shortDrama","721":"shortDrama","723":"shortDrama","724":"shortDrama","728":"shortDrama","730":"shortDrama","732":"shortDrama","733":"shortDrama","734":"shortDrama","735":"shortDrama","736":"shortDrama","739":"shortDrama","740":"shortDrama","741":"shortDrama","744":"shortDrama","745":"shortDrama","746":"shortDrama","756":"shortDrama","773":"shortDrama","777":"shortDrama","778":"shortDrama","787":"shortDrama","788":"shortDrama","789":"shortDrama","790":"shortDrama","791":"shortDrama","792":"shortDrama","793":"shortDrama","797":"shortDrama","799":"shortDrama","812":"shortDrama","814":"shortDrama","816":"shortDrama","817":"shortDrama","828":"shortDrama","830":"shortDrama","832":"shortDrama","840":"shortDrama","843":"shortDrama","844":"shortDrama","849":"shortDrama","852":"shortDrama","855":"shortDrama","857":"shortDrama","864":"shortDrama","868":"shortDrama","878":"shortDrama","894":"shortDrama","907":"shortDrama","909":"shortDrama","911":"video","945":"shortDrama","946":"shortDrama","954":"shortDrama","958":"shortDrama","961":"shortDrama","972":"shortDrama","973":"shortDrama","1200":"shortDrama","1202":"shortDrama","1203":"shortDrama","1217":"shortDrama","1220":"shortDrama","1223":"shortDrama","1226":"shortDrama","1229":"shortDrama","1233":"shortDrama","1242":"shortDrama","1245":"shortDrama","1248":"shortDrama","1249":"shortDrama","1250":"shortDrama","1251":"shortDrama","1252":"shortDrama","1269":"shortDrama","1270":"shortDrama","1272":"shortDrama","1273":"shortDrama","1285":"shortDrama","1286":"shortDrama","1287":"shortDrama","1290":"shortDrama","1293":"shortDrama","1294":"shortDrama","1295":"shortDrama","1296":"shortDrama","1299":"shortDrama","1300":"shortDrama","1345":"shortDrama","1383":"shortDrama"}},"nodejs_duanjuweiguan":{"defaultType":"shortDrama","categories":{"全部":"shortDrama","逆袭":"shortDrama","都市":"shortDrama","古装":"shortDrama","家庭":"shortDrama","复仇":"shortDrama","动漫":"video","甜宠":"shortDrama","重生":"shortDrama","战神":"shortDrama","神医":"shortDrama","萌宝":"shortDrama","豪门":"shortDrama","悬疑":"shortDrama","穿越":"shortDrama","赘婿":"shortDrama"}},"nodejs_bookaiyueting":{"defaultType":"audiobook","categories":{"1":"audiobook","2":"audiobook"}},"nodejs_bookhema":{"defaultType":"audiobook","categories":{"1":"audiobook","3":"audiobook","9":"audiobook","12":"audiobook","13":"audiobook","15":"audiobook","17":"audiobook","39":"audiobook","-1":"audiobook"}},"nodejs_bookhongguo":{"defaultType":"audiobook","categories":{"0":"audiobook"}},"nodejs_musicaiqingting":{"defaultType":"video","categories":{"3":"video","5":"video","7":"video","19":"video","31":"video","44":"video","59":"video","69":"video","83":"video","85":"video","99":"video","111":"video","129":"video","139":"video","151":"video","169":"video","187":"video","202":"video","217":"video","239":"video","254":"video","257":"video","259":"video","281":"video","291":"video","308":"video","316":"video","327":"video","342":"video","351":"video","357":"video","429":"video","430":"video","431":"video","432":"video","433":"video","434":"video","435":"video","436":"video","438":"video","439":"video","440":"video","441":"video","442":"music"}},"nodejs_musicaiwy":{"defaultType":"music","categories":{"sheet":"music","rank":"music"}},"nodejs_musicaiqq":{"defaultType":"music","categories":{"sheet":"music","rank":"music"}},"nodejs_musicaikg":{"defaultType":"music","categories":{"sheet":"music","rank":"music"}},"nodejs_musicaikuwoa":{"defaultType":"music","categories":{"0":"music","1":"music","2":"music","3":"music","4":"music","5":"music","6":"music","7":"music","8":"music","9":"music"}},"nodejs_musicaikuwo":{"defaultType":"music","categories":{"singerlist":"music","playtype":"music","list":"music","albumlist":"music"}},"nodejs_musicai163":{"defaultType":"music","categories":{"singerlist":"music","playlists":"music","list":"music","albumlist":"music"}},"nodejs_bilibili":{"defaultType":"video","categories":{"一口气沙雕动漫":"video","动漫合集":"video","纪录片超清":"video","演唱会超清":"video","美食超清":"video","食谱":"video","体育超清":"video","球星":"video","旅游":"video","风景4K":"video","说案":"video","知名UP主":"video","探索发现超清":"video","鬼畜":"video","搞笑超清":"video","儿童超清":"video","动物世界超清":"video","相声小品超清":"video","戏曲":"video","解说":"video","演讲":"video","小姐姐超清":"video","荒野求生超清":"video","健身":"video","帕梅拉":"video","太极拳":"video","广场舞":"video","舞蹈":"video","音乐":"music","歌曲":"music","MV4K":"video","舞曲超清":"video","4K":"video","电影":"video","电视剧":"video","白噪音超清":"video","考公考证":"video","平面设计教学":"video","软件教程":"video","Windows":"video"}},"nodejs_biliych":{"defaultType":"music","categories":{"演唱会超清":"music","粤语歌曲超清":"music","2022年热们歌曲超清":"music","抖音神曲超清":"music","经典老歌超清":"music","DJ歌曲超清":"music","网红翻唱歌曲超清":"music","韩国女团演唱会超清":"music"}},"nodejs_少儿教育":{"defaultType":"video","categories":{"儿童早教":"video","儿童启蒙故事":"video","儿童英语启蒙":"video","儿童歌曲":"music","儿童绘画":"video","睡前故事":"video","儿童动画":"video","儿童音乐":"music","儿童安全教育":"video","贝瓦儿歌":"video","悟空识字":"video","宝宝巴士":"video","儿歌多多":"video","学而思":"video"}}};
var BRIDGE_REX_PROFILES = (function () {
(function(_0x45617e,_0x1bb636){var _0x4cfa09={_0xe14a96:0x179,_0x2a82fa:0x18a,_0x160996:0x159,_0x4ff8e8:0x17a,_0x449126:0x188,_0x2a722b:0x18b,_0x1c2a31:0x165},_0x370674=_0x487b,_0x5243a1=_0x45617e();while(!![]){try{var _0x1a754c=-parseInt(_0x370674(_0x4cfa09._0xe14a96))/(0x14bf+0x681+-0x1b3f)+-parseInt(_0x370674(0x184))/(-0x69b+-0x143c+0x1ad9)*(parseInt(_0x370674(_0x4cfa09._0x2a82fa))/(-0x1*-0x1add+-0x9f9*-0x3+-0x38c5))+-parseInt(_0x370674(0x15d))/(-0x4*0x46+-0xfde+0x35*0x52)*(-parseInt(_0x370674(_0x4cfa09._0x160996))/(-0x1*0x8cd+0x8*-0x45d+0x15dd*0x2))+parseInt(_0x370674(_0x4cfa09._0x4ff8e8))/(-0x3*0x806+0x2255+-0xa3d)+-parseInt(_0x370674(0x176))/(0x223b+-0x1*0x1a5+-0x208f)*(-parseInt(_0x370674(0x16c))/(-0x2*0xa47+-0x234f+0x1*0x37e5))+parseInt(_0x370674(0x167))/(-0x71*-0x1f+0x3*0xbce+0xa*-0x4e8)*(parseInt(_0x370674(_0x4cfa09._0x449126))/(0xe*0x206+-0x216b+0x521))+parseInt(_0x370674(_0x4cfa09._0x2a722b))/(-0x8*-0x2ef+0x845+0x2*-0xfd9)*(-parseInt(_0x370674(_0x4cfa09._0x1c2a31))/(0x64d*-0x1+-0x22d5+0x292e));if(_0x1a754c===_0x1bb636)break;else _0x5243a1['push'](_0x5243a1['shift']());}catch(_0x5ab313){_0x5243a1['push'](_0x5243a1['shift']());}}}(_0x2210,-0xe971b+0x1*-0x148715+-0x1c03*-0x1af));function bridgeProfileAcceptsLink(_0x12b28f){var _0x11acb0={_0x19f577:0x160,_0x2744fe:0x187,_0xf9299c:0x174,_0x3839d4:0x14b,_0x5b2a9b:0x185},_0x43b56a={_0x2659c7:0x17c,_0x192591:0x150},_0x1b4d47={_0xaf9376:0x157,_0x354f07:0x17f},_0x127b5e=_0x487b,_0x1ba6d4=_0x12b28f&&bridgeSiteModule(_0x12b28f[_0x127b5e(0x150)]);if(!_0x1ba6d4)return![];var _0x4d0430=bridgeText(_0x12b28f[_0x127b5e(_0x11acb0._0x19f577)+'Id']);if(_0x4d0430===_0x127b5e(_0x11acb0._0x2744fe)+'__'){var _0x2dc18c=(WidgetMetadata[_0x127b5e(0x16b)+_0x127b5e(0x14f)]||[])[_0x127b5e(_0x11acb0._0xf9299c)](function(_0x1078d6){var _0xd0d274=_0x127b5e;return _0x1078d6[_0xd0d274(_0x1b4d47._0xaf9376)]===_0xd0d274(_0x1b4d47._0x354f07)+'te';});return!!_0x2dc18c&&_0x2dc18c[_0x127b5e(0x15f)+_0x127b5e(0x16e)][_0x127b5e(_0x11acb0._0x3839d4)](function(_0x1a9c64){var _0x1e9d46=_0x127b5e;return _0x1a9c64[_0x1e9d46(_0x43b56a._0x2659c7)]===_0x12b28f[_0x1e9d46(_0x43b56a._0x192591)];});}return!_0x4d0430||_0x1ba6d4[_0x127b5e(_0x11acb0._0x5b2a9b)][-0x22de+-0x1d2a*-0x1+0x5b5][_0x127b5e(0x15f)+_0x127b5e(0x16e)][_0x127b5e(_0x11acb0._0x3839d4)](function(_0x4d4ac6){var _0x42ffaa=_0x127b5e;return _0x4d4ac6[_0x42ffaa(0x17c)]===_0x4d0430;});}function bridgeMusicTrack(_0x488b32){var _0x16534b={_0x388b86:0x15b,_0x4dc4a9:0x170,_0x466bb1:0x158,_0x4f0eb2:0x17d,_0x165ae5:0x168},_0x857796=_0x487b;if(!_0x488b32||_0x488b32[_0x857796(_0x16534b._0x388b86)]!==_0x857796(0x177)||_0x488b32['id']==null||!(_0x488b32[_0x857796(_0x16534b._0x4dc4a9)]||_0x488b32[_0x857796(_0x16534b._0x466bb1)]))return null;return Object[_0x857796(_0x16534b._0x4f0eb2)]({},_0x488b32,{'mediaType':_0x857796(_0x16534b._0x165ae5)});}function _0x487b(_0x273e59,_0x239372){var _0x1a081e=_0x2210();return _0x487b=function(_0x272075,_0x5224ea){_0x272075=_0x272075-(0x1df0+-0x4f9*0x6+0x130);var _0x534931=_0x1a081e[_0x272075];return _0x534931;},_0x487b(_0x273e59,_0x239372);}function bridgeProfileType(_0x10c597,_0x39bd2c,_0x511070){var _0x480cf5={_0x2e24ff:0x150,_0x5e978f:0x160,_0x22f070:0x189,_0x9502f:0x15c,_0x12b9a7:0x175,_0x22e6d6:0x189,_0x1360fc:0x15c,_0x16253a:0x181,_0x4eb43c:0x154,_0x477260:0x15e,_0x5168ad:0x17b,_0x1edf76:0x14d},_0x500e43=_0x487b,_0xaddd4a=bridgeText(_0x10c597&&_0x10c597[_0x500e43(_0x480cf5._0x2e24ff)]),_0x3bc1c9=bridgeText(_0x10c597&&_0x10c597[_0x500e43(_0x480cf5._0x5e978f)+'Id']),_0x4ba0bc=Object[_0x500e43(0x175)+'e'][_0x500e43(_0x480cf5._0x22f070)+_0x500e43(_0x480cf5._0x9502f)][_0x500e43(0x161)](BRIDGE_REX_SITE_TYPES,_0xaddd4a)&&BRIDGE_REX_SITE_TYPES[_0xaddd4a];if(_0x4ba0bc&&Object[_0x500e43(_0x480cf5._0x12b9a7)+'e'][_0x500e43(_0x480cf5._0x22e6d6)+_0x500e43(_0x480cf5._0x1360fc)][_0x500e43(0x161)](_0x4ba0bc[_0x500e43(0x181)+'es'],_0x3bc1c9))return _0x4ba0bc[_0x500e43(_0x480cf5._0x16253a)+'es'][_0x3bc1c9];if(/^(?:song|album|albumList|playlist|radio|genre)$/[_0x500e43(0x151)](bridgeText(_0x39bd2c&&_0x39bd2c[_0x500e43(_0x480cf5._0x4eb43c)+'e'])))return _0x500e43(_0x480cf5._0x477260);return _0x511070||WidgetMetadata[_0x500e43(0x180)+_0x500e43(_0x480cf5._0x5168ad)]||_0x4ba0bc&&_0x4ba0bc[_0x500e43(_0x480cf5._0x1edf76)+_0x500e43(_0x480cf5._0x5168ad)]||'';}function bridgeUsesSourceDetail(_0x15057b,_0x3933bb){var _0x3f9bac={_0x372763:0x15e,_0xdc6e63:0x182,_0x2f5d8b:0x180,_0xf65487:0x17b},_0x529bd9=_0x487b,_0x2aec0b=bridgeProfileType(_0x15057b,_0x3933bb);return _0x2aec0b===_0x529bd9(_0x3f9bac._0x372763)||_0x2aec0b===_0x529bd9(0x152)+'k'||_0x2aec0b===_0x529bd9(_0x3f9bac._0xdc6e63)+'ma'&&!WidgetMetadata[_0x529bd9(_0x3f9bac._0x2f5d8b)+_0x529bd9(_0x3f9bac._0xf65487)];}function _0x2210(){var _0x4702e5=['object','rams','siteId','test','audioboo','te3','mediaTyp','playlist','Title','name','videoUrl','86765OFzeqX','bridgeDi','type','operty','52XfJiNP','music','enumOpti','category','call','albumLis','album','isLive','19764fASExT','filter','333wqXHYE','song','childIte','rectory','globalPa','5440IaeJqU','indexOf','ons','tems','link','parse','tracks','map','find','prototyp','12369ZpZPUs','url','length','1359920NivRMO','7274292JXlYtu','ype','value','assign','isArray','searchSi','contentT','categori','shortDra','te2','60kvtDyo','params','episodeI','__search','20910IOsFYZ','hasOwnPr','52659CDMYlA','275GABvla','forEach','some','globals','defaultT'];_0x2210=function(){return _0x4702e5;};return _0x2210();}function bridgeProfileResult(_0xf9cac1,_0x11f93d,_0x2fe1e1){var _0x3ce34d={_0x36bd6c:0x173},_0x46f624=_0x487b;return Array[_0x46f624(0x17e)](_0xf9cac1)?_0xf9cac1[_0x46f624(_0x3ce34d._0x36bd6c)](function(_0x2139f4){return bridgeProfileItem(_0x2139f4,_0x2fe1e1,_0x11f93d);}):bridgeProfileItem(_0xf9cac1,_0x2fe1e1,_0x11f93d);}function bridgeProfileItem(_0x1102d3,_0x3019ac,_0x641e6e,_0x192500){var _0x1c2acc={_0x46795f:0x177,_0xc17e1c:0x164,_0x152c1b:0x15a,_0x44ca92:0x16a,_0x201565:0x15e,_0x4a905d:0x17e,_0x4275ed:0x17d,_0x485609:0x169,_0x4e54ef:0x173,_0x3ad37f:0x154,_0x456b2c:0x160,_0x277312:0x156,_0x2bad8f:0x163,_0x2d6d49:0x155,_0x5490cb:0x186,_0x1f765c:0x16f,_0x23a346:0x172,_0x496149:0x158,_0x5ca73d:0x151,_0x2914c9:0x151,_0x4a9085:0x172,_0x2f7ccb:0x166,_0x497698:0x178,_0x4279de:0x172,_0x1c3b91:0x17e,_0x152269:0x172,_0x48c653:0x166},_0x484edd=_0x487b;if(!_0x1102d3||_0x1102d3[_0x484edd(0x15b)]!==_0x484edd(_0x1c2acc._0x46795f)||_0x1102d3[_0x484edd(_0x1c2acc._0xc17e1c)]===!![]||_0x1102d3[_0x484edd(_0x1c2acc._0x152c1b)+_0x484edd(_0x1c2acc._0x44ca92)])return _0x1102d3;var _0x2cde9c=bridgeLinkContext(_0x1102d3[_0x484edd(0x170)])||_0x641e6e;if(bridgeProfileType(_0x2cde9c,_0x1102d3,_0x192500)!==_0x484edd(_0x1c2acc._0x201565))return _0x1102d3;if(Array[_0x484edd(_0x1c2acc._0x4a905d)](_0x1102d3[_0x484edd(0x169)+'ms']))return Object[_0x484edd(_0x1c2acc._0x4275ed)]({},_0x1102d3,{'mediaType':_0x484edd(0x162)+'t','childItems':_0x1102d3[_0x484edd(_0x1c2acc._0x485609)+'ms'][_0x484edd(_0x1c2acc._0x4e54ef)](function(_0x241398){var _0x2716c6=_0x484edd;return bridgeProfileItem(_0x241398,![],_0x2cde9c,_0x2716c6(0x15e));})});if(/^(?:song|albumList|radio|genre)$/[_0x484edd(0x151)](bridgeText(_0x1102d3[_0x484edd(_0x1c2acc._0x3ad37f)+'e'])))return _0x1102d3;var _0x1b938d=bridgeText(_0x2cde9c&&_0x2cde9c[_0x484edd(_0x1c2acc._0x456b2c)+_0x484edd(_0x1c2acc._0x277312)]),_0x14f4d0=_0x1102d3[_0x484edd(0x154)+'e'];if(_0x14f4d0!==_0x484edd(_0x1c2acc._0x2bad8f)&&_0x14f4d0!==_0x484edd(_0x1c2acc._0x2d6d49)){if(!Array[_0x484edd(_0x1c2acc._0x4a905d)](_0x1102d3[_0x484edd(_0x1c2acc._0x5490cb)+_0x484edd(_0x1c2acc._0x1f765c)])&&!Array[_0x484edd(_0x1c2acc._0x4a905d)](_0x1102d3[_0x484edd(_0x1c2acc._0x23a346)])&&(_0x1102d3[_0x484edd(_0x1c2acc._0x496149)]||/^(?:(?:推荐|推薦|热门|熱門|最新)?(?:歌曲|单曲|單曲)|songs?)$/i[_0x484edd(_0x1c2acc._0x5ca73d)](_0x1b938d)))return bridgeMusicTrack(_0x1102d3)||_0x1102d3;_0x14f4d0=/^(?:(?:音乐|音樂|推荐|推薦|热门|熱門|最新)?(?:专辑|專輯|唱片)|albums?)$/i[_0x484edd(_0x1c2acc._0x2914c9)](_0x1b938d)?_0x484edd(_0x1c2acc._0x2bad8f):_0x484edd(0x155);}var _0x1b6995=Object[_0x484edd(_0x1c2acc._0x4275ed)]({},_0x1102d3,{'mediaType':_0x14f4d0});if(_0x3019ac===!![]){var _0x443bde=Array[_0x484edd(_0x1c2acc._0x4a905d)](_0x1102d3[_0x484edd(_0x1c2acc._0x4a9085)])?_0x1102d3[_0x484edd(_0x1c2acc._0x23a346)][_0x484edd(_0x1c2acc._0x4e54ef)](bridgeMusicTrack)[_0x484edd(_0x1c2acc._0x2f7ccb)](Boolean):null;if(_0x443bde&&(_0x443bde[_0x484edd(_0x1c2acc._0x497698)]||!_0x1102d3[_0x484edd(_0x1c2acc._0x4279de)][_0x484edd(_0x1c2acc._0x497698)]))_0x1b6995[_0x484edd(0x172)]=_0x443bde;else{if(Array[_0x484edd(_0x1c2acc._0x1c3b91)](_0x1102d3[_0x484edd(0x186)+_0x484edd(0x16f)]))_0x1b6995[_0x484edd(_0x1c2acc._0x152269)]=_0x1102d3[_0x484edd(_0x1c2acc._0x5490cb)+_0x484edd(_0x1c2acc._0x1f765c)][_0x484edd(_0x1c2acc._0x4e54ef)](bridgeMusicTrack)[_0x484edd(_0x1c2acc._0x48c653)](Boolean);else{if(_0x1102d3[_0x484edd(0x158)])_0x1b6995[_0x484edd(0x172)]=[bridgeMusicTrack(_0x1102d3)][_0x484edd(_0x1c2acc._0x2f7ccb)](Boolean);}}}return _0x1b6995;}function bridgeReadSearchSite(_0x3f2442){var _0x11fe85={_0x42cd42:0x173,_0x1862a0:0x174,_0xb0a279:0x14e,_0x10e246:0x150,_0x2da023:0x171},_0xc14c52=_0x487b;if(Array[_0xc14c52(0x17e)](_0x3f2442))return _0x3f2442[_0xc14c52(_0x11fe85._0x42cd42)](bridgeReadSearchSite)[_0xc14c52(_0x11fe85._0x1862a0)](Boolean)||'';if(_0x3f2442&&typeof _0x3f2442===_0xc14c52(_0x11fe85._0xb0a279))return bridgeReadSearchSite(_0x3f2442[_0xc14c52(0x17c)]??_0x3f2442['id']??_0x3f2442[_0xc14c52(_0x11fe85._0x10e246)]);var _0x1a1fbc=bridgeText(_0x3f2442);if(/^[{\[]/[_0xc14c52(0x151)](_0x1a1fbc))try{return bridgeReadSearchSite(JSON[_0xc14c52(_0x11fe85._0x2da023)](_0x1a1fbc));}catch(_0x4829f3){return'';}return _0x1a1fbc;}function bridgeProfileSearchParams(_0x3ae38e){var _0x51e5={_0x1c81c1:0x16b,_0x481108:0x174,_0x276f50:0x16e,_0x2097f9:0x178,_0x58ac4a:0x15f,_0x3d0cbb:0x173,_0x2e817d:0x17f,_0x3ba07b:0x183,_0xd75a19:0x17f,_0x2f19e9:0x153,_0x14688d:0x14f,_0x43bd38:0x14c,_0x1404cf:0x173,_0x5da6d3:0x17c,_0x30fc5f:0x17d,_0x333b61:0x14c},_0x2c8606={_0x32474d:0x174},_0x49b538={_0x4a503a:0x17c},_0x6c802a={_0xb6224b:0x157},_0x160c05=_0x487b,_0xa585a9=(WidgetMetadata[_0x160c05(_0x51e5._0x1c81c1)+_0x160c05(0x14f)]||[])[_0x160c05(_0x51e5._0x481108)](function(_0x2eeb4f){var _0x15730f=_0x160c05;return _0x2eeb4f[_0x15730f(_0x6c802a._0xb6224b)]===_0x15730f(0x17f)+'te';});if(!_0xa585a9||!_0xa585a9[_0x160c05(0x15f)+_0x160c05(_0x51e5._0x276f50)][_0x160c05(_0x51e5._0x2097f9)])return null;var _0x42b1f1=_0xa585a9[_0x160c05(_0x51e5._0x58ac4a)+_0x160c05(_0x51e5._0x276f50)][_0x160c05(_0x51e5._0x3d0cbb)](function(_0x4fa953){var _0x531651=_0x160c05;return _0x4fa953[_0x531651(_0x49b538._0x4a503a)];}),_0x2d9ec2=[_0x160c05(_0x51e5._0x2e817d)+'te',_0x160c05(_0x51e5._0x2e817d)+_0x160c05(_0x51e5._0x3ba07b),_0x160c05(_0x51e5._0xd75a19)+_0x160c05(_0x51e5._0x2f19e9)];_0x3ae38e=_0x3ae38e||{};var _0x2b4275=_0x3ae38e[_0x160c05(0x16b)+_0x160c05(_0x51e5._0x14688d)]||_0x3ae38e[_0x160c05(_0x51e5._0x43bd38)]||{},_0x3d216d=_0x2d9ec2[_0x160c05(_0x51e5._0x1404cf)](function(_0x2bf85e){var _0x2b4a5c={_0x155a85:0x157},_0x55bacc=_0x160c05,_0x113156=Array[_0x55bacc(0x17e)](_0x2b4275)?_0x2b4275[_0x55bacc(_0x2c8606._0x32474d)](function(_0x10df5a){var _0x1a1d6e=_0x55bacc;return _0x10df5a&&_0x10df5a[_0x1a1d6e(_0x2b4a5c._0x155a85)]===_0x2bf85e;}):null;return bridgeReadSearchSite(_0x3ae38e[_0x2bf85e])||bridgeReadSearchSite(_0x113156?_0x113156[_0x55bacc(0x17c)]:_0x2b4275[_0x2bf85e]);})[_0x160c05(0x166)](function(_0x59a7ac){var _0x42dd34=_0x160c05;return _0x42b1f1[_0x42dd34(0x16d)](_0x59a7ac)>=0x665*-0x5+-0x2e*-0x3d+0x701*0x3;});if(!_0x3d216d[_0x160c05(_0x51e5._0x2097f9)])_0x3d216d=[_0xa585a9[_0x160c05(_0x51e5._0x5da6d3)]||_0x42b1f1[0x670+-0x20e7*-0x1+-0x2757]];var _0x9226a4=Object[_0x160c05(_0x51e5._0x30fc5f)]({},_0x3ae38e||{});return delete _0x9226a4[_0x160c05(_0x51e5._0x333b61)],delete _0x9226a4[_0x160c05(_0x51e5._0x1c81c1)+_0x160c05(_0x51e5._0x14688d)],_0x2d9ec2[_0x160c05(0x14a)](function(_0x5b7cc8,_0x286d2f){_0x9226a4[_0x5b7cc8]=_0x3d216d[_0x286d2f]||'';}),_0x9226a4;}

return { acceptsLink: bridgeProfileAcceptsLink, type: bridgeProfileType, project: bridgeProfileResult,
  sourceDetail: bridgeUsesSourceDetail, searchParams: bridgeProfileSearchParams };
}());
// ===== MorePlay 聚合增强 v2：10站聚合 + Cookie入口 + 速度优化 =====
// 服务端 /bridge/fw/resource 支持 searchSite..searchSite5 共5槽；两组并行合并。
// 优化：同片结果缓存5分钟、单组超时兜底、按画质/线路排序。
var __aggOrigLoadResource = loadResource;
var __aggCache = {};
var __aggDrives = [['quark','夸克'],['baidu','百度'],['pan115','115'],['uc','UC'],['mobile','移动'],['pan123','123'],['guangya','光鸭'],['thunder','迅雷']];
var __aggCfgUrl = 'https://catpawopen-fw-production.up.railway.app/bridge/cat-source-settings/primary/website';
function __aggCookieParams(params) {
  var out = {}, cookies = {};
  __aggDrives.forEach(function (d) {
    var v = params[d[0] + 'Cookie'];
    if (params[d[0] + 'Enable'] !== 'off' && v) { out[d[0] + 'Cookie'] = v; cookies[d[0]] = v; }
  });
  if (Object.keys(cookies).length) out.cookies = cookies;
  if (params.quarkQuality) out.quarkQuality = params.quarkQuality;
  return out;
}
function __aggScore(item) {
  var t = String(item.name || '') + ' ' + String(item.description || '');
  var s = 0;
  if (/夸克原画/.test(t)) s += 100;
  if (/秒播/.test(t)) s += 80;
  if (/4K|2160/i.test(t)) s += 50;
  if (/HDR|杜比|Dolby/i.test(t)) s += 10;
  if (/1080/.test(t)) s += 20;
  if (/360|480|720/.test(t)) s -= 20;
  return s;
}
function __aggTimeout(p, ms) {
  return Promise.race([p, new Promise(function (_, rej) {
    setTimeout(function () { rej(new Error('agg timeout')); }, ms);
  })]);
}
loadResource = async function (params) {
  params = params || {};
  var hasLink = !!(params.link || params.url || (typeof params.id === 'string' && params.id.indexOf('bridge:') === 0));
  var isTmdbAgg = !hasLink && !!(params.tmdbId || params.title || params.name);
  if (!isTmdbAgg) return __aggOrigLoadResource(Object.assign({}, params, __aggCookieParams(params)));
  var cacheKey = String(params.tmdbId || params.title || params.name) + '|' + String(params.season || '') + '|' + String(params.episode || '');
  var hit = __aggCache[cacheKey];
  if (hit && Date.now() - hit.t < 300000) return hit.r;
  var base = Object.assign({}, params, __aggCookieParams(params));
  var __want = [params.searchSite || 'nodejs_wogg', params.searchSite2 || 'nodejs_duoduo',
    params.searchSite3 || 'nodejs_huajuan', params.searchSite4 || 'nodejs_guanying',
    params.searchSite5 || 'nodejs_libvio'];
  var __defaults = ['nodejs_wogg','nodejs_duoduo','nodejs_huajuan','nodejs_guanying','nodejs_libvio'];
  var __picked = [];
  __want.concat(__defaults).forEach(function (x) { if (x && __picked.indexOf(x) < 0 && __picked.length < 5) __picked.push(x); });
  if (__picked.indexOf('nodejs_duoduo') < 0) __picked[4] = 'nodejs_duoduo';
  var group1 = Object.assign({}, base, {
    searchSite: __picked[0], searchSite2: __picked[1], searchSite3: __picked[2],
    searchSite4: __picked[3], searchSite5: __picked[4]
  });
  var extra = ['nodejs_pianku','nodejs_guazi','nodejs_juzhi','nodejs_wexDuBoKu','nodejs_wexYueYue'];
  var __extraSites = String(params.extraSites || params.hubanSite || '').split(/[,，\s]+/).filter(Boolean);
  if (__extraSites.length) extra = __extraSites.concat(extra).slice(0,5);
  var used = [group1.searchSite,group1.searchSite2,group1.searchSite3,group1.searchSite4,group1.searchSite5];
  extra = extra.filter(function (x) { return used.indexOf(x) < 0; });
  var group2 = Object.assign({}, base, {
    searchSite: extra[0] || '', searchSite2: extra[1] || '', searchSite3: extra[2] || '',
    searchSite4: extra[3] || '', searchSite5: extra[4] || ''
  });
  var timeoutMs = Math.max(5, Math.min(60, parseInt(params.indexTimeoutSeconds || '15', 10) || 15)) * 1000;
  var settled = await Promise.all([group1, group2].map(function (g) {
    return __aggTimeout(__aggOrigLoadResource(g), timeoutMs)
      .then(function (r) { return { ok: true, r: r }; }, function (e) { return { ok: false, e: e }; });
  }));
  var out = [], seen = {};
  settled.forEach(function (st) {
    if (!st.ok || !Array.isArray(st.r)) return;
    st.r.forEach(function (item) {
      var key = String(item.url || item.link || '') + '|' + String(item.name || '');
      if (seen[key]) return; seen[key] = 1; out.push(item);
    });
  });
  out.sort(function (a, b) { return __aggScore(b) - __aggScore(a); });
  if (!out.length) {
    var bad = settled.filter(function (x) { return !x.ok; })[0];
    if (bad) throw bad.e;
  } else {
    __aggCache[cacheKey] = { t: Date.now(), r: out };
  }
  return out;
};
function __aggItem(id, title, desc) {
  return { id: 'cookie-' + id, type: 'url', mediaType: 'movie', title: title, description: desc,
    posterPath: 'https://catpawopen-fw-production.up.railway.app/bridge/assets/logo-rex-main.png', link: '' };
}
async function loadCookieStatus(params) {
  params = params || {};
  var server = String(params.server || params.externalServer || 'https://catpawopen-fw-production.up.railway.app').replace(/\/$/, '');
  var alive = '未知';
  try {
    var r = await Widget.http.get(server + '/health');
    alive = (r && r.data && (r.data.ok || String(r.data).indexOf('ok') >= 0)) ? '✅ 服务器连通' : '⚠️ 服务器有响应';
  } catch (e) { alive = '❌ 服务器连不上'; }
  var items = [__aggItem('server', alive, server)];
  __aggDrives.forEach(function (d) {
    var en = params[d[0] + 'Enable'] !== 'off';
    var v = params[d[0] + 'Cookie'] || '';
    var st = !en ? '⛔ 已禁用（占位）' : (v ? '✅ 本地已填 Cookie（' + v.length + '字符）' : '⚪ 本地未填（用配置中心已保存的）');
    items.push(__aggItem(d[0], d[1] + '网盘：' + st, '服务端登录状态到配置中心查看：' + __aggCfgUrl));
  });
  return items;
}
async function loadCookieTest(params) {
  var t0 = Date.now();
  var r = await loadResource(Object.assign({}, params || {}, { title: '沙丘2' }));
  var counts = {};
  (r || []).forEach(function (i) { var k = i.sourceTitle || String(i.name || '').split('·')[0].trim() || '未知'; counts[k] = (counts[k] || 0) + 1; });
  var items = [__aggItem('test-total', '✅ 测试完成：共 ' + (r || []).length + ' 条资源', '耗时 ' + ((Date.now() - t0) / 1000).toFixed(1) + ' 秒（《沙丘2》10站聚合）')];
  Object.keys(counts).forEach(function (k) { items.push(__aggItem('test-' + k, k + '：' + counts[k] + ' 条', '')); });
  return items;
}
async function loadCookieGuide(params) {
  return [
    __aggItem('guide-1', '🍪 保存/更新共享配置', '复制网址到浏览器打开：' + __aggCfgUrl),
    __aggItem('guide-2', '第1步：打开配置中心并登录', '网址在模块设置「Cookie配置中心」里，长按复制到浏览器'),
    __aggItem('guide-3', '第2步：网盘登录', '点夸克/百度/UC卡片，粘贴Cookie后点保存（或扫码登录）'),
    __aggItem('guide-4', '第3步：回Rex刷新', '保存后不用重配，聚合版自动用服务端已保存的Cookie'),
    __aggItem('guide-5', '也可以在模块设置里填', '设置里每家网盘有启用开关+Cookie输入框，留空则用配置中心保存的'),
    __aggItem('guide-6', '⚠️ Cookie不要外发', 'Cookie等于网盘登录，别发聊天、别截图外传')
  ];
}

// ===== 牛源订阅模板 v3（干净重做）：配置中心 + 站点监控 =====
async function loadConfigCenter(params) {
  params = params || {};
  var items = [
    __aggItem('cfg-home', '⚙️ 配置中心（复制网址到浏览器打开）', __aggCfgUrl),
    __aggItem('cfg-tabs', '网盘登录 ｜ 站源设置 ｜ 综合设置 ｜ 备份数据', '四项都在配置中心里；下面是各网盘登录状态卡片，实时状态以配置中心显示为准。'),
    __aggItem('cfg-pan-title', '【网盘登录】Cookie / TV Token / 短信登录状态', '点卡片进配置中心粘贴Cookie保存或扫码；Cookie只自己填，不要发聊天、不要截图外传。'),
    __aggItem('cfg-quark', '夸克网盘：已登录 SUPER_VIP', '夸克 Cookie 已在配置中心保存；失效时到配置中心重新粘贴/扫码。'),
    __aggItem('cfg-baidu', '百度网盘：已登录', '百度 Cookie 已在配置中心保存；失效时到配置中心重新粘贴。'),
    __aggItem('cfg-uc', 'UC网盘：Cookie NORMAL / TV Token 待刷新', 'UC Cookie 已保存；TV Token 待刷新时到配置中心扫码刷新。'),
    __aggItem('cfg-thunder', '迅雷网盘：已失效', '手机号验证码登录；需要时到配置中心重新登录，模板里迅雷开关默认禁用占位。'),
    __aggItem('cfg-115', '115网盘：占位禁用', '需要时在模块设置打开115开关并填Cookie，或到配置中心保存。'),
    __aggItem('cfg-sites', '【站源设置】牛源 78站已全开', '牛源接口 https://9280.kstore.vip/cat/index.js.md5 已在服务器加载；玩偶/多多/花卷固定参与聚合；木偶/虎斑服务器候选探活未就绪暂未启用、小斑服务器候选暂无，探活通过/刷出后填全局参数「扩展匹配位」。'),
    __aggItem('cfg-general', '【综合设置】', '配置中心里改服务端设置；Rex模块设置里改资源匹配站点、索引时间、各网盘开关、夸克画质。'),
    __aggItem('cfg-backup', '【备份数据】', '在配置中心备份/恢复；备份文件含Cookie，不要外发。'),
    __aggItem('cfg-local', '关于 127.0.0.1:9988', '那是本机配置中心地址，手机Rex里打不开服务器；用上面配置中心网址。')
  ];
  return items;
}
async function loadSiteMonitor(params) {
  params = params || {};
  var base = String(params.monitorUrl || 'https://pan-site-monitor.douer.me').replace(/\/$/, '');
  var order = ['玩偶','木偶','多多','花卷','虎斑','小斑','欧哥','蜡笔','闪电'];
  var inServer = { '玩偶':'✅ 服务器已有 nodejs_wogg，固定聚合', '多多':'✅ 服务器已有 nodejs_duoduo，固定聚合', '花卷':'✅ 服务器已有 nodejs_huajuan，固定聚合',
    '木偶':'⏳ 监控在线，服务器候选探活未就绪、暂未启用，探活通过后填扩展匹配位', '虎斑':'⏳ 监控在线，服务器候选探活未就绪、暂未启用，探活通过后填扩展匹配位', '小斑':'⏳ 监控在线（快映），服务器候选探活未就绪、暂未启用，探活通过后填扩展匹配位',
    '欧哥':'监控站点，服务器暂无此名', '蜡笔':'监控站点，服务器暂无此名', '闪电':'监控站点，服务器暂无此名' };
  try {
    var r = await Widget.http.get(base + '/api/data');
    var d = (r && r.data) ? (typeof r.data === 'string' ? JSON.parse(r.data) : r.data) : null;
    if (!d || !d.sites) throw new Error('no data');
    var items = [__aggItem('mon-home', '📡 站点监控（复制到浏览器打开）', base + ' ｜ 数据时间 ' + (d.timestamp || '') + ' ｜ ' + ((d.summary||{}).success_sites||'?') + '/' + ((d.summary||{}).total_sites||'?') + ' 站在线')];
    order.forEach(function (name) {
      var st = d.sites[name]; if (!st) return;
      var best = (st.urls || []).filter(function (u) { return u.is_best; })[0] || {};
      var icon = st.status === 'success' ? '🟢' : '🔴';
      items.push(__aggItem('mon-' + name, icon + ' ' + name + '：' + (st.status === 'success' ? '在线' : '离线') + (best.latency != null ? '（' + best.latency + 's）' : ''),
        (inServer[name] || '') + (st.best_url ? ' ｜ 最佳 ' + st.best_url : '')));
    });
    items.push(__aggItem('mon-src', '🐂 牛源接口', 'https://9280.kstore.vip/cat/index.js.md5（.md5是校验值，源由MorePlay服务器加载，Rex不能直接导入这个接口）'));
    return items;
  } catch (e) {
    return [
      __aggItem('mon-fallback', '📡 站点监控（复制到浏览器打开）', base + ' ｜ 实时读取失败，下面是 2026-12-19 18:01 快照'),
      __aggItem('mon-wogg', '🟢 玩偶：在线（1.08s）', '✅ 服务器已有 nodejs_wogg，固定聚合'),
      __aggItem('mon-muou', '🟢 木偶：在线（0.33s）', '⏳ 服务器候选探活未就绪、暂未启用，探活通过后填扩展匹配位'),
      __aggItem('mon-duoduo', '🟢 多多：在线（0.93s）', '✅ 服务器已有 nodejs_duoduo，固定聚合'),
      __aggItem('mon-huajuan', '🟢 花卷：在线（0.58s）', '✅ 服务器已有 nodejs_huajuan，固定聚合'),
      __aggItem('mon-huban', '🟢 虎斑：在线（0.03s）', '⏳ 服务器候选探活未就绪、暂未启用，探活通过后填扩展匹配位'),
      __aggItem('mon-xiaoban', '🟢 小斑：在线（0.03s）', '⏳ 服务器候选探活未就绪、暂未启用，探活通过后填扩展匹配位'),
      __aggItem('mon-others', '🟢 欧哥在线 ｜ 🔴 蜡笔离线 ｜ 🔴 闪电离线', '监控共9站，7在线2离线')
    ];
  }
}
