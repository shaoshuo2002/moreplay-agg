# -*- coding: utf-8 -*-
# tv165s4(基于165s3):找2站替换没攻破的PornDoe/Rule34,原位置填入不排最后。真人7MMTV(日本JAV粉嫩/18+声明/真1080三档/VH服)填PornDoe位;动漫HentaiMama(18+声明/真1080三档/预测直链零抽链起播约1.1秒)填Rule34位。其他站速度播放起播滑动不能变。
# tv165s3(基于165s2):官网分类全补+修bug假画质。硬验收:丝滑/滑动不卡/打开快不能掉,逐站对比165s2。
# tv165s2攻Rule34/PornDig/Nikia(基于165s1):Rule34本地DDoS-Guard wrongip全503,主站抓空才走姐妹镜像hentai4k同类兜底(tags分类20条/页,720登录墙只给480免费档如实标,主站通时不用镜像);PornDig预置16候选+首屏不足8上游补满(旧预置8条含3条8:00封顶剔后剩5);Nikia池等满慢站+扩高产页(旧3秒早出只20条/3页)。
# tv165s1加Best18Porn+全站滑动/海报/打开/播放深修(基于164s9):Best18官网实测分类80条/页(亚洲79条>120秒,日本10/韩国搜索9/泰国搜索24量薄如实),海报640x360约9.5KB(preview大图107KB不用),详情get_file绑kt_acctoken同session跟302到stor终址裸拉206/seek206,tkhd实测单文件720/1080都有高清单档不虚标可选,28分类排最后952->980分类37->38分组懒加载。
# 全站慢因:壳子串行请求单张海报时_pic_enqueue把同页其余排队海报全踢掉=逐张黑框蹦;海报等齐预算5-6秒差1张等满=滑动转圈;后台备页持分类锁等海报1.2秒前景翻页排队;预解析8条3路+详情全线预解析抢滑动/起播带宽;123AV海报s540 64-85KB且icdn单张延迟2.4秒等齐2.8秒必黑;打开等gh-proxy拉344KB py+预置过期/首页等海报4.5秒。
# 修:单张海报请求不踢队列(整页新页才踢旧站)、当前页海报12路、等齐差1张1.6秒/够3/4张2.8秒早出整页、等齐预算封顶3-3.5秒、后台备页不等海报不堵锁、下页海报预取减到2页、预解析2路延后滑动页、详情非默认线延后2秒、点播等预解析1.5秒封顶、123AV海报s420候选12张选8齐、海报超时放宽不重复整拉、预置首屏全分组新鲜重抓、py瘦身、内部api换gcore钉版(166真机秒打开同线,直连仍gh-proxy)。资源/排序/画质真档不动,164s9保留回退。
import base64
import hashlib
import html as html_lib
import json
import random
import re
import string
import sys
import time
import zlib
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

_OFFICIAL_B64 = "c-oA;+mkI<edqbFWcZ=S4)+d_1VZXJovKq+N2)rfT)WOGpkso_y>r#xsmh(1<fZo66+Cb;O^<EOrF$@AH-QZyK&FihLLgxbL|C3zEIk3;FGYC9Ju#mCA7-tU>+-v07U4!Mee?6pot4*h`K{mY-~QX*>69v;?mn~ZJ2hM7P0{|&zfOMV{QmuiAOFPPzq6;+-}xW^brP_3nm4;y-M4M75P4)aB&T}A4jIa{>zlOb@($q-2RS)6I^^5sx~d9uAP}EN6~UdV+Z^q9K1iKv5c$jtvu9qM?Nr(z+RDi%tPJsGziHQ1N6v-S5SJ-cck8A~J4o(F6~dS4GEedOJ+Km?uGH)@-Q>j%lU9M`sz}=wUxh;_p-Wb6)F#c;tgf08T{5=;(VJXf+Nw+&^y?>4g>apg9k~xqorEyeT&iU^)5nI;K~7$3WqeU(bmz`-ugdU&G<lYnD~O&A3c6d=)2`Z~9iE&2w#?J(&n!RmQk$pcr!J~ZTF#z()_@;>l4q)F|Nb4j383?;s6LgJ*{4p@R^Q5twA1Hj_S|#GWFX)<R_#LXW%lgzh;lOA`KSB5>Gbi>K8n$>0m5CiywXxTd-eqk`wj3fd@y_Vxfk(Y_5g0*q@C)U+4CR8%pgOsOpDnw<Q$d$ULKJ7$=U4LXUVT=5uNdN_RL4fnT7|vSZrq>eFg#d?p*-jUjC`MdfMxwc^)6ly&O@iPnq9(_9KK@CHVIYxTnwC>^V*vouKCZrOzls<9lsDi*$MAZ>$ev+H68-RqBWJSxOldW7}7&#q61nQqIT_Z2D4l`sMyCA)OA;y>#=bQ~i>deH7nFT2G7)(MF}4I#;ug;N$c<MEm7cRb=`seGH?6{-L9)+vb<pVc)c~XUJi|7qA5n)F!Jode8Vz8)V4o4}y7`o*}oj(;=x3N@bsVTz_hK;m%&b_ujBQd0Z#(g>0>dX}MbH|IMDqcf8jTS}T3uKmRcT)(YM<56aBEEndL88&rhpk6mLwB(rBfM%b_k7*5Q$SIwToXLnE`mKT@$>xdz(0pw9$D1Bk^b7w^WovCcC(roq|K9f!c;JJQH&z`~0lF<gFUVmnpcK_z1FWO%-x8u5Bm`hl$R1+?uqdxWmg7iDOO;-vb&kV;C7~6D7j&u9UMC3=vPnx%SqVKV^z<ZRi6ABGCM}+JP9TCH05{TzNd~iC)z()}f-@5)d@E`wDlP>TnM4RuWi(Q-R7eSN!?lUj^{_o+V#i)Pr`cwE3d<yTWbzWx4`C29Or7Hc+>`x<R;hWcAHAd{`{@v)17Z?)Xw0<w-p!3##9{8oeR|39a!!1II_-^&chcTk}!EUq<<NM-XliuV-c!vGKkfUz$E^pU(N91gy7kIcNnCY*sbbAt?Li|g6Y135|IhYR<1iU8w58*#*PZesRk9mhL#dCxzs#d=}_tM(5mdItpmt(KepOM10s_^gPyBB|N9P{i)$j=U68oVEJ7T~ufTsU$XZq#y3-y!&#>{tDwP|2yj`MX9qczlQ7UsNSNVIReR-Tl6)@U_Et<o&11qHptSau1MmBvUWqT^%Te|N4)T+je;2C6Ag_+HUagy+A;I=e|hZ+5CQb5#P86jVj5>Cil`oUy_se!VCCf9O^GL`IQ$wObGaC_D6!x-l1wX<XL?d@8w8$1L%9<*=GpSWXq}{w<-Q1_OTAP;S0YN_aeTz9&{;t$vjIxi}921uR3|IPx^M*7ip86kniv_<S*1<z9hE=CLZaw-Y2TQTnXP9{G<9F+mRDazSU_HdVv1GpQ8kM7d=ZJ)l<`@rMJh6gsHNne)o}g8b%&HA@3g2s#p}{yu3)x+?moBiX1F?f$6qVauga%{$R;&D)ZtgQgT|JC3`Ymkd7SD^B*Hjzgj1{Q$?OG+;FiYGQy?&C~4s6w?@G~($A8UFoL~EsfxGGK7!A<8359a^Ri1@aw^D4o$EJrojk&~^>fcrCa*h{w&W>!9`EWr?esTPUnJebBhSh6_#r=EH%hgd!e;~jY8;jDf8z`I_nzn$?`3Yjq*Y%Rq@DH5b1%y9NtLOB>=^&>lU$!R)_lR|_d+d}srvxz^v`SEaB5XGyANH4*0{FlhuyeX8=bj|VY@=6V=u~{jcd|F3u@*whZ(fo%?j7Rhd!a{&)luKL1%s#Gg#?;%YC{RF!RHi(PsJvaX3?S+5QDH#a1jgg~1`@!b3*PWd_Ia-}KB2W~@M_Q`6aiaO{0>)^t1&8+sy)T`aZ;4P6aR<|{Xj7-86#kPMmWMo>rWTSyjmrEy<FungS{;&I}LXXtVu2k3=JyzPJxL+q4rhwG0Z2kfJ8N9dg(5AL%FF4q^qCfGsY9(sb$=VPSn#UL8?Y?x!|IyKONIy!=*WseT(_i#t(@*ofH2ys_c6pCDty+MN?Q^6PeL)c6DN!;nXNXUlzP2A&pOvnOzQG#RWKw$^yR53?p`${$FDnaj9Pm1kE={{1e$o+cXizA<@I1>{;QcfFjnC=n6Lw`wN&8xc_I!f5Xx=@1I_MWgUcBq6eF28S4|B5??t`#zX-WKO=M+@Px>&57m?@~bn?q_k&(8WRy(CgxSqZN!>MW)xTdj@&bWfL5(w}vgS3&%b9VL93#<CJb<<(M5Lna@FQ51LpnP-r39-W_fr#SS0mbyttHI8Fvh<}1@ngLLe+@wV5{VMC2B(1(-wj^U&4)Y^6B5D&X|+)>r0S3BG0-FmjQjdo-nHYXQ)Gi=if`?<zO-y0NKpSB~2o1L+5$oR(f3ZVh@6a~jHppG42kexexXAoIX4^i;w&LJ@vWu!@}J7brwFNPYWtdk~KL)QyCagU6*XKh~$zuV89HsT0<GUUNMHSTg#$<YvcZH&EkU9fbRM#a9+KYPh<9odQNoFOmlunCT))2&bGR(djQN~UkAof)ptuS(h!0K+(m-kd!0&4O;-Zx*_xSfnF;!t(&IZlUCb{UB&1T_MRD`Zdr8x;B!>_imsic5ozz>$gBd=(>n}?2I4}>W_>VLktZuf*2af2pjasire&}H#WSH6Slo2A8HyyCutpv-q=7!PTocq-Lc_{+_3E`-lVR5hwjhN#FHJkm4}_Ip(j5Xq3wpB3($NMeW3-1Y@iV*x_mnhnPO8;@_@DzbfM;x?29cZY=n&{$r)QM&<7hXlFPS6peHs*Bu8wKKo4w`jJP_<G<8GEZ4I=8k>-Z9H}EotyFl-8@lA@q#OP(pKF0D6;P)8&@h4e)8~ea3;ENwj-E`^th5C&9|M4e7w_(n;$i5fU1V<5r2ah6B3m8NU4m5~J4QvcC*n}}eYQ{r|!AXY@nGJjcqX~ZinFkI9MiU+iq$dCM3w-?aG1Lw1MKlcUQPh1Q19?yXw+x1Xy~x6WJ%RV1Qe=qVQNh8^KK_6*M;vjB4mje*3~|6M8sLB%Gr-StwBT<uH^t#L;DN(!%o0E4(E-2X)BuLif&mSoaYM`QI5dLB46v0DEx3umOtE<oExc{OZD{xmSjq4iGlJ2x=t84s%o5um(E%GE+z`gjfB}r1QG+;i7OZ1KXLK)c<Sdx+$QgSv$APo>T80B>%;4Hpkq(V2j^YLtu&~w?_xe#Y;EJPW{QJUhRn+QYhS1`QJZNq)+&8r%9otzHh9hQy$0KIU5(dno0SuTi+>e(<I*yl77&Q3;j@o<N5Zijd0ULVEf*+2fk>?_gl|>Ycl~J4wl?4wQD&x%n-{u6ZfY{)qxNmF*IJPuddm*$kV?zNnF$KJ1^w^sajCw^Jj(RbJ*bt50kya?*%{B2|k2RM3kQZnr#UU?>gO+XJQL~mC!hjbrfB`RN0OMWJfyTSI#SM1>J`8uURu^t#$95NMU~?yITmvI+SyNjW;|Pv(tH>}M=86V9%*9Nu-5&YTM!Ph~6>KAeTx=h4j4N8<7#BCtAuiw(hPbGojBo|>_z0KY{DSG%kZ~;|^C7JOgPw*%Q9mPstcT%np??ugxM$%Uv|j;mII8AgGN2Y&*pu)u?ngv8j=2pW9BvCx7-Sn5FuoQM*S+va=v+j^54;UT9CM36=uUVBb|w%PM&u$02IC+}PB9sMi)8FJcoKFR02sRq9)z6*0HRSmhmrw20LSh@U}5I~pkRd0k!Wx)fS^0zK-3w4U`uWn)Cm9}8YFZm86S)=7!`D=FdztU)Z7mi(%1(E(9HKVYUBeH3^6(qjV=N(H0uKhmk<U}Y|cB&SYtlARa3cdnzP&=1p2!2Bb@F{6$du~LWVRw%11MS$G5x#9oyaTWl8S}JjxltIJW6HIIJ15Fqr8mFpe1@*s^vUZdU^|w5UA@+S35@Eoo21c65Z`py`0&@lpVSQBqH$0n&)V`^`@-gUz9(>=DpTju>enJC?PN;b$w1#`>=o7>Es67=9ffF!CC|YjM2QebC@gE5tfN@s|N;`FaetdjTj9y*kg>s4K8vL*CEr!jH9Y;fAktY~Mx<j@b?z9<BvoXwe1`v}Xb6o24F$jZ*OGCPTjN<IP8VfkU@95o`Wig5p3hAmJErY!kp{r=v-u6Tp6$*m0q;84;<O>F|+8Ch*4QrMJMwB?M`+GVns9GWtk!(wRmZlgdoDs>a6I!r|-tgHDI9Ar2apfp$$wuvU{e!a`+giyN4&)aMcZ%tNEJoUHYmzr*P1ATbm-SOZR*tjIE~ltVaJJcrPj0|4Pc9yvq98#M5KVKhSALTJPd+SpEAb2s8z7-QQF+4cP7Y=m_U;DG8T@EDm5pYw?B&rinKeC3zvM|@~FPdI!78d*#edcwmlzHdyAdSZYr@W23DgvTa$q+uf*!Lb=0Vb~ByFlb#z8nv$x9$VOvhHY#JgT`}!QS%wWxRDzTw3&-cprIQbP8>P)pv4<4gEs02O<&*ujb8|7)v~MbeZN0Q0%}^rGtyKBHo373cX65G!#YTXLyE21$boh(LUVq}P}>&4Rn^hE@?g+L&g5m)#Fh*2G_c764bOl0vc?ZqSU(K0Rk}maVY(YRf>lv9yLDCITjnsR++Z5TGyPy<gHg?@qLH5gt>)lC?Pd(emNTFSaqI`O*)t!0;lnld>{~h+wn!fOcW6gg8iml%1dphd#tz44UqKEhj(R#(5Q9-9(B@PiXw0*K;l5Sd{93hy4>GrWI%JcH{2z=Qb*|e(rE2pO;Sanz>Oy@L;0yX_L&tYoKoiGEW4uXffanLu2P15Cd6_Tqz8?(|M~iIc`jn9^G6mLBBHZ<%BCCb5qv*S=BCpIxPUFq8bc^3kr!QR`3Yh-awoCC&PrWGM*ZdaHU8IpCjy<IagT4|(K_@7%t{XJ6^R`e5Kh|@rhz-L{wPCG7t&Qy(b#{OWcXzO*&-8;&TDD%~_|~@Z2|kFN4kN4qH6#8b2amd5(cslFm+ON?L+FJ;>?2qF`adr8XE*V~6Oisp7YdZ$D12!jqb<w`x@^JXI&CAzf8Fo{djeb0M%1q!HzMNRLZx5i_^4Fi<s?{iA0^!}$4O9`L4O0bsotAHhV!5@!*#B@GTl(elPELGB3%rx??B(P3I|o%cll*sU^uAEurxUvhC#1@?>UXbeTR=ZCXj;|nmP$AP2~a%Za%~&p4%aln-NLsn0XExW3L)`V6Pfq+dLzeHP0jrcclSNyVB6+a^Z!pPq6W9c*y2^;E}fq17im~kgx-eP<A3u<rCPh(`$v#$$XGFsxL%|cRC*=j-vj5#OW$<Xfe6e5FC=LAq>t}MHbIkK|^2Wx{bX-_+zIrI5Z#w3L1_O{MfUEvjW4?%hj5^NM0Hwjuwlwq;H*<yeQ!27H7B<Ilj>wmK66Q$K9YtL}L;ngykDWxO^krj()-~axrNU!dChtnwMmsK^--)69II=wAm4Qvy-sSbn})3bt1=Ge6PpkM;L;0zYr#=sfekoW*glqTr<~sm7LfO+}5oN#g5;L9PhK7z3*P~qJWzep#-*)gz9EP!LCu1Ws7JK@kPjSML&^V7A(uFrm8l?;6wp0SB37lwd<TXqAr-|@rVaPuIjy1x|#+Pj@OA2-s<K@O7TJD_yXT1_ZCYD+F~fA3xkjwjEq#)Zp3EFa!s2kOX=@c8UM4LCcq{^*{oZuSvw>s!!|j68QMXyqPN{Wr*Sx6%@$R)Ait8Yl6zJa4a*|$7{6yk5%(jn2nSiy5UyVz<nA0K0d2Z<mhK4bL;;UOvjB%fvlzcgn?@0O&^T<<V<I#r%*0@|^^?7Tb)ty7;U+}KL{1QP34S9Pa{FQ|+b#Os^zjKDb-`5R*X*A1qJW2?YCyxRa|o_T3+tX$1hA!CD`H(&(BHO_fc9lZNTUcKxy>r+4r|Dps!2s?NgwG!lF%4V18J0*4;k`|{NYxSKtFU0QIHZ1!Eq`9&?v7T#yk3y4H8G=tV3i`GC%|utCW3C?*&ybkkj0^BGm0D)=3w)?>axe3|J@fK4!WxnW4$i?gdpcsG_SB<p)v3_2;7$ej(_BsZ51qa-xLOCf?p431~yOMudEH76d_JM+En)bw^k$adbhrg#^Jsu85M1kkD{h;t%$o5jeJ1DeKAYc~QbuQ>c`_efNManDRo=%jPrz?iUO4R}K<Kb$4Wg-&uQuBn+_V20Uqo?>S9|S%YUUsDeSI*Ytz2=S69>N4JhLI@)730qz%s?1ir<h~0~%(<HdsEZCD2RKc*xmo1^KB%yG^6!Ik3C^D59J>7#Opk$b=l7`5trd8yr8YBU2yL86;<$Fd?&g8E7vg%38dCw{mxT5ctL6XqApcl|e0=o6t&H%fOxy}&W(8k?fBR1|dc(bG6jr81s>21KGB(Vt3H#r^4*z=-*>vkWzH@zs~ZJRZ!ZRslsZV+rc_SPFDVZ3!gkH#tj7^d(63e)0ZxZf=3F?&(K$>Y&)L}-?m!XSmFlLzJ4AO#2{fDVwW7s1Unxl63VL7T}Jfgrap0J9XIvi&rZpmM1QRxXtY(x&15APK1XAd^e5??sNIIwa9R3Xvd-?vLOB)qSf7U_(Cb`*|aM)-5>G&Cx4PC+9}ymJs?8aS-}}(ba0F+mGZuv>#=`QWOL(3JEihJNqi^M_IP8_ws&F1p^sk-WSK0U3?20UUh*j@+hku6hpl{CpFxKc^6@qRXEsp<jL8$3Io-$PxT*7UzYcy%q^>3&EBr}y~y!RZvGrhJ57Kq0t$D!Vr{nja+6J!tAaks_npS!5T74e5TTFIw&VSd`(EUDx6Z4Y@j>MVu;MrJXvHtWL*j76lXT+9!2i^zBY*1Cx~TGwG&S!BRWNjo+R#H8G(N#-y8U^_dJhLcmrOZ%?qGc;j9w`|eRZJKq!VYaVnHWB#{wc44I$frh53vT+!0WC)%&F%ky1*;{Gu=bf+`mnrHx`(bOobqJOpKkhv+5Q<)yU0oOWIha<T7vnZHUOje|jw=A+q{`M_xc+_as(_~c$ZFmiG(PH$c69hLMNI8B22eTy>YLs<9x$Z=am0M*lcK`*ZtIbK!x$viNEgmrWj)x|SPaI;i&uU3*!{Vt@aYNgXv^^K2l0k9J}-l*kOL52wryeQ!%`QV|_1PIL)8S*?BB#!ocitnHwnclnXi$b@XuSuuoK+C$-d@Xfr!s;kMi}UcSbhV-fa_BSxCTICDmCi6+bp=pVX#wFi-D@rGbw?=a&k3uzA_vPiKy<AeS@ivI=tTinT~`s<N*vW)UEy9hj54>xN`8@trTj1q;&B0v;&F-Ln(e&07WZ8>D^-!v-9s-5IO)tCR#GQ!)ud%cT2_Znli^x`>k*jT>4$?Pph{g4(kKF`TTk@%b(#dnSZ9b2vCe{_PdoEbrFUMGxn+kxi-)_71eN6WGy=nH{Z7Q$!kr?>+Tuq}6W|cL4PaOm1;H_P8_=jg3c@==b`o?$FWJ!`aa5@S-`__nmPJ6I59kJDTvdrt{gSD5M?0hOS4U_IH|ANU$Vncg5p-s1FK|5BOND!4U9GyDd~uJQCcxzFek6WBVc0rCV<l0Hms#J?`^bv|-qtyt<2v%9fV+5jz=n8u4BA-sOM2K|<p#5kkM&-Uf+`qV{e2_n+G#xMbgA@{o{_H7gP;mws%5p*Hy;U7b)tZ`s$l~G4}vNgx~5-BmY@r!PBp3CNIHlQfG(Tp@Wul#%6P*&X1oXzHR*=YmRqdK4Gj;id(ezT)@k_DIYmF6OCar2JZQuoMcy{4D#$*a#^H{KO5s{h0Dd*yq->b#WiN7Er6qnhzHAi%Y*+*KWv6jCzq!Gr5ja*g8NUoK2bCGFRJkMcD}%(*yu8Any;rOvfMIDlKw+gQ1b53dd40d)G!E;B^~%NhN7{=V@3-b_i)p9vC};h&@u|||pbCa;w{UU(fOn#RSA?u2s3XmwW2;DDUQ#eGMUX|t96OD}D(%)}!2H;00=(c6`Nv)q@D({#Y9*bfd_ix><3SS8Zr$^{{W!|pQjz!Uadj<*urJp%LiWUI(pm;#A;Z|RhmM}H6Q@Z5@|FHc66$vnRLRh)p6%X=0`8Z10T>jsgQ$AS-hd}g<8Yp>$T-c(APH!}UV$f06JY%vr9<o|UgY@Z5|f)t0W#&hFlH42B$q)NrrYR$*%8br61b}PT@zHv(9)T#6Q>DqQ!Ux$@}huu>>PCRIk-tT3w|R+nOj0VjEIAJ7z8D4Iam%6tpM5NEV$vJ7X_S#P(4h=5UNt;tM#Jl@mYQtRKZZE1$~?!dQrfejG#>>VcXe_GQC(zZ<9|totyOOZ&KYaCTAtef<;)|@Gu`++)(CqO^5s*I*r3svsEm}_hC?l<vCeS#ws5Ul7N!E_R{`#1!;vpv<d^`TGT+owWtWq@l*0B7oHKbU{znCnN4DX@glQ{OKc(&*+|FTjO9c+T~$Mx@{by+4Ii^m0T7g)#psTLI|<88_nrQ@6FDB&*hU(zu|><NQr&RuQW9Q$8dSkRUM;8MJWHMGHwJGeoJLu)bUWRTrn~p5V6czbj{QcECCe3suSCq{e1c%C+=|hTk(~(Y#&|^!b<hNOyCURvC9Rt)^Oh`|Gl~E<J!_GkdXeMnywI;1+8R5JGPmTaS<+_3sTT!&)ulNZ&pP#@fb-tX=~(ZkF8U3QXFIhD2P-xiep<<M;dNCN1gr`PYsy)>t{O7IYEw1L2VF9C{i>%QwbLjImTSz0V!ja4opyS|4U&Xjr*s9T(*(FG(wZKv7bRT3OW4kxDC2q8ONK!f)`a>s`e0EgC|``w%gfzN`mUauEy?KDwPyE}d`tCgKK8Vir(-pGMM2?R1X6hg5?5YEa7aM_V33Io!`G@L;jL#*<8YqQ2k>l=1aw0<;oH|#3lbf7W)%T6AwmV2MWaQdkwN(IoK<6=9hh4g<6`)S2{|FCH0u}g+yO3Rx<g>UpaF|#gTz+|r>oUYSbJ>bv9-r(aV<qN&4DhM=rG4z9_DDx(n<mvMFPo+y}4C5s5>+nY3a<JCc}A|vJcxFZV+s1`Z6DCf=g)Cu^^DS7X{qJ>#`->LFERew{<C**qR4bFl0SxInM`4K#R+^CsE3CFA8|6R=j65kFsQG>EgM$(*(F-{l~e}1o-K!Ez)axEKid`l??P8K9zF<kinO^Rm9{0>^eG4fODEXz$yY*DLUIYcbW*d3~fcQ>1Jkrl+sO?m`Tzxi)nDTg6A|XJNb9Eiv7k`d{eFI`H;?rKAEW&XjtDI=z@u+f0*ZT`iGp2-OO`&=%&4L`59sMher4m3Ag0P?P#+2u=~f00#3e|^FsP$wncTFlIMAl1hglAkr76+Su891may3@_A2o`v8mYT;oNCL>Wk$Sxx=g?<;X~zoP^`gy(r*K#nx@jy(r*)x1Ob!d_l_GY)M|a9LW~Zl5mc>6w09?*5;enBjND|=I76g0$$Nu(<%a}pO=j9*sFqpoV{8)aZNre^s&*i*5t|YAahGgSJTg}!oir*Dxyvk;EH}Ets;O;Y7<al)`=oslRnbiX%bB1QRjmsp|+#EqO?<GLrB+!9Uxs7u?UZ%7X{oV@*?!0akyV>O!u0;?xHMM=vzc?XY?7Lz?yqez)LB{Y#wF7(wLqv{RJm-e5+q})s~&eC<_*qu_xYX0-SH!p5#WDdr`vKk&GNfPNrq%R^i}|H@tQu?XDf~DeRh&++d5UB6-1#B7m>v(ir18&;=7&0CS#73t)zl$po|#M@<$E@?JQ1ngr9NXYw;>vf2?&nnLf^q(gPS&P5EQy#p-DIZh08<<$AeswoyvbuI=|bu38zTn<w2Xq)$3Z1U>f>g<xf8FXJYxfI_H9c}ZTi%s6H$_w%)J|83jHF?bmY9#@!C|HS@86l#FIcNgBqofq4pg%eE4zY>==F2O3C7s4$Gx9_q=yNX$cymQxYv)emuzo9%zsxE;P1%YpA9=iz7LW8-<`1R^`#7jV`m?3(YwB)7MlzrUS+HcP*`~B#@HoocQuE%yW2bSr>4o`-$3f-!64NDL_V&b!0=~-0ILebj63|VZlfLc~r*T+!@^5-YLwlb@S;+LbXi~ZY@`)D(JS4*eG^k*J;bujih9`q0p{A<AOd2E=D;^+owNqr``N<$LbSt#lFUA_}TeVoG8~kuwI8A^v)@;9UngAE%`Mj`-0CofuZrANvXro@N$C{`bCu8y#YcV!>yQV?X7i%#>n#HwVh#{@poUH%8$fd>K+ltKXT~yNCp1~^8JHBulht1NRf}NwFGQ+M~;Ro~+Mi4MMQ#~?6ZKFKMbNR`1B%{PlzFDM;Egew#WR$Jt=~~~3-H>$F=C4()Zb=Lg<4=!<ZKfgN1I8u((#!<9mr?W_cy-jb*5BUQRW<za(Riel<dw>w0m+FI-bO3Ucq@5dO|P-(<(Hm}(<o1F^pHfk;#q_VbHS;^8FM8k&YT;qG<B}zHH)riG_z~mg)Q5`^SerWGRb(c*(Bqg;Pcgt=7t5{e3kG7vC@8Qs@~a<t2g@hygKf4vxLACCI}^d$iNem@kZZ$yCng+WW~GQt}2~4*RJB&Z+Es)GGX`-p=`pE6D9|aMw}g3zO#oc!SJT`X@X@w)arp2Q2$YKg|xrX1M>b#j+p;9T3`ZT(c@;2XW~Kn`Q_x!qZMw3JMMy^(xsmeCblHb3rpT%@@WQg_eTFP3zeW8zT!SYx?<o3`HDpk%3BP4Byq9mbqS1tD`YSp<2O|~%Ud5$hn;#`@}P||b>co?He_JO>5#>Du<5T#kGSo~-t~lw7v|0@@*MdqpW7d2pMMdv`oG8D>><lCc%6eZ%d#g7b3+pt;TByhH#P`7t1vVuI@W5HlKbMNK^ymwHij=$C9=bkB6k;&+xDelqq~jTslCMH)6fpHPs_d-s0n>AQd9QjikWgX<p2q+feB@>mVLGU)+uTm#0l5-l2}eI4yM}{yg6}4TV$b9cEL;|<et?hyjj&W>`Zud!ndjlZX3i2mwr?9+~(AApUe0SJR#+`%%e=+&_+^u%kGVmtWKTs)p^HUbw2e(H$EvB^u)AWqQ@0}1CII0*%VK2jJBPmVODYE!fD0F+%Ua3ws$DMxa8l_w_E$(*UO~LlTTFUtW5kc$T$w{DCM~9gZadv6DJfO^~%m^-;I9J5R;XrItd^rIqE8)q~x+U%W~Gmu-b%2i|jAE=hZ2n9Xw>dL7njFmXgUYp)zXKO{K$O!=&3JkY%^*J+NWYT~#G_R@2=!l*1i5NfLM2t$Qk&aDu%&;cTmJT~Xg4PPk&icW8qd-^HPWlsVcoNs}Xe>rXt4E(1L9-P@a@x0Jq^pj}RQfbY*wCU~D59vEVF_z_3n?U<$Sc2gc9Sv<7cZ1Ek*7BBCq&>sap6ml=>Q{I(iT;1i$Z<Jsg)G1%Fo5hq($Xo0Zn7K*zmpLD}x#!ghU$g0jhbPG6&UN1jV@3CZJUQyZzN4<z>9ot|=*PC0q<_@sB7}%91PG0e4aGQXGAsnctjFB)h|+XlHP#A%uB+)6J}4RhU9f6^?2FX{pbwT081c1fKU?+s-eNb-u<g)o8{bEvpW(}@$k;~;Y?yGzk^|5RYYvS0TmU1sg$PE`Rb@LHpC~_{daDgny!#n7`>FNEyA$?sYV~PvyG?7sIyds9v+XLO5qb}9nefLl3D67cB*?x{F9F&>!35dWmcoy<<sHApUMJP$yQHDt;wGJ>W6c8Ofkg{sXD-|@uqc7-ip2?_4OS-@@pZcQ>T)6>r`BUuB+(no762oxTOhkY{Q~Gi1q@^-8v?x7PmTaC%uIgC2l#_L<>V6+_nbK8>Pz9v7~}~jy&3zdd$I4jSzYw>;nZ?+YUFX}mbMHpCR&E5dIOknz~vi8oS}>ZGJ-k|V?I#N0b5Z)2iaYw(&3irT}NB<zU!V7CtMA6G?R2!@!tStA7q!%twKe{Wmgw6Z$g_>$9)TGxpzK6E7IuLyZ>N{28Abp2UnhuouwHHn2Dpjd&9=$&e2|9#{yUn9!~UImTT!&THkdit<AMzf23C@e6f56^uhWWBR*J116gq)4cQ$EYCtEbs3E(2WesSGr8VT)PTC5eZh<d#1FK|HquZ&Y+LUCJckkrk#3=8wqRq&?YO4JR3S&SEsEje<iWM@D50=Onb2cgqi(If-ZvpFEWd9~#Qsc%i?;CMcjc}-&s=4DxQKb%K#icrAw=dZNjj?9Oh-X#JOdIPaz0Qk*T@|zW9@sp+r-FUy_kuj(tgfi3x|-rqeGq6P1wv%Eum1s!u>i=3r{<?7RsxYdp&|%0fs!Di3l#DIHdM(&_Qet%&<AUD$T1LX(0*@v%pR1~fF4j&Lw4ah7|^;&^75|HbmOnenNR7B?Nyn?)ZP<rJ|y7Wcf^-yH;(hiJD|b-Bm3|LJ&-w8^cZuoUgw?@CtPKjn;?&#{k3t!xO-POIXhA(j=Owm5#WinMI=X-W*PbP?OSQW;R=pGN2oY5;$R&>Sb9YCC{@p5Xgo0L4G9d8m)&hnZSBP9Q7A_O46z=G?11G)pbgg>5xt@A2=IZzBeEyt%7!M8EPKqgn}xb1*ttvQv2uy*E(&TZiYXqJGJ!5!%VgBcza^xoiR`omNTf?R)E>F(N{R(c*j`u#6LDY7Zno|>HNR5LE;(`=#@)WW3Gl`GCSokyjDOtj&!)d^xHby#k>V(#H{&<q{cQRkgoRar3sqJTeX+s{u)z{5va6zwiEAHft^ht3U6CE3_zLuZ>MNp4cL*ESF}d&637@H7LXXgi<F0n;R-6LUpiOwXd_yf=zL|6g!y33=jOc@PV}KDCjuD-pfDACA3NoTE6ovsVP#H${*y1iTl*|~~?dF7JH5Ma8)1?vz%}qI&JIBihcTcBo25&z#cSEYsU@s~|GvdzatO%?}BYQwy8fd#xceL$5)fwmmWoKj;4e~okry~3`U$LIiffJ`((mA{%g7I=eW>^mH-J6U_W_?Cj(nj_Ox71yClNl}(f|Z>*;d_-mu&|uXNMy8b7U~;jHr6gU@I><4v=Bg<9JGt_j=vbz%YjB*Fh}-=!a2|gD(8&2q*L79b%wiA(FvRbCyu*JxgGvvUY+p8dOXkv3-X9QSC|KQLS>#2zLVd5dc)oCKI7h2js9b5!G7VkO#0bOCn^vmyBg(FRY99mCw#FK5cI)XK%y@c`2j9a<!9V8tE*xsEvFgm$!Xj?zNew^&kQ7P2KyN{CMbimycaf;buc}XwMrKi51csk>V!`ieLPI>7<=@^gOFwVS5zakt&OWm4kz2!umTZu!V*NXk9Qjm)9D_=N>vRH&^h$#xDV7H0zOoLNcQ<cM9>v05s4nXNAeCmw9>SLy$lb%I^kP1Y0=SP#ls*^I14h?e)!<{V2X!Tmf%m}GE1U2rosS5m<U65Ri<xQ(Ra43yp$YOQ*Z59f(iMqCx5THy6WluF=!K>@`m0VR+@0=R{xS(tTyfmRhNJVlwFcNuKW_Tg!)Tkjxv@>!M+k!N*QrW6Ss#!o^XPaPSA;JI*Cr*eOHCXSP$tCZkh6Lgk=_oJxcaF;sjNtkQJ4clD$Fz)t!-3t9~bh-5q*$+_xi*>`={0rprofy_o7&ceY+au`94bHdebDaqxi>RQ5`CnPG3Gn9s`-&N37KK2tsGxA^-)*)8mxY+bF>y57xHnXzx(k=c^mFSE%n9<1L5y|93n=nM6<fD07Vl0Brb7PPX;TH+pb&uSKGegV7I6Hxg}_I9S(MU8_vu{JwY-GVE#LD?<Y73*q28!W6fvJyNL*g^}zL4_^Z*EDnl{Akc7Jh3_#biwjmvd>j%fTmEUL3V(8UC@OJc8Shjzbj|D_tiDD194<FB`>*6ckJP^Z_3;k8KL_)2pgyNVxsbRm-`58m~!)`=$)h2sAw7Vm3PI#p@L)}DFCiWCg&4CMZjP}0a68Q)ZGXJU97&>sN2{1BHmc&OLR8EcNSIr8gYF(XP!^zQx5iK2Q|P%N2~<~Jg^v;=(-lB6CPaOF_!?VgMp+Ds63eH^JT(-Db@*-9b0xHULLe@Pesnc%a0yR(V%)5@Zj=cqSGY7BRB8MgEs29N^jCD^7p(lXycwxt_*lUy)rqU1>x8Ed*A7k{rA4HNq+N_zet|szxm0Ry5wOx(S{1O&%kbC@iW=c<O??O^NLp|e4)Gmw1N5pvMW?kgDy};O?1WjXut&vq=~Lwv)bJd)1ZxKiGan`K$-|#T}^gY)Kg8-9qn^~0%{`;9ukiVq=~LrC=Iw^r8L>K5Ze2=WSZ==6XY%RId#g%J(K(m8^1puw2Ay53t@Hou~(;jJHfS^_P~N~(1$C&iC&ZKhX?H)n`}SR5qleY4*O-gPEPb!eb-O?UjI~WOx-AY%SU}8*U3_4!mQ*;)F;|6)U(>9O=5C0z4wFZL_;e!cXi^`N#9n?PqdvpOzq2rwJ0Y+o^ndIyF49x?oi=9*;PKJmh$No-?XM1EBsR2FqPouO0kqU?UkBLio;viu!f)P>6^SurMoL`xWhf-opvhS2BuBa6DLl()U{-@>V)qpZ<V2vg`z88HezP46R=^z?F%15W2}5Ad-O{!r6VjSUY+t?G0)W$UuLsqRd!89&!t&`yXUq{_-%P8;Yfo%<qd@!krPyI6n&Mx8EKQ@#EBEGBCD?11@!8KZ$mAcDH>F8gdSAFam3lOgaxRU<Ah6C{_3oEEP>Vj&eYFna(={N!-Tt$u0(U!m56mHkqs20lzk>gzBHm|<9hEL(!+Hsp&J*f6uo`B?2ELSZL1CQyKTvZ-8R0D8{Lm1t?H9O8&6aQiduqPWvHs9?CV!+x~}D+6USXcQA=_YKJ@B@uTE*d`r)8Wc$$nlnrw<k^)I1~6u=bSs1PPFlS-JfS4y;mOJa`ul;~5FK4D4voy*b7sxiHcawd$6JapTVI|fKleNJSD1v=$~dKt^7mrW+%^MyT;BUJX3J@mMyrt3nfPr%1opR!|9(^Mf32W`|7>x4!REEFnw@`5(#9$9JJQGm*!z*S_)zk-EB$Gq&7Wt@}mDqD+;csA)&ih@{F6j(r2(Q%L5{usP>w?KS_QskU?$AQ|TzygbpiU}2A5mJy(5mzCVokhxCJEu;Za+#P_-Wopz8z$VPINM2Un~r$9oW6ZdojB<Vl~J(|ltz`EwQzdsJI)R)s|tO%uIh-lqH986<<t>R$1UBYV`%@fl%Y|d^qRFHt~?($`wbKBEqP6xzI1UomDn^(3!5sGwd79CCYvpEvOQNTVe!VPx?}N1t(r@<>}CsoHHIz8z3FQL>ct{&KRr%Rt8T^v;7(NsYBh?!e0jz4|DI|wd0bDqV$E4-gGFa$pPAp5S6iIgZFeuYsHGv})4PU@O=;Q%?T4H?aon{b>8npqCel}%s<!m2c{*s59@?&frEp~r{i?*8xH7NXPnVT#<<oYXt&gj>nO6Q}vdl}t_n@>Z-mlWhnVj`*#Cmrw#hVf5jcOKY{_5lxYO#{dzeSD@x_HA|_tI`UFeV!@-nDQ}yeisv=Ngr(ksrJ}nvmvY@J<)HlI%5VGCplHa#c_CXKFJQw%0bY5!Iv=joFAXFSDuWigr8V+oq<h_Ed5n*?68WR5yA5Natp!ugY%Iq-rYFzVIhjNtP!e2mjR49?7f9M74GL-uI_o5SPt}^|DFJ_r9IxlQE7XUQ@huHPOc?MPptjYyHuBs4~^ukzqLRMs{FAOZ1&IHF0(=S?%PQ`ai!uG0(9OPjZ<ii>lQx!K<l3v|9XwYxDn#_Nt#sJ1!Zo6H}H_=^s_EPI!xH@5JrDY-Q^|yr$2QZma*pe;W5TmE?Wz%`z!WO^l?eHt&6-{D&`0t*sFDkS1-fzf)IJV@qr4W?nVvrT$)+E46N}({B1ob%nf(I^XFdNR#ta-`v&IqEIF5piR>LGTB#s*Dlx7U+b2|L!Wwe{7UnCx=HHyzL~W4LZ_3z=<D6nJ$QY>OMmv!R12xGGa&lAZ(7JgnzhpiBzLA<tDC%BvXS;vuTJ?|I*4*QXj4TGinMNdv4cUKC|R)34ZxWh7-D@byD51%Y`SX?EV|g)C&P>DUNv1M<@-3bTkcBuQTLaZJ2{!;so8XQI?37;JzH;Bj{DQ7k9t3?n_DzR@*fP^_=_i93JZbGygKev*;=LK^LysR30FtobZ1tYaOgi=SVVIc^$G8_YFagu7pt5NTa&vNtu#3g<UPx$LwK8f!{Ua|25sUaV3z3fi&2@C`O{aUlE!(?s=G#ctdA`lKJ)5?uV1ZaJmvnG(Ua-K`-7J~o`ZGr>1?*Tfy4etCyu}8Q<EM-C@5m|y9$b!T%EI`U$S#MH(Qe9VatTSxHkC)xI5?*UNgf<eO8<B=$9k47-`BuYh%r=G*K8PZ`+Dj1DZ#D!drEG-fr&I37^SIB>be8$DK+ud<uOY<Oyfi)6t3fpiOv6W!mvA^96mv+wdvAyE}R6sad|?HT{wYLhGl=EZz?rC->4-JMKQOrq0kM=_$?+CQ^{M>-3smK_^bQ@&)^-&7C;m(oHcTo@;LOI|912cgtMcX<qT)*-nj<wYdqso)xO%>w@NXTXO8SP3)swrMf99>>zHKaI>;Q^L(=4P$(~oYB^1%+h~iFhOE!6G~qD4EdCS(`Hr$twWivcDwkE?=%z4lMh#V@P7RjaN7!$*=g}nxaKFFR@`H9$@jT7*O*NgOS-Z>(u4MH3M6s*o75xNSX~J>Y@nuMJuTJ<jEDm5kXcHb2)gdMeo!hXEJ5z-Ydw^Bj=`L{bc5xrIZcNaY$=r#PF8)!g?-;{0F5woaVX;=(C*?bt*LNj5X=|1*XI@XH%W0c@R_McF7o^FP<3S(ywyZ$Kd_GyCqU|d7mA2A^LpPvS?A`0tNng#LU?)zw@;cO8M@Fwtcv*6rc{iEZMmsY8_HyF5t6$hqJoeg+`h-_}a_)X+`dT&m<wGm)1$n}$-&jH^(RtLTyk=N}I|p^b*XmcfnS7N8ROVs(-Qy|kHoc**IV(*#RL0*FPMmPrdYSa)?bRt?%S}@wJ?&0tg6{5Uf$kc?)7(*hc2QNd^sJF49IxhA)M2CvM=2z?I8VzvQd?->jnJ7s5AuYwR`OkSuD9HMKXqx>@zY|p3C~kn4%sN<ys6?tUzz7loN&<@xAVzG*QTP6SvpM%Tdq}dWaSAbE4h5Wo-DWAtsA9yPMY%|PZZ!>UKQ+1dhXQ;pUPMaz_}JDV*pHgrkVc8G2ccdb0beU>Da~esD<Xc-OMGuVa9HkxRf^&d#I%R%IDQx>6JSZ)Yeg#)h0Z;yF%}-L7VW<vsl&1nchAz_Sl(fYQ$xwDaWQ3Zjc~PIP)^kgyb0KV8evlv}CJhmZh}ueQq`-Rg>(eQ!Vh$j281B_v(bNxnkd^b0<!^SfIqY6USY;hb-KnUY+pebZP9ll_t(7!QcD4=IXs~E4%Dz;@#S>gz?75t2@RU`&F@{mSU=q@0Bg{$9^Zs6D5E%)ofF?T;Ork$Gx@CpMUJcaaYqz0e6psJnn2~x(`<DOd2k+Q10V-^2h;q7t8Hix@`CH{K>@9<^E<tQ{z0g()hCAw6HZ#RXbw^x1RWI|3j;v!`;+QHg!%P;U`X<aCN*B{KSdlE>)_VUa|Z%Poh4t271w?EL-yvuTJ=ig0*#?IB~*Nc7kgVCtS^nzQ3Og+PJ6Msh<8-gEl?^N1ll%?|nB@)v!YH?L=)7H~ahEcP8#nvqqY)X}a+0gzu>^0d$c*y<`4os}{?YL|tDD+Jq<L(^?l!oN}#b$$*PNoABgxk;jFVCLG;N_y6b!<%Q}JleOnWO^#G<*Llt3B`>@>?qk_dE+!M97=G5SQ$8MNe97Exxx>$r?hoe4wEJ6q8+E*8auMWF=hIC}?#hoFWt4yBh1pJ}&5V^{_=HxIM^kkec4lBTr!K2aR5D(X*{Dw#Wt6{>G9`ZUu1twHCZ=YwWh3XGjQV(YmwNQ;tSWbDcB9)?O`2@_x$dt_#hsBJ=`a5B7eD{U&;8=3|M(}#KYrmK|L_;zPk!;kU;IS>-#fqf=`Vi#i@*KFUrz)Tl7o5wtMC8p{hz-71O3mRBp-b7gV)~w$p^3L|NCt6{?Fh4*$1E1+kQ4Nze*N|zyBBBljwhZFZtlJAAI41&wcQ@_y1P!|L>++G^6|Z;0y2nt^U{Veejj{f2w!&CuUb4{Ljhzf2a5OmigDIL{)gNzx?_yzx~UvC%^pPe)$dkzc+sQXTSW;RKo?EfA#HOeg9W~^Xq?~{Q8Uk^-uoG-zLBQ+^@d-tGA~rj#K}y|L|Ae{M8$JKi~cJAN}gD67#RW{zEPPt@#hL^~d@b-Z0yyvM!Uo{@}m-)vtb__x0;9CBJ&h?(*N6Lo)~aga7&`Q>)_ej&5In<Mx|hx_$jSx3B-~_Vu@JzxmnQ*Wc9to*3zye|-D;_in%WnuaFstcLFKP2)1V`%AmK*Y&>MwLkJ@yRUbr=9uZe-o1VO^Va^FwSPhH?)LTX+P%MH|M@repP$#i@x|NMe`LAguXyYB^*_IT{pZGD#P6Bo`sQm>3C8Ge|Jd5~&woqrFtPqG$v-s_)<~Ya+i(5#?YDk*`>oI4e(Np$FUjq<zH9&c9sAF}x&7APY3beDZ-43bTVKBY_G|jz2ju6s-}<`!=YO19$w7YWjqlw4)%R}S`0DK&Kf8V7uW$cK{}FHe@b-<L-~QG2Z{PUy#BTrN+cz}w#?-hG+3TCH-@f_g?VCTpee-Sm&$n*>=C$PZ%`e`*`RBubOpOkaeSPos+wcFo+wZ+~`~A<|e(x*xpZeebIJy1ayLQ8uZ@>SV{r8ETUeQzh)|YSJdgJy7ubF?o_4V7gzIFT7TlPQSx_#^C$?aR;x&6T(-@f%dNBm%7*BkN%zJ2@6+qd7kefw{2-~QR{+dsH{`}Nx&zGnXU_RnvB_|xR}?JwTG{Ua;Ab^F85TJ-Z%Gpl6p?|k9*o&RwAqtD;I^M|)T`swXEe|Gz$@87=jN6GDvzIgl2=k&i>^*`!=P7QLAoxb~@Z{Pj1+jqZz`|g)+fBgB|cmLDvkN@cQ$A5VH?pJQ#{l>&uC5^=2eC;d0`Pz?u^R++y&DXwR|K%_IzkJ32=a=w*>VJOjH-GUTe)F~e<2Qft`QLo)&nLdJ<e2}jcfb43fBL2W=YM+ZpTF?Msf=0J_0M1V=0AV+um9<DZ~oKgzwu9B`0PJ@;XnV=7ykYK{l{PaZ~yyGCjLw^iu&Kb{MG;Whu{7G{`BpC`TAFrfB9d(n*8_w<*)zcn{WTi7u{Q{?Mpir@R@}xJ38-68-x1y?-=Eu|ME-!?YloCsBSiOeX|IY!O;S@h}P01;Yf=RloYLQOJcT&*1C7C;^?uG2>Sr7$QngPTXG~?5J6aF8=R$ll^Au@lI4=csG}Bsc8q28%z%>5z%huj0aV`w4yVeNzU|1_w~`3+vov~!U@10$J5{#CDqp}ch@!#Q*NC)HL=@&9jks53OGe;K#y}2E06SH*kOYR&1vbbJC`w8K9?zi5PZ)?N2M?K3M=aNrz81k&JtYTYlrfZ%BIxI4B59Q5cb|FT_kRx>)TX{H@~7rC`62UCn;E+?-rv**dc)tpb5E-+hij#uIRQVlI_KM}s5m{>s=$7_&ux(r!QeM>mwAhELkv4bY?CeoR;w}C6!C2<;H_|87K^QL4t<CNBJ<UvsuseI@98(%J+nzPnfHb4iRoOh<tA+!>B<fp1jq1xl#a}8N&Z#xsDVYrk=?y41v@HY4n3}<GPk(0%JMITLd1d(7b8Y4lW{&@3Z7wu;BfC;!Ga27BG2&F6;7h7x+q-TtmgDs5jN;E<)OIKl!r>p(=QlYjVJCIHgLyK6^R>$%1DVVLn;4JmuV;2I)SuFdIZ?&@-5(M&Il%0cLq6JjTpg#s>dLYsmH>3TFM1kOcfBp6N`gD+OJ072D1_&xtB^uwMusqzx&X=e0Gu+!c|<E<lVwkc4+mHn`J0fAecb80>s;r1Og9A6=1&VYZGiNI8g3?XtFuxxdY^x$Mn!jkqpC@k-vRNo-Wux0(Hc@MvLIkTauVl9GXI<HQ{9u%B;1LFSK<eBgy0pou-m=nF>F5JZ#{OA#ETxz|?`LeUM9^%+p-@X8LB7WH5_<=VqH^yA}+7<s2d#wJOt6c!W>g7VdGmU<AvsWb8v`W-{3inPH&Ut%KrTv=$0Fx@sr<^)A@Hm6}sSysgxvf|0n$<Dy6f4~j2E9usU?<fZgOev{yGQD}k*#iyY&pxdW{!GsjGiEg$EU(2BeEcZNqB|-IJp~+2g3#MU%c5cf=w{!Yd_``;|Lv9}C4|AW-$ZWr<R-XwA&Mj^3<xf^C^Jr!$F{H;|O>2`wUw1-!#J_BGvw*7UCBvm^Qh`4(vV`|tYJNnr_)UUsm0synl3(^$(!m{qt%CX0o!;>3t`eLt`%QwaOs~?+e3J#=!>~;->W*BQORh)52EkINc}=d<U^yK&h?cVLyGry7TLe?1Zu&(o{?eJ>B-r#HTIsVZ{Y`Vf3E51R-5tC2PJ)VH{Vm&uINt!D2Nl8Bx$0tsZlIq;8R35PEPz(PNWPlU;jf76o(&uU<JK_zg*=0b;AP+8L)q&)awwPf{p2Q519uQq1Q&yh_j&9^ayi=8#W#S9F=!M-BZ!cW8%8a3-Ir+R>%aW2%D(Am(y>0&8xrw=t6G)9C3vLe<dk0noApR#g5z}9BAS{?HxP7}QaZF#w^2Sk`#ZBDukl@Fe<V3JGRIBED^6P#!DjW^kghL~^FhLx{<fC*Z=DYk#_XCRcK;8nh|bxaZ$?xw7zR@U(p5I5lk704_#I$sp$eDf-00Fp>C61G8tTvn__5Ov_*^zKeRzBn&t=IVBJ?9ZW;bvjiQ&2)dU0k_)2?-E!MEO^;l*Uwn$)Om=gsM|smxQbM5d@>IO_}DjK(J<h!|CR5BU=RkuP}>qn8c7a#p~|iriOLz)0TIMOxys6-0~{F4bt{ijZbBLWQle*AlQu29?4+drJlpqZ<|0Z$;FL1g-T8nfygg!=RhPh*TKngUD>58`~`dlR@TqmKXfJYaL+=HZ|!2vqm7u%7z8f4>8n<VN=srfY&hC5~$_C%;ad!*mY{#By3<7-MP7v9A0Mz{oaxtVS`{%MIl?<2EhVXIT90I=!k6kEs%<5AZ}r%uA13|(#+FU$*_T0K(Sur*uql1z+j#!kgpng%%<cL3@ZVfo6CZD$Q}`}-mGOS*c}&Tj*Boub<1sM>ZcE}#jru=Wr8oSnyT6m*oh2nRoXGsiX81|BOs~-E|wMf_Iizig?Q_m4f4HjwwQ@N$>DWoFt=&S@Ihs8MP5Z-BVd`bU6v`|AH8VoYPHJz0HK`7P``{Cp>fePK(ACM?bpi$H%Uy{E#pLt4ogWRwb&9MYsr2x+Ck^v2jSD8rM}xys_%9TyQUAuAQ3F%f1uL{xHbhC%&Mt&sY*qU(`-%j*2HZk=3+&kX|GYRpnqFY>;y=9TiFfbyK15Iu~+<r=wq&gbJBLRSXCI{ZI{5R!qLz-ewH54P9z<~<!)IJ(rK(GNx!M4AIZL}HrS!aJ4RZOqi)6@qhYEJ^?_rKDBS&p38J7u>?}*2Wc~Ka31}sPHQm}RYyhAW3EHZsJ!ymm5u=5EH4A6K$kKVxpa1N#Dl*alhB`4+x(iC~GpA8-OTV99BVey)YR3+sSBX_ITxB~mcvSN5fZmdXEzIOQXUr2e5KBd`bycwot)-obKEF~7-6exg4D^n#*zI0*9esWViC}$c@)pnRq&C5aP01ooYC~JbXnKyx0Ox{^Y%Wa3vX(MS_Q*8pP0kudQ6;dc%@$T(0Nm(F%!C#VIe$Sqjes%62#|1Y9H1S2$_5Ez{bHfpldGP5SFD^Enc!Df>=tnv0gG7K6rd>iZ-nV6$D(J09E-lG*-h^>0+Q?5w+t{VvD#R61+sQivW-<&qOCJYzI%EIU6)vu!EOx=Lc<!G2tK9XbgSUuN7`szvi9oItRl-uQ!R)D)qSO|qI+~AL1RsJfWnIG0Hv2_392VWj2<F8I`c{AEe4~D4F<D;|FY1EUZ&lp8ImHT6DhhjslzEch!k!6obA+V1T=+mW^v4w9kbb<pzU}E3-T)q`U?tws`pe*0Uz6fF%<C<;L8%<n0rRR$Xb7-$k%SqX%sB&lpAZo?zt_=8EeOClfH`dV7*Au;iM@Fdzs+Mp5K{YqXitpmL#s#0w&cIx|L6w40}MQhAq9wdrl)@UMTXA?KzEr)i4iBKP`L12C%L#SoFo%;E&+mAYrUX$;kDdRVdW9{0at@!#hsW<1>FHJ)=%z;5B^@?s<`*<ayj<?dxS>Mt(A%I1-RnkD(*Luq`RNrPrtE7li3a6LGmIFEL^Sj8y3ozx(#ALZG4`uhP9iVwj>Q&1n>@Hf(xvFQ^3Gkay#rRVZX*J?XIM9?+RV8b{p&Ix#e@B3F8l2-bC#opkjzXaH_DC8!cjwDs&V^!zgPD|Q*I#4sB=CVbfT+%^;t28?w<FQ1hNw)M$r05@nD1fk)PM6rkwt<sL&5MHEcJ=@YzOwHEG1slWEaNA~P<uZFYqAk?aE!Tx<wTag;Y#zCmO;69dRmddog8sEuA<**5tzHG#pb^m2pt@EK{XX`l{?wo|gW}Bs!{3)$0~*)&*{YBXhkgUI<mGIw8q-N_nak9lP)%}w$4=j1<U`xeb;5_XjYU6nY@ES39+kqZq%oM)%eD0P%>4#t>9(%u3*yhWq3jEQ{R#(&T8)5ZnVXZ>(<6^MHFVN&?jF#w;YQIni&YSmr6s?%`(C6deW}2bClTxT{`k>lO4VlAl#HqGN15P7uJ7iZ?nCZ~Vc3uy_B(1RbJ926A0&dcR|IOW7*eZ-Hv9I2is3w^!#(?hM6e>O+F5FbP)!IO=FPU`r7{EIb<x;#yP57{lcP3ra-J6S*z<Oo*ES9g<3T34ymNWq)oQhCyB+y->_?g4WR!isqT}nC{=k>~+q@rTf}7y;nKW|d;?nO)18C0XVzVV1iq0ms8icwFRu&0Q?D}et{OI|xg_ySGVu<#`jv!;a$%}$~3ih2w!IF*c?RycUeMjCS`&PlwPB(LX?&1h)6=W{<u*uCJG*RxSjo3Od`K$Tqz8_Q!7i!rxCLWyjUhcasLia_Ru6-^U$X~})G6CJ-*ogZZ5*oo0`9_rI?u{neeY($kPpVs&q(OXtkTBNk77^{}-S;9!-Es;<!X*{~+=;Wn`Wr4@vCDL+Y%Vu)D;{XwCUT><qcOCF@L4{98>of8-VZ=HdBm<1Zyy|JRcIYt>Q-G!x|0V^BVg0<Lv1?YC{1K!Nx(tF-~zwD4i@C4b*b+M{rZTtN+W8wB(P#BFl7~^vx;Ht(u$YW3}NxuLnqQWMb=t4a2f%dwwswegM`&`V)6`9yj_>1H+JAO3JQnXN=Mq2ip(+`I1Ph-`3)k`nw*HLr}=_>77x5g(5lI^l#qjl!K%zyOYOjm1g$dZaXrww{Jfg=L$aY8H%Kuh)^Q;Pl^6?~XFu>FL+SVYz-a_*6noDfcoCzGT3*pl<AE0`T9Pl`!5|TgO$Z+dbHOg9<!qBK*R&Ppa#|)QZrhZxopRD!l}&XV@TrbfN}jpHls;{+2o1ns?U{(OclTk+-`ct_nUPq(!$G1Ljp8{RB#ha0VHg`EjOF?rPM`5ZFA}sVW~Kfv`a;WqZ;Irh-@;77-EbIXj2G#qYAVw4I}9p?+g35uY6Prw_s9fi5mw8|QAOW7D^s3;?$$~etFEqka)t+qV8tbYic5;v<#-s1EA#?3tinSWSeO?vrLG92)D?v)ep5P)f_=?KY02`w0Po6brk;{%w?nNa_n*><H`64ZEzBqoJrL6@PVV_F+*J2G1krj<dm#kTt~X@tjzXsTt|HIhQBVn7iXRb^3t9XoSc4gI5=L;W>5<+h4dNIhecc~9je#rx`^bv~t?S)P@!--Uvmv=J1ecmcn2RdQ$v5IC$_)4UCJ-D~w?%ZD=5&nn$cqHM;YWPKkChxFJ+@)_CqlrA(1_`GWxa0nUq{9^j?flt%9qQYtX4R38Ua`9*;=WBva5A+WMzWu3qwew5J>ktXY2fmd>oF9o*Y>n8>&^uuBg)pSmZRe=*VdV+^B+nOpd%rP*eAUbW)DINYKs>In&*CcBGl@w^MYdM!`^TmQw51Y1hy{%WO$ra$5w`W#5#!T{p{Z2VomE!Xh)!gzL%x1A8~4vfvSHb!&rML8sx>j3$!=UdU(_3@ycu?1QD;k<C{neZ(IO5?M&8I|p65puuqufKCi$wWQ+%54=cFdBN1^8Yz-{1{lbSYhWM?J|2`EUGb5(O{xm~PI=%o40b%W`#~oJcE6e~`<olOVsOwfs8X^x=Vg`Bl{v4f=4w`5Ue3nHUtZQo^62t1nHY$9HRkt5K6YEaT9G5K=u!9OinPUE9wdb6JzwF+^A)QQh`euJ$?3c1%De%|m;Du|QLv*w*wILbB3<P8Svs}~fykW5aZ0B{inN|(sg159WNqrDFZq(iv?HysW2+Eon9C%b6EUjv8<4#JkDW%rZcV-_$4(<4S+91i=u)*pRh@1KNH3b>VUzf>(QgSlSaUo`1iRtb4aZC-Y!(}L98>~ds#Tvh<U|FP!kwMCSf&kWbZSRu=PmZ^CSud=!j^V{kAq6#T0DPRmrq_k!jIyuDWx&uvD-$B*Cu~*wIw%!mQ9A4Exi@0G;8&HX|^P>kH=<%ejAz8G}N-x%@`iTbZm7Yf~lx<hoG)%LOYS5<%$o}A8S<@rnj)Z-RW9Ciysd<H<W2kT6~s&Xk~)4kJ@p?zh_0iByY%LtB^IuSE{ecief9#Rp*L6JSR>gV3XxD-5G5OtL5adNn5tWS-h1_v@YI8CjO4RZB7P>V5}JiGnxd<7SzU{`xB=zP+be86&Y$~zUk2UiPeR{^NniFs>vI2xIv{b8D|Ii(IfPft;{@e8V2)hMFxdW28m!r?#rqI(1{eiqSzHhnud%KoeUDeU`9WH1{vcOk8nMygb>#ay^Yx|T$PIard23p?z)+sj;65LlGw>;*~IS+=Mip>9=}6Q`iugbO@5gR6MZLW3o*5H?aav_30Nj@>>ye)M0L`)bcCw35w!TsK6DxemG0^;$Sv~Fiv(>lvPY|6$S$*)wFMb-AL_Fw^MVe!OY3zWN^5n>Dko3lL#q&|*($bb>tRqyqK1qnXvh>r$e!q+V!12Gt?<w)95Ri5Y0aPIO><vd`&aHZ^|~SkE8zqZmzOm7=g}ZxET^~FqnzDfRgu}2)2`~tGybT^Y{Tgjb_+AnVQzz;(37sg9i_-ctcJj>t5T8s;?WS5^@`nqEhg=W7|~~QEXrYh!Zf8cKdG@Dh3FCYd@TM^FO0%h+mf}i9&JnBz^YwMt(ZO|RMd(Hd99qL^ra#N2#QgG2HdTyRxxx?3EWiVBAyNs#X3fH3>rQ$9sT7XV_Yfv;W-^7f;E?F+07R0IEM|%J$|&h1I^eg4zYAVr%t0_e=U%MNYQK6bmX}_4Jv^<9yD^QIw4-9Uh77KiAf-5Hp&FA7+En$AALm<&ZK2UA>Cym?c7t-Re4;?X>6oVfKOy2ehRFS-3MMI=xWxn*8XX}O3ry>zs}7p10k(Mu(q9v!AT}JUm`~+8I%57$;aZ<s>vgIPZVa#g`N^GV$`g|As23t7)ILtr-MYWa%WB#0i8(DieeQ*V#a5HIgz5K_!CWtbsA-Yvykc2ipNU3{Lz59rb&?$dmo=VjevQ%q$BF5UZjbZinMN7f~7$eb25p!m}pX^1zm+TWKpD8c}1X-^a<)~vYTtNk5Bg|RRcb#KX4iXo3t;NYy2`ga~c8JdX+O_wTk{q7gF%hnbyV7A!DG+qRyN~z-6cR&1OW;tS-!ny7ZF-2AL-#s6W+ghW{+61lCu!Z)m!uvnUgs4tk#{Ht5}`YgN*d>of*7t(u7e6KBK5L=K#2auREDmeWX+rdrU&)n|i5FcY0hzhGxUCGaL?S%1#F$WfY+>dcD-)%_sC8HGbLo6(3)xm((#k}UYVd($r#x>H1hh|i)-aI-*Ayyfi{@uqLn)oLf?I5V=8<4nJ~Nz-&bNCYdhw4l2jGy-;{X*#zGfqIfpWo{J=E!X;!F=NYh=2i#Qq=P}}CO#V+nFp1^z0GUR$BgH0Q*y`$j$0GSs|ao-f~lEV13+)3xl+lw(}|(DoC)!ubFC**Q0QO~A_NDA6ec)WdXgn#;Cq@R!oX}9$lQwrZP<Faxzh;vbOs7x1NdozYGH%ye<rw18kU?7o5YbxQyWlGnhrRcpcQhbScO2<$gfvpKV2yr2r_pX1#3#N+=se(!-u-(Mi$1pE#7jJKA>y*SMOLZ#ipaF6dQWYi<BIGk<!C2DjE(kA0&eH<kyTKq-|vRO@_3Mdn~_+&2T1OHM2p!Y@3R;*5^*cV5t-fZ<%|Mpw-p{hH^UUB;Dllid;Xd5a=>x-<-J?`Pas0u%>9o!+ToY{A_a4(w%#eqKY0R>w>jaQ?cdqb1!1F=8LlCwXiD7C)Z}AaFuHP3NPrN<3)-#jB6M~)=AH6x=y+^T@=Dp?5Pn`<;~?Zd2PL$Ez=D-*Yz&hGa^Qtd{*caL0`g6o*WM{##@@%Yu>WlUTvqgCakrksZE1S6QS~Gn7J1zO25%oAyAX%-K+W~Pi95ta09cL#J~)<B13D^*`7O%f_W|cT}@s~e^}G6_*%qylnKth#U1|+cVyaO-qCpnjnsK2G?c6^HI(|&Bz$AX8D)a&CqjRlNiN)=61dTwVbZ;wdl94ClntoNokl>Fu~&rC2<UR(V-hCBkNLP4RYh`f8-+mStYCrb=V_T7^N4i~(-a@)gG8{dW4~-AjH#673bzV@NVv>7i-GNwS+PPOD`9M1k-OpCDg<hjV$rMTK_$tKb^DCoV&`5YsP5&EA;EL4u_3{ZWu-aiDQR@WcNgm30kGU9`#F8QbU%qU*UodkN~5djJy5aBZ)Q)(!3`3@%2iKJ;2;r<W^+F0shqp2W?`J?P9vZxoj?z6&@iaqt%Yj%yX1V>AiPYpWmEGD9aIXJtw~?a=Sa`-CSuFUH8KK4*jl}FrxCF4*1AtU%V;Oz+-%W(>SUjF7P@}LZj(VGSaU^RROe2^iM>}OCFJ8(!E%2uRjJ!i<ZpT$Ws3J5zwI9zS-9`}GE>bqr2!m|qfBur55?nBPD0U_W<h&P8-S0ajPaWHIb5+20_vXpnq;bb>@-|JAzk*Q`S)ay2&S7S<SuyPGz_YhvO%yI4JxVLP!x1L^NG_4SauvNI{|DunhNrX(+K#Kd=Z{l1w&QQ*IiFn?>vbz!A<2Af?5e-_O9Wr;EO0@TrFtYw~Ij{SjO7R7fz$#icX1KIE{cg8SlBU3W3O9q1fSfv(A(ZX&9KCI~^O=ss0wwxs!{a5}3qC@Z>NoAs5fXwarQTm5ZF_UfG)ZIa>l*iD2|Kbdj?+khGRkTt>My<J|0vaS>DmKi!b{wU2LT<k~J>l2*Ydtb(Cxh2I;WFoH$8r%!F|p?`ym37voZ;~(dhgaZ6(dOd@0=mCHEr6<WAdO;%teyK+beX9o(sxdS0q`*u-anYE8r4?fWys$M#19vYJj0wcDs9NP(WdpS56%1xIV0;D%Tl<6Mkq91C17>iN0x$uE6<`Jumwy4LD$n3q%K5o$LGC+`(ULC#FZ%|b%7^wpF%qkj3=Awy5}{C=#6h4iNrX^k5(kp9BoQ{1UVRhIv06%oRrC}N^;{!tCBmhbp@zgjy>tocM?@@^>T}owP}nbG#UjkjIL<2+G}jV?P9Y#Da^XN!;Ua>ra)pCJ*@_6bni38O1tkE0DoS{cl#>AXMp4!&1Vm*697<{iV3?x<c%x4PpzMFLr`?qgz|TCYDFA4cb>Gt@<vzg6Rgq@O6%q4z6bU{IJvq#m?TwpVN_n?^e||y%<&yq6LWPWf01@)Kd)y{<KVPe44wAY9Ysl*E4Irg^#PZe5WT^#QzDh#5V#N6*i;;_277^$h?*I&A+Xw^^F_A@~FbKzQ6~hYe6qs(@gM*Ts@RtfmSL9%rq$pxlkzeD}=@kl=nQIAqZV)KemSlIW@SLF})DFZMr~w)>N_!BblLlDKC+#_yOge%w@3Z4z(r18ytj``qDWBtaINg}FyAa(A5=CPYVo$;h!~kp{)9}rmD~u74uB!N6$U9;$mEI5fe>0nQrG;dd91I$PU5ect-rgkdZiHRpT}K@}r0)urP1lh;l`gP^B(?AeXzE(Phm^D)1^H+r2D64b5T^_UD9Y~XVUpSt;BA-A$ft47h{>7ob&Pp9JsFd5LdYf43{cJ90U(v8r$8Rfh=H(M$Dwdr0LC<$9)vkGBN#JFIu53l1ehxV4mgm-5O64sp+`v$!-)Hwgbs`e31f>m%xJkrF__JYkW%$5rVn%^$sGvjYqRc`y(jmrp2)9Do7`>|vfKF<I!<i|XqdRp!#Hal_!D`f-^RR*xA`-nn=lUhjBSpO>DmIKmVKI4_$7KjY6M>GYJ79u_X+`r<Y<oBRA9t2GHqAk@6dg(5D?@sb0A7$7Qv_Md|@;F=CJv5AIYQ(WfGK`_8aa+ne=3Hr!qqhzwa=rBtkSrmt%Q;E@;Ur%w`pb@MjiI!oyx6esEB_Er5jtS{?)0vmi#!O)h<&Na84m(yUP!M@=7;)+ur!1Cygb`lSd7`H>v1x8R&gz=XP!AT3frR_RciIY5UgDAo+H80zOa7~coLn(VF?_7*Z3IS8aNicmge*>T8&;{yty96$~u34kIT67o2(>gXx9$#_s}0_NfYm`ldvnUIMGARxnz$548mi1uk`o)~mGqDJ5ycz6zX^vMZnaRvb7!~sZ|E&I#M7GhrFD7t%5mKuoR8|cUh6pIODJO{JKL=b$fkM`-tJj+xWVjUc1MHB0g{H{rW_<PI*Q?qyv&dU<vm_o&oFn>zKa0U>E()1qyFKHwGC`fc<5hb+nLyIJvMZ_C2c=Di;#!m7Ey|f-Q{B;F#UN{IQyogvwh9ywC3owMaNpVB-Wv>uWZPB5<Jp4Bq*-MvQieJ&kL852}pF5CH0V24odF%v&sYNKm?KrQ{amQ}mlgn@%H9EAoR2gX#oJ5Vnenqqg<8tT-#f8I;f~$rjX4eRVX8<l522|TMZl>5{P9dOfMyL2Ro&<@aO|`^F=oJF??XoY@##9kf5O=yfY#ChWn-V-H>}SfH4kSLz#eqaNdLoaUptYh7#0y2iNO7i5C)}eI2o)D$4iH>{8KJmT&{1%mV8H71O8-Dwf(QFFNE9v84Y`j`qefx3D9>{Z>vY$Ov@K4R)V6?2+&l-@w?#0lI0Gk;E<=knSli`Lw6F_+VY=FLV4^x=Vd0abz^W$z4QrC%0itC}kOb?L0*V$X0r(nFkDk!Yp!Bw5P`T|0hP6Kq0}Fouq?)dx;{>Nx6$c8y5|@EJGl{Un0vEu!RVbbcOHd+`Z#L*!oH>DD6}?aKVvaba0R#Qrlm?FS2WW#wT~J^;n8?W&`n%2h*Yjb+NC(>_Q9<KGb1P6v|Ea0IGf+ox4n%?%=`}n8`=1o4uJz-N_7^0MlG%xQkmwv#2!i$#P#^*t%s!a_8a7=tH*z9R8kx}D41U1pPT&}N8c`fD!pMQ5DBuX9uvmwZnAiw+s-A)D*$&rgg7RkrLx>^uEC?WlSYC%{zCe17!2QA|+dwx!)Ce5oCmlHmak)4^Lj<KqLHH!VV*I4%VDKaaTTHR0#1Q8QAQ<Hsskj`(QE(jyz*Gr$W&Shy-Dh6-ecCMuA&QX30g7>qX{cY}YgafpRI7;l?Db8Eo}hEDP%wmlc@D&W1<Zvzfgg3jPI6C2Kdb7dSEw`jBx*DWAcPe82mlaI6tNJ~<0$*zBfsB}8Q&*o(u}W(S;3<O7i$<K9YGhl;-C<=vR;~uRze`g(Vp4BLot8>g-Ljx1WEw>(zGsIm2gkfCI`S_D1^sxFa+8+2yO5*32p#53~%r>4sbw!CWux*e<_V(0HzqE;BgqH0KpKb5I_*B06`S25MUCn01Z`9A(TcdKo-U;1Otdz04(?jc@lkqAR6Nq0tzD+APQm^0*j&-5FEQ55r!QP2!j}g0HY`d2)j6j0ES2g2)S5>0EK7<1jPV_2*MBr2%{i{fRiu<YLIXd_Q48)jNu9ZBOwSLW<dzZg2E7@g#;o%%MgkXP#=r{5f_dSm=KTvAs><us2G%hFd-}<TExHvWDlVU(FB4MAQ}s;2NcF95Yz`AKsJUR02p+gA&WZDWZ(2Hfx{0F90L#{%t8>LBL*P^0}MleC<sIdEDA+HaOea?7Bv4cx=Q`PC4imC@wQ|~(Ta~DieU&aj$%M~h+~K_h-5%$jAe){jAnqJzI5{u^w~52EkH3u0gy0A0pp>pGN3_KWdz5Vh6ux`1_U>lYXpS7RZ!RhK=*JgLcnn}0^BzZHwYFUaDZ(fE)jT8NnT_KF$a+bQ3nu(aR&j$kp~Dzu?NvWq7RS-#UDfqi9kRWA6^jY7+`?F5MmHX5M%&R5M~fq6lj3p7-|q<7;FIH7;X?)7;u14T>dfgwE819`Gxj?kAVsZMWG52C&3EP;=>gJ90L{rMxqfsOyd!dgGMAo6OT!NMjVw8TqG_5IbdW$G~n0-WRS|-MWY;i0Cs?53%rp=7eE7uF9<k_Fo5s|wT5w&0pviOL4Z-D0fa%UL4Z-T0fcG1L2&Sh1K77AF$bZ0!=etbDaW667<m9e8ha3U9({mqSw;D*l0f>2gfslO3s+JSMj{}TeNIrA0Yq`2LBMIK0kM!44vIE_XoxomB#1bGU{5-EAb<d1AcVk!D2M=|F^nLxFpvPjHQQ}1?lpuH1P}xiKoHFE2NcZlBh=0EM=s3sBMi*+M-<KVLmbWa2cFFL14Ee7_biyyM;Msak0_ehCpfuT(BwWw>BU78{0NOx{E>x|{18T8Nk7pKfiTsNKzXho`r-tBFu^H&h~i27fYWJwG~9${=i_)2nV*N2h7A#*IeLVWCmzhxLoCkJ2N2HH0~AifdlpZ`LpV&u2NX=k!;vUB9Uq3G@Ps_VJN$rvNqLOXju)DkhbWku4=kFTN8@I2dOnVv;R$+VxK^*~??+Ay*Xrd#<%4Z-PCpK{;aPoT@bmf+jx+lZ1k>>WMHBK6hEwu^#*^|0kJIvzh7<D;CX?*Jz^2)uX{Wz6igtQWcKUmx_M~1foSFAHo|}hoRnC0o<p5V@5|b|@7|hW}8qLx}+)T@(HxHbs2cXSuJR^;Mldm}S>5bv!12BT=`(T3;_y9#y_+bzlPvRpSPUA-&Pvk>`VjplcQ;*O%S07n8TMuC{10P^C2an(|3m;i94-e5{HauW{J{%%oMm%t6P8`BvRy?3!UL1jVW<26_ZXB4v?6~Lg{5WLe^mkz41UN)1evR=YIE2lZ%@w+T&YZ;2mOij&PGaNlaB@A2zvJn3gvUH_k%npF&{PDQW{-0c!bCf=+L?9ah;!`_#Ix;zrt|I40;ki10Z*tCoQ<cGNp&<^5~kJTR0)_^NAo0PYCTSvu*r33i_`1D04LZ9%8mxjo<kVTp9h@GphE+hLk|`<i;hhB@(MQy=T72im~xLOm~_WzUK0?_xkDDsx(5T9cZY^J^B!nA_m1#5tsZ$ev5w)El0vfpOs{(oPOw8VPO%3PPO>A^O|wUkOteE7W&;WaJl76!v)pU8EUIpe`)W3YPqODWFq@m54|JHHhY*;d4<MSOM{t;>k1Uv{hp2wRp#I{y6(|Psmv~T`(FYDZr|(U4Rv#MTyndkJ%sxcJ+<qYW>^|V(#JzXmse1^!$@>6G)Avu!yO8wpKJGOO_hv3OPld_;$HNvr+Yc=?_d+o7^b6F6GcX_{O~L@JD8L}NNQ412gaiu#jyV<}=VJ>ni=zu5kHQNAPvQ%p0R|WZ9!D79KQzzC-<XT%14kkNoQ5JmTWLB(X^b5Rwui$8Ff|BmF@zx)U<?C7Ll8qmK@<Z*Q5ZwSNgM;Rz|0HLLBko41;#T(3kYa{w0>!s99W2b>@)^Hhfm3K`-%S0HmYiuRqY$Pn4g8bV$cOri$NT;LjsMOAP5Gb4UtB%4G4F^4G|5|4G44L4G|0R4H!cS8vspmHXsuUbch}j>A)<aVeB0M(=Na_0m{69Jt*=4cu432G7W(Y5%!S`2y&qekqWU42=l=Vk&Dp`7!<-8fJuyJKsx|Q6rvBtDNx#{Qb2Ufra*BY*MRX5*nnP4F|q;CD71m@pS?P8a0A9;bOXRycmwhjDLsCx2w(_=04RurKyd7PMHqIv5DcRbB96llupz`D02~A&U^qr102+oOAUx()h%`*EfWE6B$RK`JQIrA3W0(QJVVnWR8$vcB<kKiXFlJJ~uzj{kGawy#;Big`z~i(E*wVY?nE>xY_DqE0z=z1=$OmL`sTd*~vN0fxMo2`She!}3h>?IU6eNKyDrK+HJugZ)O8fvVIQIi~g-{G&0I?Vt?iY(4VXeeb7`G8=9JqlEC~^Z>NazMOndA@T&jkq~2<w72AX-Z=E)cc>SP-{?U=X+wX%xAE@EDB|X&8=y;SgE@U=Uk@VH8{e3?#Y&nS6Lf#AAE~1Y=H!K*F>T2*t4&kte|z*h8Z+fQ^S^AZwo13ct?w2Z^INbR+U4b_080@CLBp=nZU<!Z(0bj^9AL@cAR6E2fZuAPn3HERNhj_z=1gNff(*NDz+^aTJh&`gJ6<B6jUqYz499q*Vc<D=^v!J8wqzOJgyjg$H90V^%RoR*5KUD!@1h-0S5nViaeA;393;jP@eOaa=}p(7+68qD?Lont|XDn-N(MoPkgwBSbW@q!8FjJH8;Y1A-v5BcLd@1H&=61JE$K1LHN{buI5X1b9RgM0g-nKViD#sY?9bKa4WBggg@X9MW78$P>~@L_B1aKp+S?iKrI^+=ZP0HpHD^5Con87)72yLx>~^FbE~VAc!RaFbXE226}^|a1sKuI|>DqU^qsU02+prARJ$FA5?-6oIoP7a$E_v!ZZ@Vi8DzcON>Q{JPby`@J7EcGxEoJQNTM@5Y{LH*tg0L#sb)@+<?PkqJ_rAU=zr20W2uV1s=;qku+d1mxR(FQ^!YPQ2q%#h8tsF;^-|3enEJZWAf1hVTja+vc&Px7|TMyYkH(8ngtKMUh6OVy4tp6==EBE&(}W1G9Fa*0VH5JHAaviRAu@P#wYp2X(HTj_;AIE)kj7wKmrP2cq*S}kcJ|{AQJ^<V+nfz!xHuwkHInkhtV<!_a);a8%xF`(8s<EO&x5JQd5X#`UT^WGsuQQXQGM3&ftNm7(5e4%Te?U!b6Blgh7l8L}NaRfWnj%2z6DtBM3`<!}&qvvQ0$%r;arnLEubeVdM;iLEY*Aqq@};4z;Th4r*6pgUf*d;6@tr01-A3RU_>vlI9{B$g)%HaYdH_U5Oxw$%!lq%E5Su$^kS8%Rz9+kP%ssBm<)$PX?f2stm$|Y#Gpi5@uk_HD-O75Q0FQP$W^H5W+*GP=rCK5JW*m*}$TTvKS6ALI8$ALYQ`WGyoe?X&^9$6Garp6CoG`6h#_E6fwLbCj-|>MRQv)Rw&MG;b0+bh|xlThv7mPZ`c?ZO5i~z37ac6&*nt|XR%1YB?Kd3b4dIFOfen_u|A(iBx6bs41zEu0HZi0Jb_v9KNyA<;i=154G_#+!fJpRC!t8d!(x$;F$N?3|FwN-lN`x;-e0LNQY>w@r|;t<27`->0U!((5FOzUSx3**PIp(cjv4d@KhO(OB1Q3#Lo_XuG$oM~FHxjShL&7%tqA@V>;T}uaAsB>@0<B%P16w$(^^dC^JLeNm6`96Pg)AhMsmUK=z>H)T(Ez?D0vCP^?8^8Y|q0)P$zH661>DEOf%_7fC2K69B`YE1feJ+387I+lBGB~Nr+;Tk}TfMO2Pyq3IYf~7X*WC4iiAbBqj(4=}86+^OF$PCMa1f%usS1<Eza1T)iwM)H+fGu^gPJgdL(t7sOIb>Je(+rW08t%qPO(eR%8=i16cMmk`A!7g;=!T?9EGTgY%wx)1`Jd?AbV6NV7ODuP%F6a|4`m|kSiIKK$NU7Pk9Y0lb%YXHz5Tmzx{<QD_9C%>Gf;%FE`apXuI5#tGt7`U5&qzHcc5vJheBS3Ofk1P!<o3sp9*u;QM(vbq%lp~8lVkRxj(K0bmEM?MST_qC(MnWbn*3mHm_mrpTc5>pj9i<Zu^@L6g#my~J6hE`bQh+qdkv=E-!hZ)q80APGh-|l)Ss0c@IRb|ilRvISQI7N}x{fA_MIuQQ1&4|#1_{!K6b>a1S>SZRKj8|#tmz`!8hgkBVKQ<H#97D|2vt)Q5{sq)DA*99p=dvdg+j#?1;v6X7OM496wJz{Scq0jQ4lMZ0w6#uMZ=I(iiK8Uk^sBC6}+mVx<H$~Ed`6KD1xi4g5d<1f*N5Jg#)@OaD0FXNp_S#=|~WdWmq)cRbc@HEW)A*t_BMrh=^vf#@D0ET(Ht>Q7|LdVgXvMMIo$Mi-j1i7KH&)EdWF*wP*q@)B?y>r$tksOp65ql@<j=A}t7*=)=JQ6lk;{tTO~Tk}CkphcWb?+5!&-gjqDu*JZJIAj_iQNR`C`!7dO5M4LYVu)sGY|8_w#DG8z+u@pE+)@annN-3a4Ae5q!NGHWYZEBK6!o(yn`$9PrHTz;U696p{s`LTwmx+~3EYJ}$QD8^M#KKiBkH(oy9smIfBnpKDNG#AU*ELX;_&^|3VxUN;1c0$jiH5r>C4gWQM>G})jsTd|8__r@H)4TMZA2ll*ocKTF@rGvr+;}sVnoBB!UzC50wWsj>5D*$IR?eT!S*bG#Ofj%?23z6g3%UHP#`U0K(4Y#3-yFW0N&FT(G)^f#L^s95yf#uMF1XYifFhaDPrMU1Pcg=7&wvxX-SS6h=s1<D$vmau_!17qM%p_#6qDEh=O7r5DWEWKop)(0kKwrD*~bn178CKQgSqbAO#Q$^8`Q?n$Z7%BrX48&{q8ez>M&QhEZcal>RUV&xQn=Lr4q|oI-+t?vu*NQQFl9QD9FV1QGB=i^V}K&}xGy9FzvJFh1t!#1jbivQ8ic8%9t|#DJibNDISCA`n<%ROLf})`*57sSyC(y1%-me$?uWC>WF(u`qNliH17KBmfRYNfa1rk^rEVB+)3VNCH4mkVFGTR!C*`cv|odehub85eu;LBP|4~j{p!9AJIUpJ%YfvCt~Fh2z0sv)*S&rAUmRwNOi<Q;k;=yM{G69@X#<PzXQO5(ul$$p%DO7sTu}m5;XwG5hGDhPm2Wjp|BK*c0{>KB$iORRyWom0YE&kKot@T0wN>|hBQblux2aRhfux-bb0}$66Nl~LM0YzbxITv%9L0)6H+NrekMnx1b}Pw%|M9~2)e*e5DS!8Ak-&ONGwkRpmKn#5L6ZUp00E3;X3yrMp#6HfUbyz*_;rKgBc+J2r@7<66Ie&D3B`AP^461p-_25L9y_Ng}S;U3hv8}Snpo$`HUP55dgI+r5XtZN-Yq{hbX9{9%8^YT|yyYvIKx}GYF0z59Qx3XqEQ(0NIl|BM=;v7_n5KFrr9EV8j5izDNso<wXEk<vbW*>Dz@+QAEKqavn!|A{vS0L@X4li6|%*69G`GC8Ci~O2h(T8iIzRBm{`PfG8t6VgXQdM4_<ch=p3k5e0;TBLL>;jcBkZH)1GIZKOpzVj~s_v_=#XNsU+_R2or8EHr|lHM%pL5&%5aNIXP&svYeR;C=ViK(rg45(5E5qXnYzKnlddkgSJ7I;tMPd2dxZwC5g*bO5)#jiVdaJ&dA5s4M58@xGdeB>^!H1xH#Q5SVWq7%^cY#Se=lZ_Px^4baBR0SwE6D5$FnV&SeRh$8r!Ab?_ZJ~SH2d_W*LT*G3q(uaj(p$`Rjbv`T{$b2ZQr}6>7K;%QCk;VsvRu0aePNBd@3q$%I76;@#6b`9-0ARL3C|BCUB9XF(f;++<7R*ilT~F;>fCNz<-B#r;NlcS)OnuT8c(5IM09O0MI&;rUmOBI4JEqJ91ECHDrF1$B-jV5ODV|D)g#(ceg+&@27HB0p6pm2nFlZ#u(c&F_4h!WAvwG!VO_>CX*^#f`<XIfqX;E?`^#DgMA1Q<%yrj4&NNlN2oS0&6o2uIN_zZdOu^)-5=zb1557mN-z{!Si11bpD)&%(?UXFP-Vou?u!;>#st4h6QOO(D(zHn`;f-R)hA&Ka&qmtrE7ligeSn3^99Ap}c-?D(wPcdLL-;!`ZpW>0v=Gv#y2DqKR2Ljv_M-OL~Ax5+gyc$aY-V7%cz7^N7=+RLaJ3coFF_tiX8)U?gy*GFI?7a@G3T^|miEop573l_e6YLIsN#vI(KBU#2-=PUhc;BI{iQc;L<oFYvU!#sgyWb>=Pm|m>Gz>^OI!vN%<P|Vr@HNEp$4DGqC3#xM0g$Ya1I;iYRLB8QRFY-a(SQY)&?E~)IROm?I!T@lc>)@YdeW?_-npEr?ih(cloO1$FwjY|aL5xdK}DEtqn3aP1D7-lMI|BA2~3h~8v_JP7zU(S>mFaGn)LysuA>uO)5SN@LBwrK!}FMp-{E=8iR;mGAho?4&V_DxEqd$dQOCfM@t*H=s#~%sylAoJ2w1W}V}xXx;0z#v&<xq(FO!}aIQSy2&SVycw@yl<!)G_6x5Pm5OrT_5$0wq@N6|%|W<?e82cQZ6Dbb-VdM!qLD=6GVvTPg)uwW>OW;La@5g<*KhF38lf&&&YD2UU=>%rK&-#~=p@N`T5*8*chG-u}$Iy#DtDFFfqE75B-6GMTkG!RCiSvF1rX)shm@|=N&ced`u%2~!g4rjq~w=D~Ez~)!LLc3o{9^7^ch<M*A#dN|amg_}O$VIORA~0vk+m>}Kc(rdHu6M0_p5j<nvgJT;GRbjW#()aF#vLt`r%oS!C`!V3>uClQ=xip9y4IlzOgZgSrA<KXGKIFE^_o(gGD~~f8){kDAxiS{)cfoow`F0&BsnXJl~Mcy)`_eDsTw3(IIVi_^md|4!#wME0yI?^HgKTV23R@RaYHimTKI1qo+=EpO15z=Dp?d{0RM>PAQuVED(i-=dSLGzWXsA(ZNiJ*diuCyp`bSxSiap|K;pAl$(RC0TP8WHtP<&Ib36yzvqkT#`rm(GN`pL;yKhN{vM9(v(xH}h(-a4pIsxC3Yz{t+$JzLh=O*M+d^a`U@^yB8Z7e8~&leS$LzG29M(bPJHtQ{>wT>lO9^|$kz5eDc_r#Wmxn@TJ;DJpABnNrl08e_~x}OY4__suq^H2U_{=DAxHY(4@5~qtW2ZS*!0mU##mhxKwit$^}_<WtYgnZrcrnRR75R9jT#A8nfpj8$2IFes!>t_JpsP;3EXqAr+;3g%V#OvgAK(P7gBqM*1m8J8<4pm{8WjzIe1w92M3yMJk9?r9-nMM^7@<7%#Ilfu_L@>HR0Y#F9Eq}mtEq{7U&1?QIZ%9?8VID9_01w$BBu}T%0+P+5r5GvOBwpV=QiWYC?*%~pIhrHnAzN=8WU10H52e-urjuPub1B~dY=cg{CEL;(aDZ+_;3$T1Bv=M;B#;b{=nF_F*O%mhBwfHmdAj84!b!fhTtEMo<Y)ee2wfN?2PdWiqMMsavQ6?SAcFi;io>mK=L@{Ub{$`zwYLES*xMurWM~2w67iyW{1v4xOO}N>J7*d&S(y}CL~HocWwr9&u?X5kx~7xA^NG7IhV>#q67(XFJmVAqEZ`I%IasU<5RF<_)y0O{oREwYI!P`!f_mB?0jRt<vJMG~nQv0>8^5<nJHK$p6#<EkD}rQOO)S8KNtP7L<U3jpNO=q}JX;02JV;LVp31lfoVKjPf{^*+Fi!v)5wbE`HrK4afF>1SLs2S{)e2Ez5)h{%IqnS}cix>!Ty!Y9G;G({OhsVXz+^?*8rrzFP?znsTe*|y16dSgSof5rK=%~M(P@u>Vly8}hU?G*Oy8kJwxAqZfM^_AB;Go-00la<NJ~;>Spgf8<(n=%$h(9jlzK@sH~y*>=~{(YM&AnafWQ^aR7szZW%52rMwWRW@1wRX%u(r_?tPi!4(2JJNmd?Fm3HtpO5XsoHb&rp=5VtxE%S{(I*BaP$W(<}C|2HA^QbNB;B0o{W?Ysk?cfz2r|86kj95t0#U0EGhojxOBpM{k0t(8PrM)%U4GcXs)(uQ^g!SSMI*)W|kO$m|mWDLENES$!1vHc~8}=npexwc#OrixeoJUJDpZ99E&0OO1NS1bbt-OAJq6#}$Mg$A8+QJUsQ{~x|Cv91Whph0wOO&5WvbKcLi?U=xEaJyd$}G*xYnPLE^m&}R3Rq6|D#^700ziZT0-9y?o*)YdKGCc;fxPDrIwz_s>K=WnUF>~1C%d@wy8+p+mh?mwhFLZj7O-GCEX~R`e=_V3=6^CgbgA4R8O;A<2Nwoi01*dWNTx}F1vHQaOL9bfrIlWA9}TPt^Q~4DphB@K(#PE9$U49HjxG)IF7mi!wY%VYs!Ka~CQJlrAWTHF%2Rix_OvYvb4(sC;Iw5yj*SUf&UG=N%c4Bzt51id3MK2kSj^Gb%923&)c^CLn5u=9)t1Rvee_gjhXnZ`gVXR;**<(X=A+wy5ubh9@v?k%Lnz00pO$niK{p^G348HWguw9l-}~^CuV2#+51;MDQa*n}J32Yui>H16hA0a5VnTTs!&dq*)qX92LB+P93ioP3Bs5BU&iGJGJEBV3bJCZ(Uu!be5nqlf+lz1G4Tjzp?Zb8=2)YFjKiI1ko6l!jXp8n^+q^tWZ_D=KOASLvJ`x3cF-Z@+X~xgZ+oR1^{{h`hs{pary;y|@LzX4`aovv4`m6Wif^$R+Tb1p_$9{9ug!P*5)r#?-n+9abUR*8DV5p*CA12Jw(`1ukw-<j`VeW3PcWpiShAB(-;sTGpVXLzJ_&{aBHlPmQ*rx^KdDm>|ci)dG6a6YoZp-%LTMxeFw`KeAt%qB)TmSZcT;%Dt4VdD+)+@s6j20`RV84}$NVlu-B1IPM#V$6d#Y*nq=(YK_s3BRqPdmVutI5ifyANA<Lyad?^MxPuPvK_py;?HrIi?v|vKQBSNDa9y+H0lP`iji@?%~t@)`!B+(-Q|5)H}RB6cy0}S+P$`YL_&61&>wPK74cfxh8`xl6&!y(y(d7l<w6=Ym9}uqq5cZX$e?SnyqXopDnmMar@LlR-kv{QNZjKlHqKdP$X~PgwM0b^g$j}DI<B|jRdL*wOZM_*#cy1PV&5J!polbc}^m{CVH9h9@9;QS4=+_o?z}g(yjyVB$q3WmtF4jWH48*>p?aSY(fI$>K<k0kgesLB&*!le6KAGvtZt`;^4$(k6{8EfC3^LG{>q-Ko(S(AbHi9IX(vPPR@XkFUiBHrHTgq2r+*u10uK3?sh$ti1yQNa}1+LcE797M>};P+1ab>Gu`}6NcQ!WeLi`~o!4sfDE+$(a!?*6;yL@632t3TKZH*;6#=GrvGhBU-owtjti@Tq0kWv-X0xi&yMZC|hAIxQ;w;sN??Tq0Dh{#q9!A8myBH}(u}QPa=d{HkmO2j{QAAk)52hSQL30kl0@gL6p?z;Y4`#$c9?pp)cxbmAVmkZf2(Gr|5lt2b8EW{$3^V@u43UlI5=1Uqa3rzzJQ_z-ad7-8tD1kG>&zd3cn$wP*TFZoY;ztENoPIyXlq460?Y^_IOvQ?#B+|B^tr<NGJE?VRhVEvrkP--V3miMM`(rSGl54H@=yjd!747ir+>e=2tId|U4TY!oL@kUs3I1r_S~ZZm7CIb=RL{W5uETCYGXcl@C8vHdep9{0Xsa-6Z1;fjM7f<9_5)T4zg;W5gZ%jrcw_t3qy>2<@N7p`6}462lL)8V`bGVeBP%;Mf6aU-(?qdzHC;SzS9o$PpJx!Ebn8L_G`Ym;J=Wc>bQ~RDiPRw5YXLLRX1tYCL?&woT$3)7C_(fT0kAlZ$Tc=dCo_7mwp#igt)uyrl{H^bU@Ul0T$S+<}kr#wJ=+T;DxyKiaBrX1XW4?c~NF;W7+Lt#j-2@;k!S+`qoFU|M!=!e)?l63vTrhU6z(#!4xaO;^Fhtp1TyqT#kq~-j*V_9T*zJd@OL{^4yRZ=K5QqT>dtz)%S{-kJ|FkGXkO*-jhPY7#_F%{v4A22C1j3L@^u&6vpsaR;t2bLAeT#1w<zt8WNuHcvf`6p+VsZuXh@yd%u5T5qytnJrfQOIwxFKRu)Pw50h@S<s`?`zQ$BS0^4svM;ctJP0)8arz`%(Gvb}!Q57^x_{0g0EG8Mi|A0Bj1>v)-Q`@D%)O3#r_MJOCwD;WQom(FOro9c_0Nz(!Y^9dzWnQ24F8L1-W5c5s6FuXY=$XU>+PWafI_1too3uHH08;1J#b7x4>}j?srNx-DO^+o~zqNhsy!OUZVKfS7{|!^)bI<d2u_*xMQ*0}>Z=;*5qCVq@PdDeRW(1YblLfb+*}9i%Em_runjWGfD=3SY?RFuVo7byZe#tf^w}^9g##T$v%mWLH-g+W&2ahH2;4Vjgf@nF;SR>~*YksT74s{K*zVTzc=oMRT^$+`lNl)yh<^N9ei@Z|vf_|nK(L)Z41S~q1u;@s`{8kt9K{}aC7vmv$F>#Sn*D{+7`&l{}w$2itWo+lb-3x%u9q`zPy0WVUZfMi&``IbQoK44LHp!O#3CS|rzlgL<#-nVQvhji>i4(dyFH!*HYI&nRaIXn*rq{tU10mk}bTnj1I-k>*a9ONb@EUgZN?M%L!tTH}^eoWOG9G1vWZX|s|B%TQj*|+1eBit{{ng2$ced2a;kTD9=cE1%;)`m#VpQ)-nmX$ZAhgj_H^OD{V8O=Os6W0QJ08pigFcIsJ+OTC=0jGVz+(#(<Cdz@ntUboNab>`r^OEx({YDlMt|AQ#*^6~0R)wnMZi@O*B^uJfmsN1qPKH$kc7)w%|Po|gw}ii71D0}cTk%iI(E*$h4Ex6D58AYy)s*_+DN)#$_jaG_~UHJv1e;zfw@hfWwvd=SziZPs7qeMliC7CU_ehOR$Tyr?FwE2;nE!;l{E(T=PQOX#?T&pf~n;P5X)*0V8&S~_Exns5hTfSHT6(KQ#{DBc^1#6kR*NO+tAcEXQN3xoF{O65NDx@k)Wd9rvC)Ow>}$XY_=SX7#v~;y_D@DzS=IR=8Fsd0S~6VGZAistm%J@?#eQsGwcK4uunmz%kg43T#hGjk{V73<Onu4A{!gQ4^HbyB7_MY_h2+pGaem`A5jBkzc&J~G5On*!C<)@4VGxu;)S<);qCc?V9d`iN`RfeeL)SKo9t8!uyDB(GkIPrHJq?y4Q(6E;HAi<aX8KZa3cwP!Yy(sA|`mWY8eN&bqz@sOV6J0eDxdwKii0aM8fqIc~XA(jVzb_{%pp^@PoRMHY=*<GEttDaOrttxnw!@w8e-Tmwc+v>K^Z7{8eW)oPloef%UMhkKW<{-Z%K<SSSC9TKeidTFo_r93Dz1Ljj~ng(A^8>a#$!!^ia!ZrSlCpP?^SQlgu-iuiCB@noFMr)&;+-0b9Y%D7LBaC`v^Qt*tiQ=x6^_zLT@Rffj+8>)oBHXHN>G~|2+%!RQ~uDaM=W}-*ZrovdrSQ*GQt*!GkUGe9+V#usQ%^gb&x6&B7dO*gE{v5Q48M0>dH*r(ru4{MAflYa>m2{)Ub(u+y@wLfW`+j*}^#%-VfN|)7%DX(tf@2A6p09d0!Wy{tx*sXv-WOi2g>xg++{yYtcsRNnneO?vrhnwyn(q0wrhnwynsV!(x11J9BNl$F++BO&M}ly0WEp$kf{e&rcl|Otx9`R8-PNZ54_$4#Z&#cCv0ZJ}gAcsB@mT~P_1^7^mvnv00=0LW@?l@wrhLwOwmIMb1<v<>fueQsR!~E_5WK2Pq$CB*9e$B;8F%C9)enAo_4%Jr%j15QEQc|hA`b+Mcae~Vp{75E4BJDKuHm4{%tNXo0-a7+Jf96lb7W=39Sl~Vp|)#k-d(V4$|i$!GDWSnM?n+#G?`CF*)W;H^>^!R33_2Xw+o4^YI-3k7Jvuc3qZCU%|?TGz~CDd@sp4rE*Bqsa(>qE1)lhaL$j#^h&D)u)3`sM#Zw1=l+$m3|4dwF+z|E`Lt4K)ydsKorK4mRMnnnY+C4yt3f&?P)s4i&Yw-gcOvV3(Q|Q!^4MlMgM`!eMxcwzr>Hg5&5F_8DOBKX61YJhqMVb-<%L2j$#m&S?JWd7^jJClq+;EZZ65Op+357K>Z3YW8+9)jgCc|hMtBA8rw&ZWV$48);Rhc;L9kZJ%x^cmHcNbZ-Z{4`iD9Wms4W{vQG#xD#UK{x)Sv4tX7!K$2crji~7n47R)t|;$!vAK-6<Ub>6U4_d8nEd&O-9gV5f?j{(t}M~nYQ1nRylN<9?I`0(i?!NSI~Z8>wI<Y^NvMnh*S0WpPBGuHk;FurP!I@LZY`6=97^IeS&T<OC2A#E~3ym?&b1t3Rhfiybn$k20u6(snu{8qIIyF&93Koybk47r8~68D{jPr6MTt!+Bi4BJI<XZa1%`>qD{QN*L7YxELjtsG$v^PyM4#=#bC5xGc>N#V|v1%-<phvu}!+l5K0t~-g~y*vix-8J{`dz9rCPnjP{$X4A|^^_1zOGJhAMy^=^wVsg7>($^&7Ro1{L>hhcS1!|`<d{HGaTyzpr|#UX<ZN^+KE<tpQyy+lz%UJBD$oLIxGpRoCKk~x9K)27UOr!3>&FEys{IcT<+^SK+-wp*5yVU;Epa~)rNiXEY1bt!`kFv`-z2gj<Ia0-rCKU<{z{sKRZf<N>uH1UaaR~8rTUWT67R*tBkG7{U%Nqc`WOVVUE9Ky#V+a)6;ZCZj#vxO;D;755)@NI~t6kkoF8Skbkqw&J0o?q}^Q~DChmoEOi%vkBPq|lL8qc~6=cJX%=_?{EtF5F~m_g-u%F^{nMIGGPeqXBww8*WQ9@&Xc+J&gP0WHe8w<8hh>xY@f*XoZP4N4lej)5UT&Nao`JKlH;%u`P@389PNEsVyYFgCw2C<N2UJM2u!rm%EA{Sd*gJ;_<94ppcjDK&DCvY*|Q6rc8#zWH)rV5^<yu2ZtuB6dMZJMUGibM$Rc^Q?pesd%l$o;vOqF<OnreOcsO5c%DrVd{^<d+6>-k-2ap4;c^+BF#4IayTW_wzggPjj~azOW%(zgn;P)R=s``64t&bYMKrKMIToOl;*_hMJG0*ug`t@pkKRZ8x~V|2kg0`T;z<5Y;mY$~#UEF;M(FZ92tLm@4pav3NxTyfIAS$@5pDiHON*@>d0?Wyp|(W_Hv}k4Bb@Z_bUAMCxx@33D3rr8$yjEIYj7UfLW;3!Di^Pci0Ek1RK<J6c|*V>khq0MylgO;O&3W#CRk$2PnpMA)QfJd`RvC(kn4JSnlmS6bfiis>}kF(5cE`tVv<m`L&6}<<_HH@$}}RhJeT_-q9=@8ohSV{8;<)^WSt)6Rnp_L?-8FGH)-fzvl*KX;$%EUA4`5wlnH6l052URfKrNs47MZjC$-F5F4<@?oS?U;bsT8NQCc$e*@!<WR4a<tGaK#<zO9JluDgRH7Kpy3WwSvqL;g(}w>#{#I4XCvuOhujxnaO6=i9wVqbI7AcvWaXyA>GFvh);>CAZ=gwJ?ka@n|%RXCwHyZ`tWRsxNc;nP;;pTlU!q+8EcY3+8dsXXCivPxt2xrt@qu9VRG*e;sErn++4zPhxme=lt{EL~qsNwAF}Dc=GmmQC&oF@tm?wGc{76)q);AC_G<{!S(np`8V<G`or;%&Bg=x>~3xIB+9mVRnU%`vVha%t+J?SRL$*jXWiLm^6Jb-GLs=5E#qM_i+$EbL3e=GN7<{`3XSTwD*hXsM_%3YM2yB4=y94dqQ6Xr*<><aX2U%RVxiowhI++Ptc^rg5uVv^nZoF%K~siDe>j_r*fd7{ZYQ*tE9#?PqR;Yn;IniE(KVbGS5OSyCFLjvejCU!JIK6rR~)y63U^?|u@w2WTfTzi?MWL=icX6FMU7h6L^lBH;Hd<V&FORMEY%)T=cIwHbG|MS2XS)Rdm?-yGzR&i1FsTpi^{0$rKgM8crneA5$wE6{?&?$4I7DUv*Bh!f<|7Iw|-;8!o0XZ!D~f1EXZ)R;_&GbyO|a1s0cWk1N)0G+uvM7wE=boVLI9pL@_T}S?1IaKT{P{xFwyYX_la`=5|)rd`bUaI2VrBb6ZCIr$QYs4=q`jE|5&-0!IaEAUr3~!Im~1-k?jE{_bQdCH-vLPf?C2C&W@0p8kPMxW<b3UA~6oueK78rEq>vK%$2d!r!lk1Y5)J)szt<<7S7E>#U6Kr3GnP4q1P~7E^{sG?4-+l@oIQ;Uu)vVKSI4CyV)P0@K}ZH>)-uJmPQdY?IZI+(=G-F5ITwurfz%Rpg^j(U5y5qKDkcB%4oXY0`(D{yQQ8mrPP)v&C%MXK;mbN-igPsYt=f(j977M8RYs#aJOIna4CulX-tI7-a}bXD6kzWI7!7hbh8t$)CnoNnM`U0-Kz%%_+Cz*7-(%uYi_q(yZ(q^8W}2#%+iqdfZ^PnDd)SpsRt`H6rnu@EOgs<sh5R;?##n2|Aeu4<5Pn`1aOC#d4Trb|){nN%kH!l8?u;<szPqQ8MJ66<ZhFw50ka*mz{oft@Gw1)H$RV7@?|b5+FL1U=5UQF)!+xm=E?*>E_Y;j1gkUG!&-$m+X>pABZ*6rS;q81joWI;8hx2qCf*ty}M?k^pweYCNGx{Fade!h%2QF`J_|!{25df#c)xPwdvcq+O}@;#I*vCX{z~XSX(6cn)>7-^v*p8}0^{W5SUnucOD!93c&}(i-P6nl|ogT=dox1w7EY=Ld&H{0TBv$ojKsHkr+xhIV{?Q3oz&w{2p+es>&Pl6CM%RE6AJGqxO#`hz~Q<L<I|^OB4Qj7O8@e6g6u3j|*+$?zr1M#IT4aj{X+)WXO5$w+K);`2hl;d)wZ-YXDyot-iA37CC%1`0OZIjP-)$#^<V7t_7qXRJgnySwsl0++E>eb%cA2BWEWWodL$kb|o|<pp;-=a3hl^O>gID~2+dCGF4Jn&@d6;#L`d+%lfCbIB*5ieMLIi57Kt+X4zHRKnRRS@AJ8L5#MdlG`J0%IYc<b>gkmB8(}f7vW>f@Ndh?PezZpJzM8By>I5MsC(76#5U92qK-~vVMSB26-JXLyG+O*d-?b>7e9JfM#pB`rqlc-w_Fh6GI~N;8&$*YO*hJZw~-mpGEz>p-mJwDb<XsA7nBklwckD#?u|<;1**xa`rr`O`_1I23*QTjo5R6ink38VVv6DPdNSw5RP<HARTpv(yTcRWWI7bH$OMiI_s$vbQqd{BG+K_*Y`V-AvjwJ*+hq9q;WTT7O(0s7wlNWkW5mHU90-Fs$TUYwhkI=SWj;^25t~lua0w*n{L;j!u^akc&3YXEL~x0oj{CD=G91ouAh&}tT}}t_V!2oh34HX{1IEqrPed{xPd(eUSo73buVN`qBe*9{^Vrajtg6e#F`4h#LSi<Eo62dsS&`qCl>fZQvrB~5WkldR8E3O$8l#Cde^i`j;_NS(?Lc}*vu)36DCyr3S*6_YD98=VRVDsEfCo0vjRuneo6qnbnE-Y=U(TnCS%TJIZ;OmL(ndYsWc)=r8*Ja^g?#FxH`bmvn<5vs6u|2uV&hProUib}^mbD<BGrKm_EkyYK+g;EF4=s-zxWy2RQMnM1LbyN>5d4O-Dl*|SOlKSJZtmTS0e3&A#?A(Dmpk8&MSITxTC9VHc6g_Qy5oSQL{3w5MCCM;LFs>&cDx#4zTC|?RyiuTPn7~dog95l(!057-G=vtwiL}+x2u`l(rk0qJY_&E#q0AEiz>3-7m=LXvK@&)v$numciU0sQey$Uz7&BFgGTgdyoYO5Azj?7PsB*e1a6xH3?Uo$5g$yzxp`1p?ckOkUe_uIiI%jgst4{gX6Y1l%h6DWB&j8!v)@LdrcP7x&>^-*=c1imQve7EIpl_uo86e$e^M}8bvw-`4^YA4@Sxo>0{7Ma}v-#r-Qo&LGH0V?@4z(+Fna`f^~0*Q3W5t$oX8%XU*E}l*h6()Gei!oH)B`+((=;Y0BLvquaXrlhU>?xNTq2U)~yt7aZR?v7Yg$%|jI)PCAQL9A~>O@MhzC4{jVky!zcY{_wfay?p;?FJFA`<%?gweDObDzW5#gN5I>{mt7@Z(H!TSJOGxbuJr6_V}Ma5Oq5q$OqU|ds3~zg9?r+{7_Jc4xs2_I%^}-xfBQ_6A)jx@NWLyoWK$f=zlq6zGU^ZKGd5hh;Ls{*U92(@?&W>%9Dn4h;^1amLs8c~D+Fk0>*%&DtY}9c!j^K^2c31fE*xLaaa#~V0!c1Ji0*Bo`|Og=_233KkS;PjULGOkBJ5h4vvI%AX2=15%vXK+mI*grP~u`OF{`Ynf~}Rumx^mrQI4cn37RpF+X5=tYB)>>lL_*pb9A0W6%=&C8%u_45-;NvC5t~`d<f>(Bs@^pc>gBcQtI~;Zc8Bknw^E5$kV|j?N8?!#>Y%ZQP9zsO@@}W4>DGh`}~d8umN610VmU#W$A1-PbUe&Kd;+#pXkXM+niUY`GxGN%svM)BR&yfx^#Cc9F4u!(Fj`Q)zTMw&^jVd0*=VhXq2$Qd@zGwR-0{4twH<!{%kUg`vde-0v)ZO$|aS&FZD`1+9O)UWK;CO*_)bDL_*_|%!XjeV6n&sXlmzpKH;1OuBs5*w-H+WP2BV-oes0<Y>eI-w~gK_$Q3=mivFA}d4EHAG9a)KE4j0xI7d*vj=L+$DDkCpzHDH8$-Y6-7-<&WkcEWv2ae_sN%zo7L_AuxL3!YT`3o^QD1xT~;x;y{;xip2Y*=*CY_|nDnGJ=?#e6=S_Yo!Q)%*^lz-SmxvvIndr3^+}#MZt@j;}Cdmt;@-Y%rRjuKrNS5_a>n*tublIl8<r@Q%ipq$nR8@mfHHa>A*W_#=Qhfe+>16z&X14ITz2t#;08t+UJ{C<~382Grpb*>k?OKpSAx5fs(IEm75w2AI^T?HN&Lt<J(Wd;vgyXhzspg-#Kvt&xtjC!xqHpA%V{^DnBtK;*VGdU8QJRi?>s#4<D$ZN>JW0i~Q$=B@tOW#*>0w1@5<z_WLqB>#+C@8bblB8oH}ZvSs-VVjbh5jFaWwuIU#F&j>2@c^YfhvCcFV42RxlR>r@d?S275Xp!7fL7JGKb{OH^JR?Se4KBMBI-8Pj$BC4Mbz$-CXV6f_^1%d71TH^MxMMt&@$kc(ueV4a9c#7kyDi0d1P-)2ea{VxWp^uNBrxq3(^{>_{C)iTQV~BGGDic`eN0i_C()=+~qT#$J4<u8N*b(Z3jUg8thr_`rP1P#t3J&XaDrzpo$u3>!VwpgYIO(zsq#KK)WkAS)>A8yF47G*|0y%l9W;8XVN>$hduu11s{)l(L39yE}}_rttA35306sbq>BjuUxR(R9D2duRrI8x-MZUqmz)*Ck(#eoXwH2kYgR?;)Oex+lqa@78_nYR6yC6mvW9jo4d;{PARP_SBIQvRBbl;nFrJRk^!bP$`b&m3u01Bbl%+@$bS=}zyijBS(BfF5ellQ-Iod{6k_Ojom@MMKcr>4&#xM1bAkx-aCjDf_+sCa(6=^h<S(0r<@5NbKk6|(47hDX6<5_=#)~RKt(tOYIEt$T&7)|;6LK*{)McsL^&dEy?Jr-Y8TS8$gnJkRax{Si}VVqB~n`RxO&ic5mh#rvkXj$No;&DNL4C5iUFh=Qo$Piel2@NUp3#z0AjbZV^VS6WJf2>%(D)`E`L3yDkvQ+LuC57SmXwE;-9nyuPEk(6su5Ok~UwiIE7E`Rex6Bc~&Fj6Lha@nnj8$SU2p>7}6q#Hns^;LXsv_*DLAIEuqY)ZOPO_xnFF=Yqkv|9yN4FGsGCDSp28($-AI^}+^CZhsawqa&xtz}yX*Pjhj7|(7W&X0d$8DjsLEBnRvRcI7MJcJt#_ig4HsDJr^efLJw%ulA5}OG1YnNM3%--n7o*VaX^p>dn1l<CDWY5VrGM}?#yj-A>T419_WU9$5c&f`YB>r_0@QjS1<tYXI=yeybDr?std?E@%?%+ihk4F7vjO6-4dm_{EV3I5|hVscy&UO)B1XpA)AB^KAo5p;Mhm8Dr^ngyiTMlMI)nbV{c6FXzk`wB*Kc0`+Jei~Gx&N4YGOGslvsFWW{YY<;)R>e<B`NU%{uXxn-<}X;IHzLPPlxe>jnk1wii4yvW0PsWpQJFIxw?kL&4+ZE%@fAFUkV7{R7E=KqtL*~!=q9E>TiB@^_ySu1>MW{fAaFhH(tK~Tj`hoDcQoZmM$;Y1}_Wc{8h#IIXBoUw1Pdcg#?3}py${YInhNFT5J|r^|IwMOYnPYYoc4KhT2%d$G~hbM6SS-tx&Qcf2k;)A1F$)-Gx~5B*V!JnzKS2HYGpN$#OB7E@Lzy)l8<oiX-~SxJ6ZGm#j?jdicZ^Qt3f5*W1nGI?=@$%_+)MSld}8x4N^_201TI0N~)JMNmy~lY{j(e4IAN4x;TjClV07^#CKtF}vBsO^G^`Dj`<Pi$#ALGrnj=aOn~wN1fAV1rzd4F8SwFP^;VOl21!cKh;IlE}#B_f2gw*E^MpIfJ0l9qqo!+5aR}4k;dtAip0^iK0qYW;>hM(1pxE|N<)A!rTCL-kSxd(a_LrMnVct#+;ur-314)GxWV;UZl%{nfpD^bKyq6}dQE!+_<Y5|MF-%VSdzJ^S+YXC`iUu{a-P#cJe~JPaLldG<ZfAcB2YvNC;3XYC_ZXVLyZn1d_pGfMQp;Y>VCXLcPTfo1bj7heqJNb_LH`NLW&%Xy4WJ{T1Ke0q@yo?uR%K~p5%coFYwGOjip5i_*cKFgbK3SC6<*1mM?#T0MT6qAX~aXLDVO00fDUKA`bnEE+VG)bjkWGT}<Jc=be~x4v(h&(PWw=(<xGUPWe)FC4IRaTZe^{6JF6fQnFfaASRd>y(D*bg+A@w%mW)kFIbruP1P%sq}i(Nt$^6pMh`(P(MBGZ&VI3{c}(u$jA#8>952!8Mqs12>a#2=_?^{fB2&Lf&Z|$5Kea{7Er}^l^9`Qep31Ty7=404?6yIAO;5SKPYv1^#V!+zn)NozoO$7?uA*q@`IRK1S8P`3w#w+CC?T*A^`wc(DGmnBpY>X?|A@BQFB$f%JY%#=h2v`H43lTNh(OC!13u5^o2rl=3s&{=wY$K2*21Dk92Wg)bZ;G6aLE%awCpQvK$L5l*C4N0_INMsWxK3e3Wp1RcWoOFmyu9&zr`^Jw>5~;k4p>mbmiaFPSR;QUL+H==zB&d7tM#$`J6BHC(xegnra4%eSz~mfx|vZTIzx(@pw6(C3B>z&_&o4r*O>rwD^-kiOF50U)g^lmYCxM4=|Z0>7+j%qcqk}w=vehu_|$&n+8M9ftU93{eOJ<;;*<_B<-UYFW>+9%lCit*6Y9h;N^?2Uj68Qe4<k*0}VAVU;O3E_rJ&4vW=g}RH(mv`Qm@ce|)LS{2KS2hW_g1`~Up%{U6D;{{7|q-{-Ww>^NiuzI^eO_HJIj_~Og=e<5yB@V@!#^WS~*&)<3dgP-l$B<dxc|MJB@%SQh~aNhs*Uaf!(Hs@CVmu%%{FJJuN<%^$4{%>VI8#k6p{_mGBe$EU3=-(LrfBFsHH2egv{^|3tUi|XaH@_xY;qOcQ(wF5w_IqFHpr4Hf<9H6&5?3Gm=;Pn~a<6>4vmR38ef7B?wte~P``_jla##M*zOUcOmcHm*3}3=s<mqP<b8Zg5q{hbAPh_<{LZ@<A=8SEU<(w>ISnB8(`lr<CFYYg?V-87*I+NRB$TK~9Ds_hB$pfz<bcC#7+tam4s(Zw?;jxm%B;y9JaIp5UL;6STfrsv|#PKD~(5D?*WLm9h=+VisixnICX|Skq(L!Zch>+5Z{4@d*rHCbze}g2e=?gggpH1N9AF4{1Bjj;uf<49?poQFR0B)6VAzldHRw0J0bU8&4=uC%2;q@cF27gcN*4oevUF)%Ok#G{=<aWCNV6+EN2Chukx~x{*l;%L;Q#-!2!in_g0*^1Z46$dMuO$N<QOlQ*9;;Q2qd9Gz$7pp70~9E7XgTj?fiLBzsBzG#RG+f$uY!K5Mx@HXoOZHxK@xAR3wK-wGBNbfEMmbYP%#E_#j)lgnmzIyFwV2^P<dNqoe?ADlGOox?IN>vTF|4|ZCT~wmjUo?cf?yNd1D%mw2v*v?#H2NydG`M0nF9|6re%(kmZ!wCeYPx%PJQybcAWRsBzGzY;zj3!2RD*l^$oC2N_%cd9|n0(|B-1y~XF{N(j!0|I#d85sB?VW+#f}3YCL1k@HS7O|{D_>a#qdIkL*dmm-TQ^ed{;;}p$S>|zd(M3%D2p*JkKsh?!XP5mBP?q9D0gtpS<r0v$#0O_dR!s@ZazI2*lcdQ$<*z6se%kH&x4&%JtV@NX4{zJQ}WOd-#-WN3vy3LfL@8Gzta~b(+8NlDWf7?T^mo)bHw!5;G$=Y<wZ6deZcClQF4E0b~dMK-jzEp%3&=399v&hU1U{Bp%SLlpY60a)V)w#+6q)9qM&|}G?etVlH&FfuYO)n791Br0hWtN_0ETw<)v8r_K0OjMRt$^%#WIf)7GhGDH<hR6E7?&X%;H0f{8O5>|doyW@s&qLj+Dda!DAscLLS!3QuAH=WF5^-feSw=%l@6z78*Zm<0^h(Bw&6C~#`_BDj8&oAdD7N-j4WVuiilDLgGrX7BRBz~sdjlXXc8c`bq?b~=)we6$WPlkhjE$330u>@@vN<D8RBD0^V81?b*7CNx95{dJG0p1pv5P5l%Hye8E_c1$6k!IIo=cIoLKpx7L+|6>9bY>&CDh;O{WJBbTw_rEF65UtA7_`ecUGg{daU>fVOB)`)h**m@3cwd#Wk|cR!FuKBgJt-h+>)!dgdYW2Jjw{#x|OCc<#XEMu^Hw83!PZ>{&9sKYc-9Em?ekE1^{Ryk%OYutZ*17nywG-#0f&tuZs=9pt`a{u~fb9Dlau%LH7Pxu+?P+y%4wXyCH!HG50^W-;IoM&51k|i`{Ix?m-=IFw}<t^aRA(jPgXyS<+BuwNnoyyl;AnMJwM!xYPcz?s`L9*Q74tDeQgJ1_63}*+<F;SN1o)Ja--e{^Vb4-O6xknpKgmK=h+FT74zX9BJbYiOlopiA{09!*L*`_KJw>ulT^74S{2+R{-l&jxi$Va?f6$dVObifT-wG#$YZE>IrjtNhL(**5d@b6$GoDIF!EJ97(S{D&CiG1p?f56vF!g{mYiY@(l?~bhrJwE>H&(HEW2Pxp71y~bmVa8ji%WR!F+_o(6E%ue~!`)wD_^tcH-(KOriiy@hZSQo2hb<+8dRx~8ztV~FeYkAn^YCwCc3`za0L8i^{EMARIaGNry!(*}Vbth$13cu!Xf$y(N-W*=g%I7vI3W;II3EsK@J9y&{$U$yA2Us9Xzjzz{Z*Q6dhNO!lVwfRuDU}F48~CN&~l;bAvFeyHJ8#<!3!=ZwBo<f0XMdVWFRKBMZw?dD^hQi61+$s%S}=B@AZVb@uuQeMmF(|tqolGs1-{pjr_D};vOgukjKKH=K~(%-EWHmL+4Cc^*#O`dTl`Yw839qYuZa0+BUd+r`ZMjHE%CZPcvtAd#uWWQ^(|>$notOB^dvjr(%n+P-f8=tW;Mlca@50cJ!xFYou@+CA6{{n*FqvZLD?w{`m4)S?-vk%0f?NfwuG+8s60Bzt1_RU0}w;r=cI2_RT&yOwombk*u$6e8f_weRyp%IVjuIN=#E_p;2IhcV__81?|ru2B4`he01g<G<j;{Odtlz;X$=7yb=0Dm4#-)iF6iViYN%(RsW#c?z|sqi-KeEOk^%^drP*?ovH2wl!tzDq5TXF6ZjX1h1~%-oePkFE{1=l{qe|J^oVE-`Cyk6CVlUcZLsCS?c3;?*-J{z;j@EgYqV&rjk*O|G(;EaYkvS@AwK|hdqYm+Q{Sf6$KnC1EVph!Vn9&&a}Lku&-rhmubdEw()u1k=5znx`Sa(!iccOQ9T5@#{LlY9I?)xO-ZE5KL%tQ+j_AOa<iL0H_ul)gI(R#8GwiokfPphU#R0$n02GIq?F4KXdh#Wa?E#m(By~8Et>|EDBOVgB#)2m}ahxE$_&bOd%apt)bjUDAmPae2L`HCvvywlgHLDQQmIir+IR5;MRrn`Ganu$EnIfLr6Ou}59=2pr6X}`|KV@mVsm1Wxk`UewVTJ%lFM?qgXNGYG7H0%wQwX2g3O|cY5w(Ru*2O6%T$~26+jd{H5VFg&8sCnpi*#M6jWS<lyIz^)xDU(XNEQdbvF!P}9ewQg)fNRA#24B9HC8K|j%zu(u<PshzWYveFECg{*IggSK%GcLPSIIv0k#n45)0X?*mw=_I=O~5`}e3egm5s(w6_hwiV(YIal1#u(Att9UhOrvaJ$bue>Z2vXV<LlNw2^7uOEN-{oj9Z^@Cr2{M)~H^Sv)1)ZyVx2oit7>eeT!Yfp~f{Nlx{Z~PsGT(*aK8PKIUexU`_O?9?|h$pfDLck^n4f^;uzvTbD`oX`w`o*shRvzc8m+j`}zVNsF{{Hads|fm;yk>j_ae7v4PBHr5KK|{0fBn(ly#DYX5g|Ei-fNPx41xdh!`DCj?wgPP2_a`QZbIwhvkml%-@5wR&)@v&SNwkn{VsoHPOD%1@YTP6?#(}Z^XeC$$G2y_rw04A?}<n8weP+D;$Pq=%kpi;4Yby3v+!SB{q;Ame)MhrKLo!ligcSLO3~ZEzw!B3-~Q1be*InCbkS@XdLdWe`sm{ie|Ys@KX~=!ui&TLY{Y*N_WS?y(d+;7eg1ERTs3U7YBmV@FaLJ+;m<z)&A)#9JN$s3SLwS5_=~T-`T4J2fA?osU-}^ezL#HS=t5t8>C61TufF<2_tBp5ewV*@)-c=~Uj5bgufF$F_rqu>!fl?MH(P}M3hzE&e)aXAz4@1)IGt^aAHu6|e)G*g;zzZ~a;G1>`sUwX{otEdfAIzPVxQ;2OS5Z)#*lZ#-}&0r*ME5R)$j5S=Uf9T;%xIg=Y#~mzE}V7gIC}F=Rf?@-@W-7?iK5%Y!LA0U*X>#_2Dtm(|SuGj(`aN`kku}e(>=}-@f`6{JPht_!YkT-A`Zr?Qe)z$d@Dqze{|*AN|YK*MD>M-#>6KW5>rrr7ESdum9%TAOG&7H{bidbG`W)hW*_~Z~pG9S3mvn>mTDL&-wW9ZjRo|>mPr3^~0|_y|-AQOMLymzr-7R^Y!n%`RbSOkXSC0AwvG@??3+V!`nB9_-FIF-aS8W&=~vrw?F5j67TJ=|N5s0E!=kQclPG}Z}I=~Vd2f!{t9=r+8OfReB=Lo{Oj-VG4kr`f9(uSo6{wFOmBYnPp`g>`z<(_$)Nu2m;4js|JVJ<<=!)d{NP8gKKH|`FXG!to$vb(FFv~Z_4`EUIQ<N}K)|2=k5|9`!VTriNaD|CO<DBHrmA?a@5vx6N8daXo~M{knEa7`>sPP-+s}Ug!7UDq9=AXt240yaPMPpLbdv8#2&T1%S9g$(h1=PoNRL@JN&3tLEqZIx*CBFF-ei}ZOrh6^er;2f^;wUtvocSvc{mRQG`gXnxS3XUt;|lvX2PyUS{1g(5{R3qq-yA1S8^f+@aQWMtDH`<aN4OyXR`}9aWJoo;h>XR7twHle{R^Xi&6hN)~JtJBhH#!%bGw|m3&qmWp+}R`IZleHRup}Ww&N)*6u_&utMIgd-#}F{r-a+Ku86G(+dt#yN?mxRCtt4>q188jdmX+pghh=Y)$g<qAI#&@`@m>TyJw2!$3q?i2@mbsw4G~ahU2|fe<J>6MPx$-N>P-@F_C;+{4?PbPU!@H3w~D-4I@w1tWs1Vh^ql{%D;VhytoynmytSGT<3!2)t3zE)3q7fENU#6VpACsEzb#={^}pcM;PK@FH5B$rM|kq$^wsI>j4OoTI!U#YTx;juSsdq;=jqYm}%QCav@6ZevnyF-h$ab_ix~Fa(=ZC=nQ(L5aXHij4_4kc~(>e$7Dq8k2Pho1qXkY($)r;qhdl2W{fm@6JbUsSC~$bxsAu-b&0#6%e{wdO$5(3}8!eY^wwJPISez+#e0$p{@w59a<P{eOd@?4q(M-a0)AgyQh;Pl7B=grV?K|3~fVjzFPaQ>2_P{gDdiZs$vgrmy!q$5Bh}grY!yEBMV(9jB7(Q&Z~!n_I$)x{>Nj<(&(_Qbg3foyGPuH$oY;wMcjutoS+a38m}MSwKX28C^x&FR%JpYQ4?8#CQK^*-T@B{gJ67e6=Jx@R{@$mO$jpKkxB@>T#>(U&s6vnv145*5ZhcL%xvqi+&pMNpUeYE_Q)LwY#J?Efv~FBh4Y0&P2S6WQ{htJ`5xXi!Bajef@%)hC77}<x?%S6Lt@512Jfbh+foml^S&(PvCcgLuaOd6=RQdubU;3eV^HPOHdUSZOT}Yd?h-aq7;^2+0}ph$M`#t=MRJYDX=U0)dW}!xmd(3t%b!o>J+}wknE8~h^N5W<pFe1b*<9@+STTLP7-XnD1oxReY7A1##3Pgm0XyCKxKn?mEOzX?Nc}hWP?x)eZJw10F~~pC<sQKtAcEj+sSm#JkrzG;NY^4P(yxVtcK3pc%pyv=Yr({30ZHq<Lil60^{=|j*VGK~IA4<!fRNX8u~uFa0kupfhUU@jJOJ(m))6f!3N0t9Gj5-4{q^gKF82vV>EFbek;R8l5HCV#6f%MYBU^&tK&u3TYZ<BWU#wJoBj2kGF4@yjFe%$c@SGHvW@Azw4W1%^XuKcw{4Y!<Sws(sN82Px6Z^)|i7xjETX}rbC2?V*Dtcs7>Rg)IO+fNCaC1K($~2Ci&f|bInaUBJm|PA>%Ik_8ip4esdLY(mItXpjbRbX|!M%=o=!pPCU9*vR83b$V1A(>`0waMdKxj@^yI#zyS{?KTN$>Ew=up*p#4=#Ty;FvaxC?RAwtsC;Rj~`dWMZNvzqV(f%A;vb9z?LhJP=x}<DONWLj+zGLH#*Ed)_OVH-!Cp^qBc0*N(}@-fQ*7x2*PDNS|&I(IbnHjm*|-5k@`Gxs(UP_L$7s@$nNO=<)3@z5e_ED)Lgr5y%0?Y(OyXvT~(QC?+U<g3=)%@3%0X5-psF(;$LBIvx`gJ{d$ew%byuddjWw(OsdJ_cX7x9GBnFa85MzI9oM|JrI;&%?OtKD9!lqk*FstWYkRJgvS_B54M#U5n}jYVeL_=$AhvlJqGm-sFO!LBJ}|EcCAPpMi~0V1wp)7H0Der{|Qo$@WF1qJrj!JIZHx3>N98+*Fp^H(R&%_K5ZO&h@po!n3CPE)o2&*I?@Mt_*Ck_AF)jme0<aczbp35Z_mmi&Fc_xNImx(X|ob15e2_ca#Ro}XN4FO@_u%ykmm>vJ`|^HHs@eVKQS&6tYcPH;*{k_e6S0CBqM69vx?w8o_cahmM9WNdw94QQJog98GQ!TX`kq0ZUY?ZHQhYRnB4ef<<fj2IRc)%^Wf;#<69xlg8UBG!O?k4Jp(1y7aj7oPvmVF^V=BHFS|Wd)2h4qM5;e_9S`NVKz-ce6nA-qTr`+Q>TLHVJ}T31h<e!a;C8X8GU{>Tx>SDzTA1_$qx6lc%EDhH^}8nxUy6ioc|tvH(a|I8qVh@9la_+U;f^~bJJZco6Z414?UqXDL5gki&x-OqI0X$yb8?t!t#01JF%w~pyvkO=S!qJOWh`y!bEuzHUhW$kzN!md@PxYSJ1jKPP080Tce;i<{*)TDtUuPrkLYLU9;f3IC*h~?MC>&VzPBm$%=H=QT|@trT<$ri*?25+iK``WJ3AP;o+iQ>K5<A6Tj0Fm5OG94nkHc~Hv~zY`ef>j087XxP%q+;Kb0qZWQ*=Jc^dj`=43C!`(1nzb#u<S%RY%3lkOMAIa}rDK~hKGJj!Y)i0^Z$PIhlo)n(K1#^>bntR2fjE9fCPd*`e4tSC~oDKxl1BL`3>=G1Cyj{Ed~lX@_BR;*(lS&;Ufl9&&YsE6nryzDP=`+fR}2>*5)!4ERY^;UbVkWzsNQmI~v1t$m+)hqAp*3r$CaMy*elY0Jd-#dQz;9-zL+IGe*zYFrnHJ;FtzvfYrld3)(GRUI(qkCWlVH1)@p*VmQp0!HwhUC(`5U#86k5O;>n%*&((9>hq^<@tRGjd?vY<6AK+ki9*#eo?caro@5vZ(Wf1<8xhdlS2ugWuec{N`-VOmK1>3_E7W2l?jR;FS)k_we>6%X)Wt_l!=8Bxq(1NXu0H=t;3k^N#DKp02CkN;ne+w1*7rKP5=yJl>wG8KO*Ruhgc3GAaa*8Xv@o8=YN^v;es|(dqLUjH%8djxBFiEKC}N?4ORuJ|tOp%3|APRZx#YD*2ee3qhKMNRPtv=wM9xm_X(YK?&HhZ4PGG5FL=V?BP3azkTEFTR{%>ekr9Cf;uO?$Wk*f$e{)wCo<r(NW0bsh6%!ew1_}jBf+8F=$^a-!6Z$iqN@uINE7;r$fpNUC4xrv+#`AF4F8nFH0mu+7eP4bbj-4?IQP_~5)wS>?V>y?!Zk|HD{e+5!5ff{<;&BK!Hl$F9no=uMZK!_+_&gB4?lF;@P%n&1czKiC*emvozdfqBi2idn<F{~ly;4Qq^s_viA6Y@|KvNtb>EP5K|U_Fnee|n$-~|$(nIQ{b`cMT>WksymHY;1cYr?YCPX3!9+)6aaHu=Hb$S|I`(q>8PYom{3DWqF>|vz0z-r481lny=c66-4oE!y;%~Bj(l!ez%q<`U-J?w~Jki-0LQ$)9(2O|&z(k1aw9+?+$n?EbNx+3YC5J{bp6)YlHq+8Y=9ZE3fqzk0;(nxp2ZoA>EU|e>vpx)M<-pMv>J}d?S*YtIrob-PDStA0Z!NG<c6z}I3S#*a#zDVQ&i@?XNH17&n)9%}%gy*djLnIj}XQc>q^Ofw=;C+&oz_o#o!GgNiJK07kC`bAjjv$%3#T#o@hl8d=()q$4OD3GM=xio}OZ9@IB5A}o9(D*0Nw<v%`>$Eh^*AIQHb?oXd@{#H#quOb9g_>7IOrW8l3tXD+(e4TZTu%lB;AN<v1+A%gTY!d=2%>Wqq{>gh{}Q^<&boPpu@`v4jJST9<tyAAcN!Np{+!Q#+d9EHd9<vSlg%HWfv&lqTSZom0kddV}jV7r~$~x>!R7Ws`@Oe^CVigVd)?nxllBl%Ax=q6mQd<q^as+9sV8a9?A3-NSaY3BJl#ggdxG9lMNtiO0ZO*J^b3{1PNyPQ_qg#(6LIuLW>x~;_I=K6}t$(s5$j=_lf($HmD~<rUJn}*{9yZ<DwDHHFvEBc>}6z1>($*M|R`RJQ&2L`Wclgfk@Pwyj#@K$+qlzm)LQmiJ_zuNSso=Ko01C8r{rRnK*K1*FmQSijG_j$eoi<h=}9^(u}%KxL=ffIMfe4DvNbqB~8(U-v`xkI^vyxNp)~9Bo0R<>c0H=HXL23-szqwNbwedK{FILhJzDzTYKg=z{g6y#Edm{zHC<A9d<%peph@Rb{^_|KH#gJ@Y9-2$*!|UE(Yv?<PRSgY1Z*!&PU-JrP47FcS=qobg&mq`xA2fA)-QnwIKVh36i~h@!Oj>!enx(Km>c?$3=~jZ|Cb`Q}7@AbaT#X7XH%6xhE8OguhCSlw_O@lE^ntM~oqDL5@6m8t$mn)zR@@G^Y;8r2`oTM{_Fm&O3u$XquxgmW<cKMMLMH@ud55$<Y<;H6_1V@*T(o^6tTZGzu&@Ixlh_TBgL(dD}5dQOn>!&<p+^)yGcG_}VXp$74|6EV*)&A;-gOu600K7J;}P>N4~~!w)^e>5AfrQz;{{GreOjrn<|~tMB|gOd&^=Tiq0LChMe($nU26SExnv-7d;tI3Z_`x@6*nr6>z+o`7voO~^A1w_T&rl>FjCp+q#}QFloN_u#XkE|Lm%!cUv})=oat@WH%meLkjMTqu49KW%CZ@<WMm=AhnpFc=0W5UM*`2^wkuAxC5?fD6Ztz(Ws2fY4k;J$o`jh58irF$d#es85k@jE-P4>?fqj(I(gPH3~QA3vn8Iw&@s$#zT65UT3_8vrtS4zS6*iLOZdM#YA>jJ~4Dyyd$bRT>DcK>dWxsHIPBR7Ajx^KMU%PNWVPlanvncAC*Ic>4>xh$!H3^Nz!*DgCqRq8^L|*r4MOOfarEN+D$c8m*0?jx}=XCJt*pO|L}#ceEjeKaP^D#U;pio+Om#migaO#t<I4+u&bk|k~7UJV`0vey4VMD{hytNmoC#;h!!_>-SKRw9`Nc*UzUfd|1$g@sV5>&b&o19@eMvo>h*_W7V!2+zur;DeNiLa!>8flj2yl*xu8zz9B}wS4FAZVo6)mHN8ktE9O?0;LpaFsO)dkUC#$BCsoDSK{{k5u(N+"
def _official_cats():
    # tv165s3:官网分类页全补(4503个新增,压缩嵌入不撑大py下载;万级标签库不冒充分类保打开速度)
    try:
        return [tuple(x) for x in json.loads(zlib.decompress(base64.b85decode(_OFFICIAL_B64)).decode())]
    except Exception:
        return []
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
        # tv165s4:HentaiMama动漫站填Rule34原位置(18+声明/真1080三档/预测直链起播)
        ('mama|episodes', 'HentaiMama·日本动漫最新'),
        ('mama|genre/uncensored', 'HentaiMama·无码动漫'),
        ('mama|genre/ahegao', 'HentaiMama·阿嘿颜'),
        ('mama|genre/large-breasts', 'HentaiMama·大胸'),
        ('mama|genre/small-breasts', 'HentaiMama·小胸'),
        ('mama|genre/milf', 'HentaiMama·熟女'),
        ('mama|genre/maid', 'HentaiMama·女仆'),
        ('mama|genre/nurses', 'HentaiMama·护士'),
        ('mama|genre/female-teacher', 'HentaiMama·女教师'),
        ('mama|genre/housewife', 'HentaiMama·人妻'),
        ('mama|genre/gyaru', 'HentaiMama·辣妹'),
        ('mama|genre/cosplay', 'HentaiMama·Cosplay'),
        ('mama|genre/bunny-girl', 'HentaiMama·兔女郎'),
        ('mama|genre/cat-girl', 'HentaiMama·猫娘'),
        ('mama|genre/creampie', 'HentaiMama·中出'),
        ('mama|genre/squirting', 'HentaiMama·喷水'),
        ('mama|genre/masturbation', 'HentaiMama·自慰'),
        ('mama|genre/yuri', 'HentaiMama·百合'),
        ('mama|genre/futanari', 'HentaiMama·双性人'),
        ('mama|genre/tentacles', 'HentaiMama·触手'),
        ('mama|genre/harem', 'HentaiMama·后宫'),
        ('mama|genre/romance', 'HentaiMama·纯爱'),
        ('mama|genre/vanilla', 'HentaiMama·纯爱日常'),
        ('mama|genre/ntr', 'HentaiMama·NTR'),
        ('mama|genre/pregnant', 'HentaiMama·孕妇'),
        ('mama|genre/stocking', 'HentaiMama·丝袜'),
        ('mama|genre/swimsuit', 'HentaiMama·泳装'),
        ('mama|genre/3d', 'HentaiMama·3D动漫'),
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
        # tv165s4:7MMTV真人站填PornDoe原位置(日本JAV粉嫩/18+/真1080三档)
        ('7mm|reducing-mosaic', '7MMTV·日本薄码最新'),
        ('7mm|censored', '7MMTV·日本有码'),
        ('7mm|uncensored', '7MMTV·日本无码'),
        ('7mm|amateurjav', '7MMTV·日本素人'),
        ('7mm|amateur', '7MMTV·中国中文AV'),
        ('7mm|cat/censored/80', '7MMTV·美女Beautiful Girl'),
        ('7mm|cat/censored/134', '7MMTV·白虎Shaved'),
        ('7mm|cat/censored/132', '7MMTV·苗条Slender'),
        ('7mm|cat/censored/139', '7MMTV·美胸Beautiful Tits'),
        ('7mm|cat/censored/127', '7MMTV·大胸Big Tits'),
        ('7mm|cat/censored/206', '7MMTV·极薄码Minimal Mosaic'),
        ('7mm|cat/censored/210', '7MMTV·高画质Hi-Def'),
        ('7mm|cat/censored/90', '7MMTV·亚洲女优Asian Actress'),
        ('7mm|cat/censored/82', '7MMTV·模特Model'),
        ('7mm|cat/censored/233', '7MMTV·偶像Idol'),
        ('7mm|cat/censored/142', '7MMTV·中出Creampie'),
        ('7mm|cat/censored/155', '7MMTV·喷水Squirting'),
        ('7mm|cat/censored/79', '7MMTV·年轻妻Young Wife'),
        ('7mm|cat/censored/130', '7MMTV·熟女Mature'),
        ('7mm|cat/censored/64', '7MMTV·MILF熟女'),
        ('7mm|cat/censored/162', '7MMTV·按摩Massage'),
        ('7mm|cat/censored/43', '7MMTV·温泉Hot Spring'),
        ('7mm|cat/censored/99', '7MMTV·女仆Maid'),
        ('7mm|cat/censored/62', '7MMTV·护士Nurse'),
        ('7mm|cat/censored/94', '7MMTV·Cosplay'),
        ('7mm|cat/censored/2', '7MMTV·女同Lesbian'),
        ('7mm|cat/censored/199', '7MMTV·POV'),
        ('7mm|cat/censored/194', '7MMTV·精选女优Featured Actress'),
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
        # tv164s10新站Best18Porn(排现有最后,懒加载)
        ('best18|categories/asian', 'Best18Porn·亚洲粉嫩'),
        ('best18|categories/japanese', 'Best18Porn·日本'),
        ('best18|search/korean', 'Best18Porn·韩国搜索'),
        ('best18|search/thai', 'Best18Porn·泰国搜索'),
        ('best18|categories/petite', 'Best18Porn·娇小'),
        ('best18|categories/young', 'Best18Porn·年轻成年精选'),
        ('best18|updates', 'Best18Porn·全部最新'),
        ('best18|most-popular', 'Best18Porn·热门'),
        ('best18|top-rated', 'Best18Porn·高分'),
        ('best18|categories/amateur', 'Best18Porn·素人'),
        ('best18|categories/babes', 'Best18Porn·美女'),
        ('best18|categories/brunettes', 'Best18Porn·黑发美女'),
        ('best18|categories/redhead', 'Best18Porn·红发美女'),
        ('best18|categories/big-tits', 'Best18Porn·大胸'),
        ('best18|categories/big-ass', 'Best18Porn·美臀'),
        ('best18|categories/masturbation', 'Best18Porn·自慰'),
        ('best18|categories/anal', 'Best18Porn·肛交'),
        ('best18|categories/blowjobs', 'Best18Porn·口交'),
        ('best18|categories/creampie', 'Best18Porn·中出'),
        ('best18|categories/threesome', 'Best18Porn·三人'),
        ('best18|categories/interracial', 'Best18Porn·跨种族'),
        ('best18|categories/hardcore', 'Best18Porn·硬核'),
        ('best18|categories/pov', 'Best18Porn·POV'),
        ('best18|categories/homemade', 'Best18Porn·自拍'),
        ('best18|categories/beautiful', 'Best18Porn·漂亮美女'),
        ('best18|categories/glamour', 'Best18Porn·魅力美女'),
        ('best18|categories/skinny', 'Best18Porn·苗条'),
        ('best18|categories/couple', 'Best18Porn·双人'),
    ]
    CATS = _sort_cats(CATS)  # tv165s4:基础分类顺序不动
    _BASE_N = len(CATS)
    CATS = CATS + _official_cats()  # 官网新分类排各站后面
    OFFICIAL_NEW = {t for t, _n in CATS[_BASE_N:]}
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
    _PRESET_B64 = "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"  # tv164s10:预置首屏(首页+PornyTeen+Best18+Korean/PornDig/YouJizz新鲜抓取,其余保留旧预置后台刷新,123AV海报s420),打开秒出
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
    def _preset_items(self, items, limit=8):  # tv165s1:预置多存候选剔短片后补满8条(Best18首屏7条/PornDig5条实锤)
        vids = [{"vod_id": i[0], "vod_name": i[1], "vod_pic": i[2],
                 "vod_remarks": i[3]} for i in (items or [])]  # tv164s3:Elite已换掉,预置备注原样
        for v in vids:  # tv164s4:Lesbian8预置空海报按id推导官网320x180图
            if not v.get("vod_pic") and "lesbian8.com/videos/" in (v.get("vod_id") or ""):
                _m = re.search(r"/videos/(\d+)/", v["vod_id"])
                if _m:
                    _id = int(_m.group(1))
                    v["vod_pic"] = "https://www.lesbian8.com/contents/videos_screenshots/%d/%d/320x180/1.jpg" % (_id // 1000 * 1000, _id)
        vids = [v for v in vids if not self._is_short(v)][:limit]  # tv163:预置首屏也剔短片/封顶,候选补满整页
        _l8 = any("lesbian8.com" in (v.get("vod_id") or "") for v in vids)
        _fast = any(h in (v.get("vod_id") or "") for v in vids for h in ("123av.com", "porndoe.com"))  # tv164s9:PornyTeen预置海报本地2.8秒等不齐0/8,等齐4.5秒整页出同其他站
        return self._shrink_list(vids, prio=0, wait=2.4 if _fast else (3.0 if _l8 else 2.6))  # tv165s1:逐站实测预置等满3秒是打开慢主因,封顶2.6差1张1.2秒早出
    def _preset_fill_porndig(self, lst, tid):
        # tv165s3:所有预置分组首屏<8上游补满(原只PornDig,Best18/PornyTeen预置剔短后也可能<8)
        if len(lst) >= 8:
            return lst
        try:
            have = {v.get("vod_id") for v in lst}
            for up in (1, 2):
                if len(lst) >= 8:
                    break
                r = self._cat_upstream(tid, up)
                for v in (r.get("list") or []):
                    if len(lst) >= 8:
                        break
                    if v.get("vod_id") in have or self._is_short(v, tid):
                        continue
                    have.add(v.get("vod_id")); lst.append(v)
            if len(lst) > 5:
                lst = self._shrink_list(lst, prio=0, wait=2.6, target=8)
        except Exception:
            pass
        return lst[:8]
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
                ("porndig.com", "https://www.porndig.com/"), ("1025cdn.sx", "https://7mmtv.sx/"),
                ("1026cdn.sx", "https://7mmtv.sx/"), ("hentaimama.io", "https://hentaimama.io/"),
                ("youjizz.com", "https://www.youjizz.com/"), ("pornyteen.com", "https://pornyteen.com/"),
                ("best18porn.com", "https://www.best18porn.com/"))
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
        caps = {0: 12, 1: 6, 2: 1}  # tv164s10:当前页12路整页齐(旧8路一页8张排队等),下页6后台1  # tv164s6:下页预取6路滑动不转圈,当前页12后台1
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
            if prio == 0 and len(jobs) >= 4:  # tv164s10:整页新页才踢旧站队列;壳子单张请求踢同页其余海报=逐张黑框主因,单张不踢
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
            _tgt = target or len(want)
            if done >= _tgt:  # tv164s6:候选16张有8张齐即整页出,不等满16拖逐张蹦
                break
            _el = time.time() - _t0  # tv164s10:差1张不等满预算转圈,够3/4先整页出慢图在飞加入不重抓
            if (_el > 1.2 and done >= _tgt - 1) or (_el > 2.2 and done >= (_tgt * 3 + 3) // 4):  # tv165s1:早出再提前,慢图在飞壳子请求加入不重抓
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
            _ft0 = time.time()
            for _try in range(2):  # tv164s6:失败换路重试一次,不拖整页
                try:
                    _h = _hdrs if _try == 0 else {"User-Agent": self.DUA, "Accept": "image/*,*/*"}
                    _u = url
                    if _try == 2:
                        _u = (url.replace("https://tn1.pornzog.com", "http://tn1.pornzog.com")
                              .replace("www.lesbian8.com", "lesbian8.com")
                              .replace("THUMBNUM", "15"))
                    _r = self._session().get(_u, headers=_h, timeout=(3, 5))  # tv165s1:慢图床读间隔放宽不黑框整拉
                    _ct = _r.headers.get("content-type") or ""
                    if _r.status_code == 200 and _ct.startswith("image/") and len(_r.content) > 500:
                        _out = [200, _ct.split(";")[0], _r.content]
                        break
                    if _r.status_code in (404, 410) and _try >= 1:
                        break  # 过期签名/真404换UA也没用,快速失败靠候选换位补齐
                except Exception:
                    if time.time() - _ft0 > 3:
                        break  # tv164s10:已等3秒超时不再整拉一遍,快速失败靠候选换位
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
        if "best18porn.com" in u:
            return u  # tv164s10:Best18海报640x360约9.5KB清晰小图,preview大图107KB整页拖黑不用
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
                _t.Event().wait(2.0)  # tv165s1:备页延后2秒等当前页海报齐,不与海报/预解析抢带宽把上游大页拖超时整站滑空
                _ww=0.0
                while _ww<3 and Spider._pic_running.get(0,0)>0:
                    _t.Event().wait(0.3); _ww+=0.3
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
    def _align_pool(self, tid, lst):
        # tv165s3:预置首屏实际顺序对齐池子,防海报就绪重排致第2页与第1页重叠(PornDig重3实锤)
        try:
            pc = getattr(Spider, "_pool_cache", None)
            if pc is None:
                pc = Spider._pool_cache = {}
            st = pc.get(tid)
            head = [dict(v) for v in (lst or []) if v.get("vod_id")]
            if not head:
                return
            rest = [v for v in (st[1] if st else []) if v.get("vod_id") not in {x["vod_id"] for x in head}]
            pool = head + rest
            pc[tid] = [time.time(), pool, {v["vod_id"] for v in pool},
                       st[3] if st else 1, st[4] if st else False]
        except Exception:
            pass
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
                r = sess.post(url, headers=h, data=data, timeout=(3, timeout))  # tv165s1:慢站读间隔放宽不整页超时
            else:
                r = sess.get(url, headers=h, timeout=(3, timeout))  # tv165s1
            return r.text or "", r.url or url, r.status_code
        except Exception:
            if "rule34video.com" in url:  # tv164s7:该站证书链在部分网络校验失败,仅此站降级重试不整站放弃
                try:
                    sess = self._race_session(session_idx) if session_idx is not None else self._session(new=new_session)
                    r = sess.get(url, headers=h, timeout=(3, timeout), verify=False)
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
                 and t not in self.OFFICIAL_NEW  # tv165s3:新官网分类只进本站小窗,不重复塞亚洲组撑载荷拖打开
                 and "综艺" not in n and any(k in n for k in self._ASIAN_K)]
        beauty = [(t, n) for t, n in self.CATS if (t, n) not in asian
                  and t != "nikia|recommend" and t not in self.OFFICIAL_NEW
                  and "综艺" not in n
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
                      "mama": 21, "cb": 22, "sc": 23, "javtiful": 24, "av123": 25,
                      "sexvid": 26, "zbporn": 27, "korean": 28, "porndig": 29,
                      "7mm": 30, "youjizz": 31, "pornyteen": 32, "best18": 33}
        _asian_order = ['XVideos·亚洲大长腿', 'XVideos·亚洲特写搜索', 'XVideos·亚洲主播女神搜索', 'TEENXY·亚洲', 'TEENXY·日本', 'TEENXY·中国搜索', 'TEENXY·泰国搜索', 'TEENXY·韩国搜索', 'Lesbian8·亚洲女同', 'Lesbian8·韩国女同', 'Lesbian8·中国女同', 'Beeg·亚洲', 'Beeg·日本', 'Beeg·韩国', 'Beeg·中国', 'Beeg·泰国', 'Porntrex·亚洲', 'Porntrex·日本', 'XVideos·中国网红搜索', 'XVideos·探花搜索', 'XVideos·糖心搜索', 'XVideos·天美免费搜索', 'XVideos·蜜桃搜索', 'XVideos·91制片厂搜索', 'XVideos·韩国', 'XVideos·日本', 'XVideos·泰国', 'XVideos·越南', 'XVideos·菲律宾', 'XVideos·印尼', 'XVideos·马来西亚', 'XVideos·台湾', 'XVideos·香港', 'XVideos·亚洲', 'Pornhub·亚洲', 'Pornhub·日本', 'Pornhub·韩国', 'Pornhub·中国', 'Pornhub·泰国', 'XNXX·亚洲', 'XNXX·日本', 'XNXX·韩国', 'XNXX·中国', 'XNXX·泰国', 'YouPorn·亚洲', 'RedTube·亚洲', 'Tube8·亚洲', 'Eporner·亚洲', 'PornOne·亚洲', 'xHamster·亚洲', 'TXXX·亚洲', 'SunPorno·亚洲', 'PornZog·亚洲', 'HentaiMama·日本动漫最新', 'HClips·亚洲', 'Upornia·亚洲', 'HDZog·亚洲', 'YouPorn·日本', 'YouPorn·韩国', 'RedTube·日本', 'RedTube·韩国', 'Tube8·日本', 'Tube8·韩国', 'Eporner·日本', 'Eporner·韩国', 'PornOne·日本', 'PornOne·韩国', 'xHamster·日本', 'xHamster·韩国', 'TXXX·日本', 'TXXX·韩国', 'PornZog·日本', 'PornZog·韩国', '7MMTV·日本薄码最新', '7MMTV·日本无码', 'HClips·日本', 'HClips·韩国', 'Upornia·日本', 'Upornia·韩国', 'HDZog·日本', 'HDZog·韩国', 'Thumbzilla·亚洲', 'Thumbzilla·日本', 'Thumbzilla·韩国', 'SunPorno·日本', 'SunPorno·韩国', 'EmpFlix·亚洲', 'EmpFlix·日本', 'EmpFlix·韩国', 'Chaturbate·直播·亚洲', 'Chaturbate·直播·亚洲女', 'Chaturbate·直播·中国', 'Stripchat·直播·中国', 'Stripchat·直播·亚洲', 'YouPorn·泰国', 'RedTube·中国', 'RedTube·泰国', 'Tube8·中国', 'Tube8·泰国', 'Thumbzilla·中国', 'Thumbzilla·泰国', 'Eporner·中国', 'Eporner·泰国', 'Eporner·菲律宾', 'PornOne·中国', 'PornOne·泰国', 'xHamster·中国', 'SunPorno·中国', 'SunPorno·泰国', 'EmpFlix·中国', 'EmpFlix·泰国', 'PornZog·中国', 'PornZog·泰国', 'TXXX·中国', 'TXXX·泰国', 'HClips·中国', 'HClips·泰国', 'Upornia·中国', 'Upornia·泰国', 'HDZog·中国', 'HDZog·泰国']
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
            elif _pre == "best18":  # tv164s10:左边小窗亚洲/日本/韩国/泰国在前定序
                sites[_pre].sort(key=lambda c: _cat_order.get(c[0], 999))
            elif _pre == "pornyteen":  # tv164s9:左边小窗亚洲/日本/韩国/泰国在前定序
                _pt_order = ["pornyteen|"+_p for _p in ("categories/asian","search/japanese","search/korean","search/thai","search/petite","categories/teen","most-recent","most-viewed","top-rated","categories/amateur","categories/blonde","categories/brunette","categories/redhead","categories/small-tits","categories/big-tits","categories/lesbian","categories/masturbation","categories/casting","categories/milf","categories/anal","categories/blowjob","search/creampie","categories/squirt","categories/threesome","categories/group-sex","categories/public","categories/interracial","categories/ebony")]
                sites[_pre].sort(key=lambda c: _pt_order.index(c[0]) if c[0] in _pt_order else 99)
            elif _pre in ("aijiao", "lesbian8"):  # tv164s3:Lesbian8左边小窗按亚洲在前定序
                sites[_pre].sort(key=lambda c: _cat_order.get(c[0], 999))  # 麻豆传媒排筛选最前
            else:
                # tv165s3:旧分类原序在前(默认分类不变),官网新分类排后面,亚洲/粉嫩词靠前
                _pink = ("asian", "japanese", "korean", "thai", "chinese", "filipina",
                         "vietnamese", "indonesian", "malaysian", "taiwan", "hong kong",
                         "pink", "puffy", "shaved", "petite", "beautiful", "glamour")
                sites[_pre].sort(key=lambda c: (1, 0 if any(k in c[1].lower() for k in _pink) else 1, c[1])
                                 if c[0] in self.OFFICIAL_NEW else (0, _type_rank(c), c[1]))
        site_order = ["aijiao", "teenxy", "lesbian8", "beeg", "porntrex", "xv", "ph",
                      "xnxx", "youporn", "xhamster", "txxx", "hclips", "upornia",
                      "hdzog", "pornzog", "redtube", "tube8", "thumbzilla",
                      "eporner", "pornone", "empflix", "sunporno", "mama",
                      "cb", "sc", "javtiful", "av123", "sexvid", "zbporn", "korean", "porndig",
                      "7mm", "youjizz", "pornyteen", "best18"]  # tv164s10新站排最后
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
                    if gid in ("group|site:7mm", "group|site:mama", "group|site:youjizz", "group|site:lesbian8", "group|site:pornyteen", "group|site:best18"):  # tv164s10新站懒加载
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
            return {"list": self._preset_items(_items, limit=10)}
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
            if tid == "nikia|recommend" and len(r["list"]) < 40:
                Spider._cache[key] = (now - ttl + 60, r)  # tv165s3:薄池只缓存60秒不锁20分钟
        else:
            Spider._cache[key] = (now - ttl + 8, r)  # tv148:负缓存只8秒,空分类很快能重抓不锁死
        return r
    def categoryContent(self, tid, pg, filter, extend):
        Spider._cur_tid = tid  # tv164s6:切站代际,旧站后台备页让路
        if str(pg) in ("1", "0", ""):
            Spider._bg_pause_until = time.time() + 20  # tv164s10:只进站暂停后台,滑动翻页不反复重置暂停冻住下页预取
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
                _deadline = time.time() + (10 if _page > 1 else 12)  # tv165s1:滑动页兜底分类总预算10秒封顶
                if _page == 1:
                    _pitems = ((self._preset().get("groups") or {}).get(tid) or [])
                    if _pitems and self._preset_expired(_pitems):
                        _pitems = []  # tv164s6:预置签名海报过期410黑框,改新鲜抓上游
                    if _pitems:
                        _rtid = _pitems[0][4] if len(_pitems[0]) > 4 else (cats[0][0] if cats else tid)
                        Spider._group_pick[tid] = _rtid
                        _lst = self._preset_fill_porndig(self._preset_items(_pitems), _rtid)
                        self._seed_pool(_rtid, _pitems); self._align_pool(_rtid, _lst); self._warm_next(_rtid, 2); self._preparse_first(_lst, delay=0.8)  # tv165s1:预解析延后等海报齐,不抢滑动备页带宽
                        return {"list": _lst, "page": 1,
                                "pagecount": 999, "limit": 8, "total": 999999}
                _try_t0 = time.time()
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
                    if _page > 1 and time.time() - _try_t0 > 5:
                        break  # tv165s1:滑动页首选分类慢空5秒不再连试同站分类,转圈封顶
                return {"list": [], "page": _page,
                        "pagecount": max(1, _page - 1) if _page > 1 else 1,
                        "limit": 8, "total": 0}
        try:
            if int(pg) == 1:
                for _gid, _items in (self._preset().get("groups") or {}).items():
                    if _items and len(_items[0]) > 4 and _items[0][4] == tid and not self._preset_expired(_items):  # tv164s6:过期预置不用
                        _lst = self._preset_fill_porndig(self._preset_items(_items), tid)
                        self._seed_pool(tid, _items); self._align_pool(tid, _lst); self._warm_next(tid, 2); self._preparse_first(_lst, delay=0.8)  # tv165s1:预解析延后等海报齐,不抢滑动备页带宽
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
                    and (not r.get("_end") or len(pool) <= start):  # tv165s1:Nikia合并池上游假空标_end,本页没货必须强制重试不锁死下滑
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
            if lst:
                upstream += 1  # tv165s1:上游抓空不跳页,下次下滑重试同页(Best18亚洲第2页只有2条,跳页后整站滑空实锤)
            if (r.get("_end") and (lst or len(pool) > start)) or (lst and pc < 999 and upstream - 1 >= pc):
                exhausted = True
                break
            if not lst:
                _empty_streak += 1
                if _empty_streak >= 3 or time.time() - _t_start > 6:
                    break  # tv165s1:连空/慢空6秒封顶先返,不让Rule34类被拦站滑动转圈25秒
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
        if tid != "nikia|recommend" and any("preview_360p" in (v.get("vod_pic") or "") for v in pool):  # tv165s2:Nikia预置条被大海报后置挪池尾翻页重复,定序不挪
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
        _is_fast = tid.startswith(("7mm|", "mama|", "pornyteen|"))  # tv164s10:123AV改候选12张选8齐(旧只本页8张icdn慢必黑)
        _cand_n = PAGE if (_is_l8 or _is_fast or tid == "nikia|recommend") else (12 if tid.startswith("av123|") else PAGE * 2)  # tv165s2:Nikia池定序不跨页拉候选,海报就绪重排致翻页重复实锤
        _cand = pool[start:start + _cand_n]
        _cand_sub = self._shrink_list(_cand, prio=(1 if _bg_warm else 0), wait=(0 if _bg_warm else (2.8 if tid.startswith(("pornyteen|", "av123|")) else (2.8 if _is_fast else (3.0 if _is_l8 else (3.0 if page == 1 else 2.6))))), target=PAGE)  # tv165s1:滑动页等齐封顶2.6,后台备页不等海报不堵锁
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
            self._shrink_list(pool[start + PAGE:start + PAGE * (2 if (_is_l8 or _is_fast) else 3)], prio=1)  # tv164s10:下2页海报预取(旧下3页24张抢滑动带宽)
        if not exhausted and len(pool) - (start + PAGE) < PAGE * 8:  # tv161滑动:剩8页就备下上游  # tv152:剩<6页就备下上游,下滑不撞补页等待
            # tv151:池子剩不到4页就提前抓下上游页,滑到补页点时货已在缓存
            self._bg_refresh("cat|%s|%s" % (tid, upstream), tid, upstream)
        pagecount = max(1, (len(pool) + PAGE - 1) // PAGE) if exhausted else 999
        self._preparse_first(sub, delay=0.7)  # tv165s3:起播1.5目标预解析提前  # tv165s1  # tv164s10:滑动页预解析延后1秒不抢下页海报/列表  # tv164s2:海报齐了再预解析,不抢海报带宽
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
                while _waited < 0.8 and (Spider._pic_running.get(0, 0) > 0 or
                        any(q[0] == 0 for q in (Spider._pic_queue or []))):
                    _t.Event().wait(0.2); _waited += 0.2  # tv164s2:当前页海报没齐预解析不抢带宽
                if gen != Spider._preparse_gen:
                    return
                from concurrent.futures import ThreadPoolExecutor as _TPE
                _l8 = [vf for vf in targets if "lesbian8.com" in vf[0]]
                _oth = [vf for vf in targets if "lesbian8.com" not in vf[0]]
                if _oth:
                    _ex = _TPE(max_workers=2)  # tv164s10:预解析2路不抢滑动/起播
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
                        _t2.Event().wait(2.0 + 0.5 * i)  # tv164s10:非默认画质线延后2秒,点播默认线独占起播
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
        if (("masturbation" in tid and site != "pornyteen"
             and "categories/" not in tid and "categories/" not in (path or "")
             and not tid.startswith(("porntrex|", "sexvid|", "porndig|", "zbporn|", "lesbian8|", "best18|", "mama|", "7mm|")))
            or tid == "teenxy|fingering"):  # tv165s3:官方自慰分类页标题不带词,过滤误杀(Best18 71->2实锤)豁免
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
                ] + [(lambda st=st: _light_tube(st, 1, "Nikia"))
                     for st in ("eporner", "pornone", "xhamster", "empflix", "hdzog")] + [
                    # tv165s2:只留高产站建池(PH/Beeg/YouPorn/RedTube/Tube8/Thumbzilla/SunPorno/PornZog实测0-1条,占并发拖空池子)
                    lambda: _light_tube("xhamster", 2, "Nikia"),
                ] + [(lambda h=h, l=l: self._txxx_list(1, key="Nikia", host=h, label=l))
                     for h, l in (("txxx.com", "TXXX"), ("hclips.com", "HClips"),
                                  ("upornia.com", "Upornia"), ("hdzog.com", "HDZog"))] + [
                    lambda: self._txxx_list(2, key="Nikia", host="upornia.com", label="Upornia"),
                    # tv165s2扩货:高产站翻页(Eporner p1实测18条Nikia/TXXX22/Upornia13/EmpFlix8,旧早出全截断没等到)
                    lambda: self._txxx_list(3, key="Nikia", host="txxx.com", label="TXXX"),
                    lambda: self._txxx_list(3, key="Nikia", host="upornia.com", label="Upornia"),
                    lambda: _light_tube("xhamster", 1, "Nikia WOWGIRLS"),
                    lambda: self._parse_xv(self._fetch(
                        "https://www.xvideos.com/?k=Nikia+WOWGIRLS&p=1",
                        "https://www.xvideos.com/", timeout=4),
                        "https://www.xvideos.com", "XVideos"),
                    lambda: self._parse_xv(self._fetch(
                        "https://www.xnxx.com/search/Nikia+WOWGIRLS/1",
                        "https://www.xnxx.com/", timeout=4),
                        "https://www.xnxx.com", "XNXX"),
                ]
                # tv165s3:定序收集(按job下标不按完成顺序,池序跨重建稳定)+等满不早出截断
                _parts = {}
                for _pass in range(2):
                    _todo = [(i, j) for i, j in enumerate(jobs) if not _parts.get(i)]
                    if not _todo:
                        break
                    try:
                        from concurrent.futures import ThreadPoolExecutor, as_completed
                        ex = ThreadPoolExecutor(max_workers=9)
                        fut_map = {ex.submit(j): i for i, j in _todo}
                        try:
                            for f in as_completed(fut_map, timeout=10):
                                try:
                                    _parts[fut_map[f]] = f.result() or []
                                except Exception:
                                    pass
                        except Exception:
                            pass
                        ex.shutdown(wait=False, cancel_futures=True)
                    except Exception:
                        pass
                    if sum(len(x) for x in _parts.values()) >= 200:
                        break
                pool = [v for i in range(len(jobs)) for v in _parts.get(i, [])]
                pool = getattr(Spider, "_nikia_last_good", []) + pool  # 与上次好池并集只增不减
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
                if len(vids) >= 50:
                    Spider._nikia_last_good = vids  # tv165s3:好池留底,负载下薄池不覆盖
                _end = True  # Nikia合并池一次出全
            elif site == "xv":
                if path.startswith("c/"):  # tv165s3:官网分类页直达
                    url = "https://www.xvideos.com/" + path + ("/%d" % (page - 1) if page > 1 else "")
                    vids = self._parse_xv(self._fetch_race(url, "https://www.xvideos.com/", marker="thumb-block"),
                                          "https://www.xvideos.com", "XVideos")
                elif path == "home":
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
                elif path.startswith("cat:"):  # tv165s3:官网分类id直达
                    url = "https://www.pornhub.com/video?c=%s&page=%d" % (path[4:], page)
                else:
                    url = "https://www.pornhub.com/video?o=mv&page=%d" % page
                vids = self._parse_ph(self._fetch_race(url, "https://www.pornhub.com/", marker="pcVideoListItem", ua=self.DUA))
            elif site in ("txxx", "hclips", "upornia", "hdzog"):
                hosts = {"txxx": ("txxx.com", "TXXX"), "hclips": ("hclips.com", "HClips"),
                         "upornia": ("upornia.com", "Upornia"), "hdzog": ("hdzog.com", "HDZog")}
                h, label = hosts[site]
                if path.startswith("cat:"):  # tv165s3:官网API分类直达
                    vids = self._txxx_list(page, cat=path[4:], host=h, label=label)
                elif path == "new":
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
                if tid == "eporner|madou" and page <= 1 and len(vids) < 24:
                    # tv165s3:麻豆过滤后波动可能只3条,补modelmedia搜索并集(统一过KEEP_MADOU)
                    _have = {v["vod_id"] for v in vids}
                    _txt = self._fetch_race("https://www.eporner.com/search/modelmedia/1/",
                                            "https://www.eporner.com/", marker='class="mb"', minlen=3000)
                    for v in self._parse_tube(_txt, "eporner"):
                        if v["vod_id"] not in _have:
                            _have.add(v["vod_id"]); vids.append(v)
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
                if tid == "porndig|studios/42/javhd.html" and page <= 1:
                    # tv165s3:工作室页官网30条无分页25条封顶只剩5,同站搜索并集补到8
                    _have = {v["vod_id"] for v in vids}
                    for _sp in ("videos/s=javhd", "videos/s=japanese"):
                        for v in self._porndig_list(1, _sp):
                            if v["vod_id"] not in _have:
                                _have.add(v["vod_id"]); vids.append(v)
                if tid == "porndig|studios/42/javhd.html" and page > 1:
                    _end = True
            elif site == "7mm":
                vids = self._7mm_list(page, path)
            elif site == "mama":
                vids = self._mama_list(page, path)
            elif site == "youjizz":
                vids = self._youjizz_list(page, path)
            elif site == "lesbian8":
                vids = self._lesbian8_list(page, path)
            elif site == "pornyteen":
                vids = self._pornyteen_list(page, path)
            elif site == "best18":
                vids = self._best18_list(page, path)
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
        if site in ("korean", "pornyteen", "best18", "mama", "7mm") and page > 1 and not vids:
            _end = True  # tv165s3:上游第2页真空=只有1页,标结束防池子连抓空页转圈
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
        # tv165s3假画质抽验(197条默认线真探):单档随源不标死720,最高档随片标有才真,真多档才可选
        p = page or ""
        if p.startswith("cb|"):
            return [("720P有才真", "720"), ("1080P有才真", "1080"), ("540P省流", "540")]  # master无480档旧线实得360
        if p.startswith("sc|"):
            return [("720P有才真", "720"), ("1080P有才真", "1080"), ("480P", "480")]
        if "sunporno.com" in p:
            return [("480P有才真", "480")]
        if any(h in p for h in ("xvideos.com", "xnxx.com")):
            return [("480P", "480"), ("360P省流", "360")]  # master最高854x480真档
        if any(h in p for h in ("txxx.com", "hclips.com", "upornia.com", "hdzog.com", "pornzog.com")):
            return [("正片单档", "720")]  # embed单文件240~720随源,旧720P假档
        if "aijiaox.com" in p:
            return [("正片单档", "720")]
        if "teenxy.com" in p:
            return [("正片单档", "720")]
        if "lesbian8.com" in p:
            return [("正片单档", "720")]  # 抽12条720x6/480x4/240x2
        if "javtiful.com" in p or "123av.com" in p:
            return [("720P", "720")]  # 单档720分片实测1280x720
        if "sexvid.xxx" in p:
            return [("720P", "720"), ("480P", "480")]
        if "zbporn.com" in p:
            return [("原画单档", "720")]  # tv165s3:主档原画随源;360p文件681秒封顶截断(9/16)删省流线不拿预览冒充
        if "koreanpornmovie.com" in p:
            return [("正片单档", "720")]
        if "7mmtv.sx" in p:
            return [("720P", "720"), ("1080P有才真", "1080"), ("480P", "480")]  # tv165s4:VH服master三档实测852x480/1280x720/1920x1088真档
        if "pornyteen.com" in p:
            return [("正片单档", "720")]
        if "best18porn.com" in p:
            return [("高清单档", "720")]
        if "youjizz.com" in p:
            return [("720P", "720"), ("1080P有才真", "1080"), ("480P", "480")]
        if "porndig.com" in p:
            return [("720P", "720"), ("1080P有才真", "1080"), ("540P省流", "540")]
        if "eporner.com" in p:
            return [("720P有才真", "720"), ("480P", "480"), ("360P省流", "360")]  # 最高档随片,抽15条3条最高480
        if "porntrex.com" in p:
            return [("720P", "720"), ("1080P有才真", "1080")]
        if "pornone.com" in p:
            return [("官网高清档", "720"), ("官网超清档有才真", "1080")]
        if "empflix.com" in p:
            return [("720P有才真", "720"), ("1080P有才真", "1080"), ("480P有才真", "480")]
        if "xhamster.com" in p:
            return [("720P有才真", "720"), ("1080P有才真", "1080"), ("480P", "480")]
        if any(h in p for h in ("pornhub.com", "youporn.com", "redtube.com", "tube8.com",
                                "thumbzilla.com")):
            return [("720P", "720"), ("1080P有才真", "1080"), ("480P", "480")]
        if p.startswith("beeg|"):
            return [("720P", "720"), ("1080P有才真", "1080"), ("480P", "480")]
        if "hentaimama.io" in p:
            return [("720P", "720"), ("1080P", "1080"), ("480P", "480")]  # tv165s4:官方sources三档ffprobe真1920x1080/1280x720/854x480
        return [("正片单档", "720")]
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
        if "hentaimama.io/tvshows/" in page:
            return self._mama_detail(page, _force_play, _bg)  # tv165s4:系列页展开全部集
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
                       ("hentaimama.io", "HentaiMama"), ("txxx.com", "TXXX"),
                       ("hclips.com", "HClips"), ("upornia.com", "Upornia"),
                       ("hdzog.com", "HDZog"), ("javtiful.com", "Javtiful"),
                       ("123av.com", "123AV"), ("sexvid.xxx", "Sexvid"),
                       ("zbporn.com", "ZBPorn"), ("koreanpornmovie.com", "韩国粉嫩"),
                       ("porndig.com", "PornDig"), ("7mmtv.sx", "7MMTV"),
                       ("youjizz.com", "YouJizz"), ("pornyteen.com", "PornyTeen"),
                       ("best18porn.com", "Best18Porn")):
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
            "vod_content": "画质线路：" + _line_names + "（默认第一条，点上方线路切换画质；官网有哪档给哪档，不虚标）",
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
        _aijiao_map.update({"asian": "tag:亚洲", "japanese": "tag:日本", "korean": "tag:韩国",
                            "chinese": "tag:中国", "thai": "tag:泰国", "milf": "tag:熟女",
                            "lesbian": "tag:女同", "masturbation": "tag:自慰", "massage": "tag:按摩",
                            "pregnant": "tag:孕妇", "stockings": "tag:丝袜", "shemale": "tag:人妖",
                            "couple": "tag:双人", "ebony": "tag:黑人", "russian": "tag:俄罗斯"})
        aijiao_path = _aijiao_map.get(key) or _aijiao_map.get(ekey, "tag:" + key)  # tv165s3:英文词映射中文tag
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
            lambda: self._aijiao_list(1, aijiao_path) or self._aijiao_list(1, "tag:" + key),  # tv165s3:爱交搜索首路空换tag路,不静默丢站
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
            lambda: self._7mm_search(ekey),
            lambda: self._lesbian8_search(ekey),
            lambda: self._pornyteen_search(ekey),  # tv164s9
            lambda: self._best18_search(ekey),  # tv164s10
            lambda: self._mama_search(ekey),  # tv165s4:HentaiMama搜索(系列卡)
        ] + [(lambda s=site: job_tube(s)) for site in self.TUBE] \
            + [(lambda h=h, l=l: job_txxx(h, l))
               for h, l in (("txxx.com", "TXXX"), ("hclips.com", "HClips"),
                            ("upornia.com", "Upornia"), ("hdzog.com", "HDZog"))]
        results = [[] for _ in jobs]
        def _merge_search(_res):
            _vids, _seen, _seen_pic = [], set(), set()
            for idx in range(12):
                for part in _res:
                    if idx >= len(part):
                        continue
                    v = part[idx]
                    if v.get("vod_id") in _seen or self._is_short(v):
                        continue
                    pic = v.get("vod_pic") or ""
                    if pic and pic in _seen_pic:
                        continue
                    _seen.add(v.get("vod_id"))
                    if pic:
                        _seen_pic.add(pic)
                    _vids.append(v)
            return _vids
        try:
            from concurrent.futures import ThreadPoolExecutor, as_completed
            ex = ThreadPoolExecutor(max_workers=14)
            fut_map = {ex.submit(j): i for i, j in enumerate(jobs)}
            _done, _t0 = 0, time.time()
            try:
                for f in as_completed(fut_map, timeout=6):
                    try:
                        results[fut_map[f]] = (f.result() or [])[:12]
                    except Exception:
                        results[fut_map[f]] = []
                    _done += 1
                    if _done >= 30 and time.time() - _t0 >= 3.5:
                        break  # tv165s3:预算先出,剩余后台补齐进缓存不静默丢站(旧break丢最慢4-7站实锤)
            except Exception:
                pass
            _pending = [f for f in fut_map if not f.done()]
            _retry_idx = [fut_map[f] for f in fut_map
                          if f.done() and not results[fut_map[f]]]
            if _pending or _retry_idx:
                def _finish():
                    try:
                        for f in _pending:
                            try:
                                results[fut_map[f]] = (f.result(timeout=8) or [])[:12]
                            except Exception:
                                pass
                        for i in _retry_idx:
                            try:
                                if not results[i]:
                                    results[i] = (jobs[i]() or [])[:12]
                            except Exception:
                                pass
                        _vids = _merge_search(results)
                        _cur = Spider._cache.get("search|" + key.lower(), (0, []))[1]
                        if len(_vids) > len(_cur):
                            self._cache_put("search|" + key.lower(), _vids)
                    except Exception:
                        pass
                    finally:
                        ex.shutdown(wait=False, cancel_futures=True)
                import threading
                threading.Thread(target=_finish, daemon=True).start()
            else:
                ex.shutdown(wait=False, cancel_futures=True)
        except Exception:
            for i, j in enumerate(jobs):
                try:
                    results[i] = j() or []
                except Exception:
                    results[i] = []
        vids = _merge_search(results)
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
        exact = [u for h, u in variants if abs(h - want) <= 16]  # tv165s4:1920x1088算1080档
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
                _ev.wait(1.5)  # tv164s10:预解析在跑等1.5秒封顶,超时自己竞速不等龟速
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
            if url and (".m3u8" in url or "master.txt" in url or "_TPL_" in url or "media=hls" in url) and not page.startswith(("cb|", "sc|")):  # tv163:Beeg master无.m3u8后缀漏选档  # tv157:TEENXY_TPL_模板master无.m3u8后缀,旧版漏选档播放器自适应360假720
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
            elif "hentaimama.io" in page:
                u = self._mama_play(page, quality)
                if u:
                    return ok(u, {"User-Agent": self.DUA, "Referer": "https://hentaimama.io/"}, fmt="video/mp4")  # tv165s4:预测直链零抽链起播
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
            elif "7mmtv.sx" in page:
                u, _ref = self._7mm_play(page, quality)
                if u:
                    return ok(u, {"User-Agent": self.DUA, "Referer": _ref})  # tv165s4:VH master选档/SP备用带Referer
            elif "youjizz.com" in page:
                u = self._youjizz_play(page, quality)
                if u:
                    return ok(u, {"User-Agent": self.DUA, "Referer": page})
            elif "pornyteen.com" in page:
                u = self._pornyteen_play(page, quality)
                if u:
                    return ok(u, {"User-Agent": self.DUA, "Referer": page}, fmt="video/mp4")  # tv164s9
            elif "best18porn.com" in page:
                u = self._best18_play(page, quality)
                if u:
                    return ok(u, {"User-Agent": self.DUA, "Referer": page}, fmt="video/mp4")  # tv164s10:终址remote_control.php标mp4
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
        if any(h in page for h in ("best18porn.com", "7mmtv.sx", "hentaimama.io")):  # tv165s4:新站解析失败不拿预览/详情页冒充正片
            return {"parse": 1, "jx": 0, "playUrl": "", "url": "", "header": headers}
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
                _origin = "https://www.hentai4k.com/" if "hentai4k.com" in page else "https://rule34video.com/"
                r = sess.get(page, headers={"User-Agent": self.DUA, "Referer": _origin},
                             timeout=(2, 4), **kw)
                text = (r.text or "").replace("\\/", "/").replace("&amp;", "&")
                # tv165s2:只认flashvars video_url真流(event_reporting2同形get_file返37字节gif假文件,旧版urls[0]误拿播不了)
                urls = re.findall(r"video_(?:alt_)?url\d*:\s*'(https://(?:rule34video|hentai4k)\.com/get_file/[^']+?\.mp4/\?v-acctoken=[^']+)'", text)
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
                _ct = rr.headers.get("Content-Type") or ""
                rr.close()
                if loc.startswith("http"):
                    return loc
                if status in (200, 206) and "image" not in _ct:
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
                             "Referer": "https://www.lesbian8.com/"}, timeout=(4, 7))
                m = re.search(r"video_url:\s*'([^']+\.mp4/[^']*)'", r.text or "")
                if not m:
                    continue
                rr = sess.get(m.group(1), headers={"User-Agent": self.DUA,
                              "Referer": page}, timeout=(4, 7), allow_redirects=False)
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
            elif kind.endswith("-cams"):  # tv165s3:官网结构分类映射
                _slug = kind[:-5]
                _g = {"male": "m", "female": "f", "couple": "c", "trans": "t"}
                _r = {"asian": "AS", "euro-russian": "ER", "north-american": "NA",
                      "south-american": "SA"}
                if _slug in _g:
                    params += "&genders=" + _g[_slug]
                elif _slug in _r:
                    params += "&regions=" + _r[_slug]
                else:
                    params += "&keywords=" + quote(_slug.replace("-", " "))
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
                quality if quality in ("1080", "720", "540", "480") else "720")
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
        if kind == "men":  # tv165s3:官网primary分类
            models = self._sc_models((page - 1) * 60, "men")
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
    }
    def _tube_url(self, site, page, key):
        q = quote(key or "")
        if key and (key.startswith(("category/", "categories/", "cat/", "redtube/"))
                    or (site in ("pornone", "empflix") and key.startswith("cat/"))):
            # tv165s3:官网分类路径直达(youporn/thumbzilla/redtube/tube8/xhamster/rule34等)
            _hosts2 = {"youporn": "https://www.youporn.com", "redtube": "https://www.redtube.com",
                       "tube8": "https://www.tube8.com", "thumbzilla": "https://www.thumbzilla.com",
                       "xhamster": "https://xhamster.com", "rule34": "https://rule34video.com",
                       "pornone": "https://pornone.com", "empflix": "https://www.empflix.com"}
            _path = key[4:] if site in ("pornone", "empflix") and key.startswith("cat/") else key
            _base = _hosts2.get(site, "") + "/" + _path.strip("/") + "/"
            if page <= 1:
                return _base
            if site in ("youporn", "redtube", "thumbzilla", "xhamster", "empflix"):
                return _base + "?page=%d" % page
            return _base + "%d/" % page
        if key and key.startswith("cat:"):  # tv165s3:官网分类页直达(cat:categories/slug),真抓官网分类不拿搜索词冒充
            _hosts = {"youporn": "https://www.youporn.com", "redtube": "https://www.redtube.com",
                      "tube8": "https://www.tube8.com", "thumbzilla": "https://www.thumbzilla.com",
                      "eporner": "https://www.eporner.com", "pornone": "https://pornone.com",
                      "xhamster": "https://xhamster.com", "sunporno": "https://www.sunporno.com",
                      "empflix": "https://www.empflix.com", "pornzog": "https://pornzog.com",
                      "rule34": "https://rule34video.com"}
            _base = _hosts.get(site, "") + "/" + key[4:].strip("/") + "/"
            if page <= 1:
                return _base
            if site in ("youporn", "redtube", "thumbzilla", "xhamster", "empflix", "pornzog"):
                return _base + "?page=%d" % page
            return _base + "%d/" % page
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
        if site == "rule34" and not items:
            items = self._hentai4k_list(page, key)  # tv165s2:主站DDoS-Guard拦IP抓空才走姐妹镜像兜底,主站通时不用
        return items
    def _hentai4k_list(self, page, key):
        # tv165s2:姐妹镜像hentai4k同类KVS站,tags分类20条/页实测;720登录墙只给480免费档
        if key is None:
            url = "https://www.hentai4k.com/latest-updates/%d/" % page
        elif key.startswith("model/"):
            if page > 1:
                return []
            url = "https://www.hentai4k.com/search/%s/" % quote(key[6:])
        elif key.startswith("categories/"):  # tv165s3:镜像官网分类页
            url = "https://www.hentai4k.com/%s/%d/" % (key.strip("/"), page)
        else:
            url = "https://www.hentai4k.com/tags/%s/%d/" % (quote(key), page)
        text, _fin, _st = self._fetch_full(url, "https://www.hentai4k.com/", timeout=6)
        items = self._parse_hentai4k(text)
        if len(items) < 8 and key and not key.startswith(("model/", "categories/")) and page <= 1:
            # tv165s3:镜像薄分类扩词补量(russian->russia实测4->16,korean->korea并集5->6,不混类)
            _alt = {"russian": ["russia"], "korean": ["korea"]}.get(key, [])
            have = {v["vod_id"] for v in items}
            for _term in [key] + _alt:
                if len(items) >= 16:
                    break
                text, _fin, _st = self._fetch_full(
                    "https://www.hentai4k.com/search/%s/" % quote(_term),
                    "https://www.hentai4k.com/", timeout=6)
                items += [v for v in self._parse_hentai4k(text) if v["vod_id"] not in have]
                have = {v["vod_id"] for v in items}
        return items
    def _parse_hentai4k(self, text):
        items, seen = [], set()
        for card in (text or "").split('class="thumb thumb_rel item')[1:]:
            card = card[:4000]
            m = re.search(r'href="(https://hentai4k\.com/video/\d+/[^"]+/)" title="([^"]+)"', card)
            if not m or m.group(1) in seen:
                continue
            title = self._clean(m.group(2))
            if not title or any(w in title.lower() for w in self.BLOCK_WORDS):
                continue
            seen.add(m.group(1))
            pic = re.search(r'src="(https://hentai4k\.com/contents/videos_screenshots/[^"]+\.jpg)"', card)
            dur = re.search(r'class="time">([\d:]+)</div>', card)
            items.append({"vod_id": m.group(1), "vod_name": title,
                          "vod_pic": pic.group(1) if pic else "",
                          "vod_remarks": ("Hentai4K " + dur.group(1)).strip() if dur else "Hentai4K"})
            if len(items) >= 40:
                break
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
            pic = re.sub(r"/img2/s\d+/", "/img2/s420/", pic)  # tv164s10:s420实测42-56KB清晰档,s540 64-85KB+icdn延迟2.4秒整页黑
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
                pic = re.sub(r"/img2/s\d+/", "/img2/s420/", pic)  # tv164s10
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
        if "zbporn.com" in (home or "") and quality == "360":
            quality = "720"  # tv165s3:旧缓存360线改主档完整片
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
                _ct = rr.headers.get("Content-Type") or ""
                rr.close()
                if loc.startswith("http"):
                    return loc
                if status in (200, 206) and "image" not in _ct:
                    return pick
            except Exception:
                continue
        return ""
    # tv162新站koreanpornmovie+porndig:韩国粉嫩正片720单档/porndig亚洲多档
    def _parse_korean(self, page_html):
        # tv165s3:只取主列表,切分页div/侧栏(Longest+Random12条混类跨页重6实锤)
        _t = page_html or ""
        _cuts = [x for x in (_t.find('<div class="pagination">'),
                             _t.find('<aside id="sidebar"')) if x > 0]
        if _cuts:
            page_html = _t[:min(_cuts)]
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
            # tv165s3:官网首页/page/N/同一批74条(静态页不分页实锤),第2页起走tag真分页续货去重
            url = "https://koreanpornmovie.com/" if page <= 1 else \
                "https://koreanpornmovie.com/tag/korean-adult-movies/page/%d/" % page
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
        # tv165s3:/search被CF恒403,已知词走对应官网分类页(分类页能通),未知词才试搜索
        _cat = {"asian": "category/4/asian", "milf": "category/41/milf",
                "mature": "category/40/mature", "lesbian": "category/37/lesbian-1",
                "massage": "category/38/massage-1", "pregnant": "category/46/pregnant",
                "amateur": "category/2/amateur-1", "creampie": "category/24/creampie-1",
                "cosplay": "category/225/cosplay", "romance": "category/195/romance",
                "japanese": "category/4/asian", "korean": "category/4/asian"}
        if (key or "").lower() in _cat:
            return self._porndoe_list(1, _cat[key.lower()])
        text = self._fetch_race("https://porndoe.com/search?keywords=" + quote(key),
                                "https://porndoe.com/", marker="video-item", n=2, timeout=3)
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
        # tv165s3:部分新片是Eporner嵌入(无cdn mp4,亚洲首屏6/23),marker换通用词+embed兜底,抽播41/41
        text = self._fetch_race(page, "https://pornyteen.com/", marker="fluidplayer",
                                ua=self.DUA, n=2, timeout=3)
        files = [u for u in sorted(set(re.findall(
            r'https://cdn\.pornyteen\.com/media/videos/[^"\'<> ]+\.mp4', text or "")))
            if "/thumbs/" not in u]
        if files:
            return files[0]
        m = re.search(r'eporner\.com/embed/([A-Za-z0-9]+)', text or "")
        if m:
            return self._eporner_play("https://www.eporner.com/video-%s/" % m.group(1), quality)
        return ""
    def _parse_best18(self, page_html):
        # tv164s10:Best18卡片80条/页,海报640x360约9.5KB整页并行,时长多5-38分钟正片
        items, seen = [], set()
        for m in re.finditer(r'<div class="item"><a href="(https://www\.best18porn\.com/videos/\d+/[^"]+)"[^>]*><img class="thumb" src="([^"]+)" alt="([^"]*)"[^>]*><u class="b18-dur">([\d:]+)</u>', page_html or ""):
            if m.group(1) in seen:
                continue
            seen.add(m.group(1))
            title = self._clean(m.group(3))
            if any(w in title.lower() for w in self.BLOCK_WORDS):
                continue
            items.append({"vod_id": m.group(1), "vod_name": title,
                          "vod_pic": m.group(2).replace("&amp;", "&"),
                          "vod_remarks": ("Best18Porn " + m.group(4)).strip()})
            if len(items) >= 80:
                break
        return items
    def _best18_list(self, page, path):
        path = (path or "categories/asian").strip("/")
        if path.startswith("search/"):
            url = "https://www.best18porn.com/search/?q=" + quote(path[7:])
            if page > 1:
                url = "https://www.best18porn.com/search/%d/?q=%s" % (page, quote(path[7:]))
        else:
            url = "https://www.best18porn.com/%s/" % path
            if page > 1:
                url += "%d/" % page  # tv164s10:官网翻页/categories/asian/2/实测
        # tv164s10:单路抓不竞速(官网页450KB,竞速抢带宽拖前面站),空了换session重试
        text = self._fetch(url, "https://www.best18porn.com/", marker='class="item"',
                           ua=self.DUA, timeout=8, tries=1)  # tv164s10:官网450KB页实测慢时5.7秒,5秒超时整类空
        items = self._parse_best18(text)
        if not items:
            text = self._fetch_race(url, "https://www.best18porn.com/", marker='class="item"',
                                    ua=self.DUA, n=2, timeout=6)
            items = self._parse_best18(text)
        return items
    def _best18_search(self, key):
        return self._best18_list(1, "search/" + key)
    def _best18_play(self, page, quality):
        # tv164s10:get_file绑kt_acctoken cookie,同session抓详情+跟302到stor终址再给壳子,绝不裸给get_file(裸拉403实锤);403换新session重试
        for _try in range(3):  # tv164s10:详情慢时超4秒,重试3次不裸给get_file
            try:
                sess = self._session(new=True)
                r = sess.get(page, headers={"User-Agent": self.DUA,
                                            "Referer": "https://www.best18porn.com/"},
                             timeout=(2, 4))
                m = re.search(r"video_url:\s*'([^']+get_file[^']+)'", r.text or "")
                if not m:
                    continue
                g = sess.get(m.group(1).replace("&amp;", "&"),
                             headers={"User-Agent": self.DUA, "Referer": page},
                             timeout=(2, 4), allow_redirects=False)
                loc = g.headers.get("location") or ""
                if loc.startswith("http"):
                    return loc + ("&x=.mp4" if "?" in loc else "?x=.mp4")
            except Exception:
                continue
        return ""

    # ===== tv165s4 HentaiMama 动漫站(替换Rule34) =====
    def _parse_mama_episodes(self, page_html):
        items, seen = [], set()
        for m in re.finditer(r'<article class="item se episodes[^"]*"[^>]*>(.*?)</article>', page_html or "", re.S):
            card = m.group(1)
            lm = re.search(r'href="(https://hentaimama\.io/episodes/([^"/]+)/)"', card)
            if not lm or lm.group(1) in seen:
                continue
            seen.add(lm.group(1))
            pm = re.search(r'(https://hentaimama\.io/wp-content/uploads/[^"\s]+-w400\.webp)', card) or \
                re.search(r'<img src="([^"]+)"', card)
            am = re.search(r'alt="([^"]*)"', card)
            title = self._clean(am.group(1)) if am else lm.group(2).replace("-", " ")
            if any(w in title.lower() for w in self.BLOCK_WORDS):
                continue
            ep = re.search(r'EP\s*(\d+)', card)
            ym = re.search(r'<span class="tag">(\d{2}/\d{4})</span>', card)
            rem = "HentaiMama" + (" EP" + ep.group(1) if ep else "") + (" " + ym.group(1) if ym else "")
            items.append({"vod_id": lm.group(1), "vod_name": title,
                          "vod_pic": pm.group(1) if pm else "", "vod_remarks": rem})
            if len(items) >= 24:
                break
        return items
    def _parse_mama_series(self, page_html):
        items, seen = [], set()
        for m in re.finditer(r'<article class="series-card">(.*?)</article>', page_html or "", re.S):
            card = m.group(1)
            lm = re.search(r'href="(https://hentaimama\.io/tvshows/([^"/]+)/)"', card)
            if not lm or lm.group(1) in seen:
                continue
            seen.add(lm.group(1))
            pm = re.search(r'(https://hentaimama\.io/wp-content/uploads/[^"\s]+-w350\.webp)', card) or \
                re.search(r'<img src="([^"]+)"', card)
            am = re.search(r'alt="([^"]*)"', card)
            title = self._clean(am.group(1)) if am else lm.group(2).replace("-", " ")
            if any(w in title.lower() for w in self.BLOCK_WORDS):
                continue
            items.append({"vod_id": lm.group(1), "vod_name": title,
                          "vod_pic": pm.group(1) if pm else "", "vod_remarks": "HentaiMama 系列"})
            if len(items) >= 24:
                break
        return items
    def _mama_list(self, page, path):
        path = (path or "episodes").strip("/")
        if path == "episodes":
            url = "https://hentaimama.io/episodes/" if page <= 1 else \
                "https://hentaimama.io/episodes/page/%d/" % page
            text = self._fetch(url, "https://hentaimama.io/", ua=self.DUA, timeout=6, tries=1)
            items = self._parse_mama_episodes(text)
            if not items:
                items = self._parse_mama_episodes(self._fetch_race(
                    url, "https://hentaimama.io/", ua=self.DUA, n=2, timeout=6))
            return items
        url = "https://hentaimama.io/%s/" % path
        if page > 1:
            url += "page/%d/" % page
        text = self._fetch(url, "https://hentaimama.io/", ua=self.DUA, timeout=6, tries=1)
        items = self._parse_mama_series(text)
        if not items:
            items = self._parse_mama_series(self._fetch_race(
                url, "https://hentaimama.io/", ua=self.DUA, n=2, timeout=6))
        return items
    def _mama_search(self, key):
        text = self._fetch("https://hentaimama.io/?s=" + quote(key),
                           "https://hentaimama.io/", ua=self.DUA, timeout=6, tries=1)
        items = self._parse_mama_series(text)
        if not items:  # 搜索页卡片结构可能不同,兜底抓系列链
            seen = set()
            for m in re.finditer(r'href="(https://hentaimama\.io/tvshows/([^"/]+)/)"[^>]*>(?:<img[^>]*alt="([^"]*)")?', text or ""):
                if m.group(1) in seen:
                    continue
                seen.add(m.group(1))
                items.append({"vod_id": m.group(1),
                              "vod_name": self._clean(m.group(3) or m.group(2).replace("-", " ")),
                              "vod_pic": "", "vod_remarks": "HentaiMama 系列"})
                if len(items) >= 20:
                    break
        return items
    def _mama_direct(self, slug, quality):
        # tv165s4:直链零请求预测(实测与官方sources逐字一致),不绑cookie/IP/Referer
        m = re.match(r"(.+)-episode-(\d+(?:\.\d+)?)$", slug or "")
        if not m:
            return ""
        series, n = m.group(1), m.group(2)
        q = quality if quality in ("1080", "720", "480") else "720"
        _dir = series[0].upper() if series[0].isalpha() else "No"  # tv165s4:3D等数字开头系列在No目录(实测)
        return ("https://gdvid.info/hls/output/%s/%s/%s/mp4/%sp/%s-%s-%sp.mp4"
                % (_dir, series, n, q, series, n, q))
    def _mama_ajax_play(self, page, quality):
        # tv165s4:3D等特殊命名预测直链404,走官方ajax链兜底(慢,仅特殊集)
        text = self._fetch(page, "https://hentaimama.io/", ua=self.DUA, timeout=6, tries=1)
        pm = re.search(r'data-post-id="(\d+)"', text or "")
        if not pm:
            return ""
        ajax = self._fetch("https://hentaimama.io/wp-admin/admin-ajax.php", page,
                           ua=self.DUA, timeout=10,
                           data={"action": "get_player_contents", "a": pm.group(1), "i": "5"})
        im = re.search(r'src="([^"]*dt_embed[^"]*)"', ajax or "")
        if not im:
            return ""
        embed = im.group(1).replace("&amp;", "&")
        if embed.startswith("/"):
            embed = "https://hentaimama.io" + embed
        etext = self._fetch(embed, page, ua=self.DUA, timeout=6, tries=1)
        files = re.findall(r'\{"file":"([^"]+)","label":"(\d+)p"', etext or "")
        if not files:
            files = [(u.strip(chr(34)), "") for u in re.findall(r"https://gdvid[^\s<>]+", etext or "") if ".mp4" in u]
        for u, lab in files:
            if lab == str(quality):
                return u.replace("\/", "/")
        return files[0][0].replace("\/", "/") if files else ""
    def _mama_play(self, page, quality):
        m = re.search(r"/episodes/([^/]+)/", page or "")
        if m:
            u = self._mama_direct(m.group(1), quality)
            if u:
                return u
        # 系列页/特殊命名兜底:抓系列页第一集预测
        if "/tvshows/" in (page or ""):
            text = self._fetch(page, "https://hentaimama.io/", ua=self.DUA, timeout=6, tries=1)
            em = re.search(r"/episodes/([^/]+-episode-\d+)/", text or "")
            if em:
                return self._mama_direct(em.group(1), quality)
        return ""
    def _mama_detail(self, page, _force_play=False, _bg=False):
        _dk = "detail|" + str(page)
        _hit = Spider._cache.get(_dk)
        if _hit and time.time() - _hit[0] < 1200:
            self._preparse_lines(_hit[1], force=_force_play, only_first=_bg)
            return _hit[1]
        text = self._fetch(page, "https://hentaimama.io/", ua=self.DUA, timeout=6, tries=1)
        title = Spider._title_cache.get(page) or page.rstrip("/").split("/")[-1].replace("-", " ")
        t = re.search(r'property="og:title" content="([^"]+)"', text or "")
        if t:
            title = self._clean(re.sub(r"^Watch\s+", "", t.group(1)))
        pic = Spider._pic_cache.get(page) or ""
        if not pic:
            pm = re.search(r'property="og:image" content="([^"]+)"', text or "")
            pic = pm.group(1) if pm else ""
        eps, seen = [], set()
        for m in re.finditer(r"https://hentaimama\.io/episodes/([^/]+-episode-(\d+(?:\.\d+)?))/", text or ""):
            if m.group(1) in seen:
                continue
            seen.add(m.group(1))
            eps.append((float(m.group(2)), m.group(1)))
        eps.sort()
        lines = self._quality_lines(page, text)
        if eps:
            play_url = "$$$".join(
                "#".join("EP%s$https://hentaimama.io/episodes/%s/|%s" % (n, slug, q)
                         for n, slug in [(("%g" % e[0]), e[1]) for e in eps])
                for _ln, q in lines)
        else:
            play_url = "$$$".join("%s$%s|%s" % (n, page, q) for n, q in lines)
        _line_names = "/".join(n for n, _q in lines)
        _res = {"list": [{
            "vod_id": page, "vod_name": title[:80],
            "vod_pic": self._detail_pic(page, pic),
            "vod_remarks": "HentaiMama " + _line_names + "可选" + (" 共%d集" % len(eps) if eps else ""),
            "vod_actor": "",
            "vod_content": "画质线路：" + _line_names + "（默认第一条，点上方线路切换画质；官网有哪档给哪档，不虚标）",
            "vod_play_from": "$$$".join(n for n, _q in lines),
            "vod_play_url": play_url,
        }]}
        self._cache_put(_dk, _res)
        self._preparse_lines(_res, force=_force_play, only_first=_bg)
        return _res
    # ===== tv165s4 7MMTV 真人站(替换PornDoe) =====
    def _parse_7mm(self, page_html):
        items, seen = [], set()
        for m in re.finditer(
                r'href="(https://7mmtv\.sx/en/[a-z\-]+_content/\d+/[^"]+\.html)"[^>]*>'
                r'<img class=\'lazyload\' data-src=\'([^\']+)\'\s+alt=\'([^\']*)\'', page_html or ""):
            if m.group(1) in seen:
                continue
            seen.add(m.group(1))
            title = self._clean(m.group(3))
            if any(w in title.lower() for w in self.BLOCK_WORDS):
                continue
            code = re.search(r"/([A-Za-z]+-\d+)\.html", m.group(1))
            items.append({"vod_id": m.group(1), "vod_name": title,
                          "vod_pic": m.group(2).replace("&amp;", "&"),
                          "vod_remarks": ("7MMTV " + (code.group(1) if code else "")).strip()})
            if len(items) >= 20:
                break
        return items
    def _7mm_list(self, page, path):
        path = (path or "reducing-mosaic").strip("/")
        if path.startswith("cat/"):
            _parts = path.split("/")
            _kind, _id = _parts[1], _parts[2]
            url = ("https://7mmtv.sx/en/%s_category/list/index.html" % _kind if page <= 1
                   else "https://7mmtv.sx/en/%s_category/list/%d.html" % (_kind, page))
            text = self._fetch(url, "https://7mmtv.sx/en/", ua=self.DUA, timeout=6,
                               data={"id[]": _id})
            return self._parse_7mm(text)
        url = "https://7mmtv.sx/en/%s_list/all/%d.html" % (path, max(1, page))
        text = self._fetch(url, "https://7mmtv.sx/en/", ua=self.DUA, timeout=6, tries=1)
        items = self._parse_7mm(text)
        if not items:
            items = self._parse_7mm(self._fetch_race(
                url, "https://7mmtv.sx/en/", ua=self.DUA, n=2, timeout=6))
        return items
    def _7mm_search(self, key):
        # tv165s4:官网搜索须带search_type(缺了返空壳页实锤)
        text = self._fetch("https://7mmtv.sx/en/searchform_search/all/index.html",
                           "https://7mmtv.sx/en/", ua=self.DUA, timeout=6,
                           data={"search_keyword": key, "search_type": "searchall", "op": "search"})
        return self._parse_7mm(text)
    def _7mm_embeds(self, page):
        # tv165s4:详情mvarr三服AES解密,38_1=VH主用/42_1=SP备用,弃28_1(DO被CF拦)
        _ck = "7mmembed|" + page
        _hit = Spider._cache.get(_ck)
        if _hit and time.time() - _hit[0] < 600:
            return _hit[1]
        text = self._fetch(page, "https://7mmtv.sx/en/", ua=self.DUA, timeout=6, tries=1)
        if not text or "mvarr" not in text:
            text = self._fetch_race(page, "https://7mmtv.sx/en/", ua=self.DUA, n=2, timeout=6)
        key_m = re.search(r"argdeqweqweqwe\s*=\s*'([^']+)'", text or "")
        iv_m = re.search(r"hdddedg252\s*=\s*'([^']+)'", text or "")
        out = {}
        if key_m and iv_m:
            import base64 as _b64
            for mm in re.finditer(r"mvarr\['(\d+_1)'\]=\[\['[^']+','([^']+)'", text or ""):
                sid, token = mm.group(1), mm.group(2)
                if sid in out:
                    continue
                seg = (text or "")[mm.start():mm.start() + 900]
                bases = [b for b in re.findall(r"'((?:https?:)?//[^']+|/[^']*(?:play\.php\?id=|/e/|/v/)[^']*)'", seg)
                         if "freedownload" not in b and "download" not in b]
                if not bases:
                    continue
                try:
                    ct = "".join(chr(int(x, 13) ^ 29) for x in token.split("n") if x)
                    dec = self._aes_cbc_decrypt(_b64.b64decode(ct),
                                                 key_m.group(1).encode(), iv_m.group(1).encode())
                    eid = re.sub(r"[\x00-\x20]+$", "", dec.decode("utf-8", "ignore"))
                    embed = bases[0] + eid
                    if embed.startswith("//"):
                        embed = "https:" + embed
                    elif embed.startswith("/"):
                        embed = "https://7mmtv.sx" + embed
                    if embed.startswith("http"):
                        out[sid] = embed
                except Exception:
                    continue
        if out:
            self._cache_put(_ck, out)
        return out
    @staticmethod
    def _unpack_packed(text):
        out = []
        for m in re.finditer(r"eval\(function\(p,a,c,k,e,[rd]\)\{.*?\}\('((?:[^'\\]|\\.)*)',(\d+),(\d+),'((?:[^'\\]|\\.)*)'\.split\('\|'\)",
                             text or "", re.S):
            try:
                payload = m.group(1).replace("\\'", "'")
                radix, count = int(m.group(2)), int(m.group(3))
                words = m.group(4).split("|")
                digits = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
                def enc(n):
                    return digits[n] if n < radix else enc(n // radix) + digits[n % radix]
                d = {enc(i): (words[i] if i < len(words) and words[i] else enc(i))
                     for i in range(count - 1, -1, -1)}
                out.append(re.sub(r"\b\w+\b", lambda mm: d.get(mm.group(0), mm.group(0)), payload))
            except Exception:
                continue
        return out
    def _7mm_stream(self, embed):
        text = self._fetch(embed, "https://7mmtv.sx/", ua=self.DUA, timeout=4, tries=1)
        if not text or ("hls" not in text and "eval(function" not in text):
            text = self._fetch_race(embed, "https://7mmtv.sx/", ua=self.DUA, n=2, timeout=4)
        for t in [text] + self._unpack_packed(text):
            m = re.search(r'"hls4"\s*:\s*"([^"]+)"', t or "") or \
                re.search(r'"hls3"\s*:\s*"([^"]+)"', t or "") or \
                re.search(r'"file"\s*:\s*"([^"]+\.(?:m3u8|txt)[^"]*)"', t or "") or \
                re.search(r'(https?://[^\s"\'<>\\]+\.m3u8[^\s"\'<>\\]*)', t or "")
            if m:
                u = m.group(1).replace("\\/", "/")
                if u.startswith("//"):
                    u = "https:" + u
                elif u.startswith("/"):
                    u = re.match(r"https?://[^/]+", embed).group(0) + u
                return u
        return ""
    def _7mm_play(self, page, quality):
        for _try in range(2):
            embeds = self._7mm_embeds(page)
            # VH主用/中文37服/SP备用;master自己抓选档(ok()1.2秒封顶对这些图床太短)
            for sid in ("38_1", "37_1", "42_1"):
                embed = embeds.get(sid)
                if not embed:
                    continue
                _ck = "7mmstream|" + embed + "|" + str(quality)
                _hit = Spider._cache.get(_ck)
                if _hit and time.time() - _hit[0] < 600 and _hit[1]:
                    return _hit[1], embed
                u = self._7mm_stream(embed)
                if not u:
                    continue
                if "master" in u:
                    _mt = self._fetch(u, embed, ua=self.DUA, timeout=4, tries=1)
                    if "#EXT-X-STREAM-INF" in (_mt or ""):
                        u = self._pick_variant(u, _mt, quality)
                    elif "#EXTM3U" not in (_mt or ""):
                        continue  # tv165s4:清单拉不到的死服跳过换下一个embed
                elif u.endswith(".m3u8") or ".m3u8?" in u:
                    _chk = self._fetch(u, embed, ua=self.DUA, timeout=3, tries=1)
                    if "#EXTM3U" not in (_chk or ""):
                        continue
                if "/stream/" in u and re.match(r"https?://[^/]+", u).group(0) ==                         re.match(r"https?://[^/]+", embed).group(0):
                    # tv165s4:hls4清单绑embed session cookie,壳子裸拉403,走本地代理同session转发
                    _proxy = self._proxy_base()
                    _sep = "&" if "?" in _proxy else "?"
                    u = "%s%surl=%s&type=pd&ref=%s" % (
                        _proxy, _sep, quote(base64.b64encode(u.encode()).decode()),
                        quote(base64.b64encode(embed.encode()).decode()))
                self._cache_put(_ck, u)
                return u, embed
            Spider._cache.pop("7mmembed|" + page, None)  # 抽链空换新session重试一次
        return "", page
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
        # tv165s3:只取主列表ul,切页头菜单卡+底部推荐区(跨页重9-10实锤)
        _t = page_html or ""
        _starts = [x for x in (_t.find('id="videoCategory"'),
                               _t.find('id="videoSearchResult"'),
                               _t.find('id="moreData"')) if x > 0]
        if _starts:
            _st = min(_starts)
            _ends = [x for x in (_t.find('class="sectionTitle', _st),
                                 _t.find('id="bottomVideos"', _st),
                                 _t.find('Models With New', _st)) if x > _st]
            page_html = _t[_st:min(_ends) if _ends else len(_t)]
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
    def _txxx_list(self, page, key=None, asian=False, host="txxx.com", label="TXXX", cat=None):
        _capped = host in ("hclips.com", "upornia.com", "hdzog.com")  # tv158:三站最新池95%恰8:00封顶
        if cat:
            url = ("https://%s/api/json/videos2/86400/str/latest-updates/60/categories.%s.%d.all...jsond"
                   % (host, quote(cat), page))
        elif key:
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
