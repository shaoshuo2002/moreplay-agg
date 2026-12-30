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
    variety = [c for c in cats if "综艺" in c[1]]
    pool = [c for c in cats if c not in variety]
    a = [c for c in pool if any(k in c[1] for k in asian)]
    b = [c for c in pool if c not in a and any(k in c[1] for k in beauty)]
    rest = [c for c in pool if c not in a and c not in b]
    return [("nikia|recommend", "Nikia·推荐")] + a + b + rest + variety
_OFFICIAL_B64 = "c-oA;+mkI<edqbFWcZ=S4)+d_1VZXJovKq+N2)rfT)WOGpkso_y>r#xsmh(1<fZo66+Cb;O^<EOrF$@AH-QZyK&FihLLgxbL|C3zEIk3;FGYC9Ju#mCA7-tU>+-v07U4!Mee?6pot4*h`K{mY-~QX*>69v;?mn~ZJ2hM7P0{|&zfOMV{QmuiAOFPPzq6;+-}xW^brP_3nm4;y-M4M75P4)aB&T}A4jIa{>zlOb@($q-2RS)6I^^5sx~d9uAP}EN6~UdV+Z^q9K1iKv5c$jtvu9qM?Nr(z+RDi%tPJsGziHQ1N6v-S5SJ-cck8A~J4o(F6~dS4GEedOJ+Km?uGH)@-Q>j%lU9M`sz}=wUxh;_p-Wb6)F#c;tgf08T{5=;(VJXf+Nw+&^y?>4g>apg9k~xqorEyeT&iU^)5nI;K~7$3WqeU(bmz`-ugdU&G<lYnD~O&A3c6d=)2`Z~9iE&2w#?J(&n!RmQk$pcr!J~ZTF#z()_@;>l4q)F|Nb4j383?;s6LgJ*{4p@R^Q5twA1Hj_S|#GWFX)<R_#LXW%lgzh;lOA`KSB5>Gbi>K8n$>0m5CiywXxTd-eqk`wj3fd@y_Vxfk(Y_5g0*q@C)U+4CR8%pgOsOpDnw<Q$d$ULKJ7$=U4LXUVT=5uNdN_RL4fnT7|vSZrq>eFg#d?p*-jUjC`MdfMxwc^)6ly&O@iPnq9(_9KK@CHVIYxTnwC>^V*vouKCZrOzls<9lsDi*$MAZ>$ev+H68-RqBWJSxOldW7}7&#q61nQqIT_Z2D4l`sMyCA)OA;y>#=bQ~i>deH7nFT2G7)(MF}4I#;ug;N$c<MEm7cRb=`seGH?6{-L9)+vb<pVc)c~XUJi|7qA5n)F!Jode8Vz8)V4o4}y7`o*}oj(;=x3N@bsVTz_hK;m%&b_ujBQd0Z#(g>0>dX}MbH|IMDqcf8jTS}T3uKmRcT)(YM<56aBEEndL88&rhpk6mLwB(rBfM%b_k7*5Q$SIwToXLnE`mKT@$>xdz(0pw9$D1Bk^b7w^WovCcC(roq|K9f!c;JJQH&z`~0lF<gFUVmnpcK_z1FWO%-x8u5Bm`hl$R1+?uqdxWmg7iDOO;-vb&kV;C7~6D7j&u9UMC3=vPnx%SqVKV^z<ZRi6ABGCM}+JP9TCH05{TzNd~iC)z()}f-@5)d@E`wDlP>TnM4RuWi(Q-R7eSN!?lUj^{_o+V#i)Pr`cwE3d<yTWbzWx4`C29Or7Hc+>`x<R;hWcAHAd{`{@v)17Z?)Xw0<w-p!3##9{8oeR|39a!!1II_-^&chcTk}!EUq<<NM-XliuV-c!vGKkfUz$E^pU(N91gy7kIcNnCY*sbbAt?Li|g6Y135|IhYR<1iU8w58*#*PZesRk9mhL#dCxzs#d=}_tM(5mdItpmt(KepOM10s_^gPyBB|N9P{i)$j=U68oVEJ7T~ufTsU$XZq#y3-y!&#>{tDwP|2yj`MX9qczlQ7UsNSNVIReR-Tl6)@U_Et<o&11qHptSau1MmBvUWqT^%Te|N4)T+je;2C6Ag_+HUagy+A;I=e|hZ+5CQb5#P86jVj5>Cil`oUy_se!VCCf9O^GL`IQ$wObGaC_D6!x-l1wX<XL?d@8w8$1L%9<*=GpSWXq}{w<-Q1_OTAP;S0YN_aeTz9&{;t$vjIxi}921uR3|IPx^M*7ip86kniv_<S*1<z9hE=CLZaw-Y2TQTnXP9{G<9F+mRDazSU_HdVv1GpQ8kM7d=ZJ)l<`@rMJh6gsHNne)o}g8b%&HA@3g2s#p}{yu3)x+?moBiX1F?f$6qVauga%{$R;&D)ZtgQgT|JC3`Ymkd7SD^B*Hjzgj1{Q$?OG+;FiYGQy?&C~4s6w?@G~($A8UFoL~EsfxGGK7!A<8359a^Ri1@aw^D4o$EJrojk&~^>fcrCa*h{w&W>!9`EWr?esTPUnJebBhSh6_#r=EH%hgd!e;~jY8;jDf8z`I_nzn$?`3Yjq*Y%Rq@DH5b1%y9NtLOB>=^&>lU$!R)_lR|_d+d}srvxz^v`SEaB5XGyANH4*0{FlhuyeX8=bj|VY@=6V=u~{jcd|F3u@*whZ(fo%?j7Rhd!a{&)luKL1%s#Gg#?;%YC{RF!RHi(PsJvaX3?S+5QDH#a1jgg~1`@!b3*PWd_Ia-}KB2W~@M_Q`6aiaO{0>)^t1&8+sy)T`aZ;4P6aR<|{Xj7-86#kPMmWMo>rWTSyjmrEy<FungS{;&I}LXXtVu2k3=JyzPJxL+q4rhwG0Z2kfJ8N9dg(5AL%FF4q^qCfGsY9(sb$=VPSn#UL8?Y?x!|IyKONIy!=*WseT(_i#t(@*ofH2ys_c6pCDty+MN?Q^6PeL)c6DN!;nXNXUlzP2A&pOvnOzQG#RWKw$^yR53?p`${$FDnaj9Pm1kE={{1e$o+cXizA<@I1>{;QcfFjnC=n6Lw`wN&8xc_I!f5Xx=@1I_MWgUcBq6eF28S4|B5??t`#zX-WKO=M+@Px>&57m?@~bn?q_k&(8WRy(CgxSqZN!>MW)xTdj@&bWfL5(w}vgS3&%b9VL93#<CJb<<(M5Lna@FQ51LpnP-r39-W_fr#SS0mbyttHI8Fvh<}1@ngLLe+@wV5{VMC2B(1(-wj^U&4)Y^6B5D&X|+)>r0S3BG0-FmjQjdo-nHYXQ)Gi=if`?<zO-y0NKpSB~2o1L+5$oR(f3ZVh@6a~jHppG42kexexXAoIX4^i;w&LJ@vWu!@}J7brwFNPYWtdk~KL)QyCagU6*XKh~$zuV89HsT0<GUUNMHSTg#$<YvcZH&EkU9fbRM#a9+KYPh<9odQNoFOmlunCT))2&bGR(djQN~UkAof)ptuS(h!0K+(m-kd!0&4O;-Zx*_xSfnF;!t(&IZlUCb{UB&1T_MRD`Zdr8x;B!>_imsic5ozz>$gBd=(>n}?2I4}>W_>VLktZuf*2af2pjasire&}H#WSH6Slo2A8HyyCutpv-q=7!PTocq-Lc_{+_3E`-lVR5hwjhN#FHJkm4}_Ip(j5Xq3wpB3($NMeW3-1Y@iV*x_mnhnPO8;@_@DzbfM;x?29cZY=n&{$r)QM&<7hXlFPS6peHs*Bu8wKKo4w`jJP_<G<8GEZ4I=8k>-Z9H}EotyFl-8@lA@q#OP(pKF0D6;P)8&@h4e)8~ea3;ENwj-E`^th5C&9|M4e7w_(n;$i5fU1V<5r2ah6B3m8NU4m5~J4QvcC*n}}eYQ{r|!AXY@nGJjcqX~ZinFkI9MiU+iq$dCM3w-?aG1Lw1MKlcUQPh1Q19?yXw+x1Xy~x6WJ%RV1Qe=qVQNh8^KK_6*M;vjB4mje*3~|6M8sLB%Gr-StwBT<uH^t#L;DN(!%o0E4(E-2X)BuLif&mSoaYM`QI5dLB46v0DEx3umOtE<oExc{OZD{xmSjq4iGlJ2x=t84s%o5um(E%GE+z`gjfB}r1QG+;i7OZ1KXLK)c<Sdx+$QgSv$APo>T80B>%;4Hpkq(V2j^YLtu&~w?_xe#Y;EJPW{QJUhRn+QYhS1`QJZNq)+&8r%9otzHh9hQy$0KIU5(dno0SuTi+>e(<I*yl77&Q3;j@o<N5Zijd0ULVEf*+2fk>?_gl|>Ycl~J4wl?4wQD&x%n-{u6ZfY{)qxNmF*IJPuddm*$kV?zNnF$KJ1^w^sajCw^Jj(RbJ*bt50kya?*%{B2|k2RM3kQZnr#UU?>gO+XJQL~mC!hjbrfB`RN0OMWJfyTSI#SM1>J`8uURu^t#$95NMU~?yITmvI+SyNjW;|Pv(tH>}M=86V9%*9Nu-5&YTM!Ph~6>KAeTx=h4j4N8<7#BCtAuiw(hPbGojBo|>_z0KY{DSG%kZ~;|^C7JOgPw*%Q9mPstcT%np??ugxM$%Uv|j;mII8AgGN2Y&*pu)u?ngv8j=2pW9BvCx7-Sn5FuoQM*S+va=v+j^54;UT9CM36=uUVBb|w%PM&u$02IC+}PB9sMi)8FJcoKFR02sRq9)z6*0HRSmhmrw20LSh@U}5I~pkRd0k!Wx)fS^0zK-3w4U`uWn)Cm9}8YFZm86S)=7!`D=FdztU)Z7mi(%1(E(9HKVYUBeH3^6(qjV=N(H0uKhmk<U}Y|cB&SYtlARa3cdnzP&=1p2!2Bb@F{6$du~LWVRw%11MS$G5x#9oyaTWl8S}JjxltIJW6HIIJ15Fqr8mFpe1@*s^vUZdU^|w5UA@+S35@Eoo21c65Z`py`0&@lpVSQBqH$0n&)V`^`@-gUz9(>=DpTju>enJC?PN;b$w1#`>=o7>Es67=9ffF!CC|YjM2QebC@gE5tfN@s|N;`FaetdjTj9y*kg>s4K8vL*CEr!jH9Y;fAktY~Mx<j@b?z9<BvoXwe1`v}Xb6o24F$jZ*OGCPTjN<IP8VfkU@95o`Wig5p3hAmJErY!kp{r=v-u6Tp6$*m0q;84;<O>F|+8Ch*4QrMJMwB?M`+GVns9GWtk!(wRmZlgdoDs>a6I!r|-tgHDI9Ar2apfp$$wuvU{e!a`+giyN4&)aMcZ%tNEJoUHYmzr*P1ATbm-SOZR*tjIE~ltVaJJcrPj0|4Pc9yvq98#M5KVKhSALTJPd+SpEAb2s8z7-QQF+4cP7Y=m_U;DG8T@EDm5pYw?B&rinKeC3zvM|@~FPdI!78d*#edcwmlzHdyAdSZYr@W23DgvTa$q+uf*!Lb=0Vb~ByFlb#z8nv$x9$VOvhHY#JgT`}!QS%wWxRDzTw3&-cprIQbP8>P)pv4<4gEs02O<&*ujb8|7)v~MbeZN0Q0%}^rGtyKBHo373cX65G!#YTXLyE21$boh(LUVq}P}>&4Rn^hE@?g+L&g5m)#Fh*2G_c764bOl0vc?ZqSU(K0Rk}maVY(YRf>lv9yLDCITjnsR++Z5TGyPy<gHg?@qLH5gt>)lC?Pd(emNTFSaqI`O*)t!0;lnld>{~h+wn!fOcW6gg8iml%1dphd#tz44UqKEhj(R#(5Q9-9(B@PiXw0*K;l5Sd{93hy4>GrWI%JcH{2z=Qb*|e(rE2pO;Sanz>Oy@L;0yX_L&tYoKoiGEW4uXffanLu2P15Cd6_Tqz8?(|M~iIc`jn9^G6mLBBHZ<%BCCb5qv*S=BCpIxPUFq8bc^3kr!QR`3Yh-awoCC&PrWGM*ZdaHU8IpCjy<IagT4|(K_@7%t{XJ6^R`e5Kh|@rhz-L{wPCG7t&Qy(b#{OWcXzO*&-8;&TDD%~_|~@Z2|kFN4kN4qH6#8b2amd5(cslFm+ON?L+FJ;>?2qF`adr8XE*V~6Oisp7YdZ$D12!jqb<w`x@^JXI&CAzf8Fo{djeb0M%1q!HzMNRLZx5i_^4Fi<s?{iA0^!}$4O9`L4O0bsotAHhV!5@!*#B@GTl(elPELGB3%rx??B(P3I|o%cll*sU^uAEurxUvhC#1@?>UXbeTR=ZCXj;|nmP$AP2~a%Za%~&p4%aln-NLsn0XExW3L)`V6Pfq+dLzeHP0jrcclSNyVB6+a^Z!pPq6W9c*y2^;E}fq17im~kgx-eP<A3u<rCPh(`$v#$$XGFsxL%|cRC*=j-vj5#OW$<Xfe6e5FC=LAq>t}MHbIkK|^2Wx{bX-_+zIrI5Z#w3L1_O{MfUEvjW4?%hj5^NM0Hwjuwlwq;H*<yeQ!27H7B<Ilj>wmK66Q$K9YtL}L;ngykDWxO^krj()-~axrNU!dChtnwMmsK^--)69II=wAm4Qvy-sSbn})3bt1=Ge6PpkM;L;0zYr#=sfekoW*glqTr<~sm7LfO+}5oN#g5;L9PhK7z3*P~qJWzep#-*)gz9EP!LCu1Ws7JK@kPjSML&^V7A(uFrm8l?;6wp0SB37lwd<TXqAr-|@rVaPuIjy1x|#+Pj@OA2-s<K@O7TJD_yXT1_ZCYD+F~fA3xkjwjEq#)Zp3EFa!s2kOX=@c8UM4LCcq{^*{oZuSvw>s!!|j68QMXyqPN{Wr*Sx6%@$R)Ait8Yl6zJa4a*|$7{6yk5%(jn2nSiy5UyVz<nA0K0d2Z<mhK4bL;;UOvjB%fvlzcgn?@0O&^T<<V<I#r%*0@|^^?7Tb)ty7;U+}KL{1QP34S9Pa{FQ|+b#Os^zjKDb-`5R*X*A1qJW2?YCyxRa|o_T3+tX$1hA!CD`H(&(BHO_fc9lZNTUcKxy>r+4r|Dps!2s?NgwG!lF%4V18J0*4;k`|{NYxSKtFU0QIHZ1!Eq`9&?v7T#yk3y4H8G=tV3i`GC%|utCW3C?*&ybkkj0^BGm0D)=3w)?>axe3|J@fK4!WxnW4$i?gdpcsG_SB<p)v3_2;7$ej(_BsZ51qa-xLOCf?p431~yOMudEH76d_JM+En)bw^k$adbhrg#^Jsu85M1kkD{h;t%$o5jeJ1DeKAYc~QbuQ>c`_efNManDRo=%jPrz?iUO4R}K<Kb$4Wg-&uQuBn+_V20Uqo?>S9|S%YUUsDeSI*Ytz2=S69>N4JhLI@)730qz%s?1ir<h~0~%(<HdsEZCD2RKc*xmo1^KB%yG^6!Ik3C^D59J>7#Opk$b=l7`5trd8yr8YBU2yL86;<$Fd?&g8E7vg%38dCw{mxT5ctL6XqApcl|e0=o6t&H%fOxy}&W(8k?fBR1|dc(bG6jr81s>21KGB(Vt3H#r^4*z=-*>vkWzH@zs~ZJRZ!ZRslsZV+rc_SPFDVZ3!gkH#tj7^d(63e)0ZxZf=3F?&(K$>Y&)L}-?m!XSmFlLzJ4AO#2{fDVwW7s1Unxl63VL7T}Jfgrap0J9XIvi&rZpmM1QRxXtY(x&15APK1XAd^e5??sNIIwa9R3Xvd-?vLOB)qSf7U_(Cb`*|aM)-5>G&Cx4PC+9}ymJs?8aS-}}(ba0F+mGZuv>#=`QWOL(3JEihJNqi^M_IP8_ws&F1p^sk-WSK0U3?20UUh*j@+hku6hpl{CpFxKc^6@qRXEsp<jL8$3Io-$PxT*7UzYcy%q^>3&EBr}y~y!RZvGrhJ57Kq0t$D!Vr{nja+6J!tAaks_npS!5T74e5TTFIw&VSd`(EUDx6Z4Y@j>MVu;MrJXvHtWL*j76lXT+9!2i^zBY*1Cx~TGwG&S!BRWNjo+R#H8G(N#-y8U^_dJhLcmrOZ%?qGc;j9w`|eRZJKq!VYaVnHWB#{wc44I$frh53vT+!0WC)%&F%ky1*;{Gu=bf+`mnrHx`(bOobqJOpKkhv+5Q<)yU0oOWIha<T7vnZHUOje|jw=A+q{`M_xc+_as(_~c$ZFmiG(PH$c69hLMNI8B22eTy>YLs<9x$Z=am0M*lcK`*ZtIbK!x$viNEgmrWj)x|SPaI;i&uU3*!{Vt@aYNgXv^^K2l0k9J}-l*kOL52wryeQ!%`QV|_1PIL)8S*?BB#!ocitnHwnclnXi$b@XuSuuoK+C$-d@Xfr!s;kMi}UcSbhV-fa_BSxCTICDmCi6+bp=pVX#wFi-D@rGbw?=a&k3uzA_vPiKy<AeS@ivI=tTinT~`s<N*vW)UEy9hj54>xN`8@trTj1q;&B0v;&F-Ln(e&07WZ8>D^-!v-9s-5IO)tCR#GQ!)ud%cT2_Znli^x`>k*jT>4$?Pph{g4(kKF`TTk@%b(#dnSZ9b2vCe{_PdoEbrFUMGxn+kxi-)_71eN6WGy=nH{Z7Q$!kr?>+Tuq}6W|cL4PaOm1;H_P8_=jg3c@==b`o?$FWJ!`aa5@S-`__nmPJ6I59kJDTvdrt{gSD5M?0hOS4U_IH|ANU$Vncg5p-s1FK|5BOND!4U9GyDd~uJQCcxzFek6WBVc0rCV<l0Hms#J?`^bv|-qtyt<2v%9fV+5jz=n8u4BA-sOM2K|<p#5kkM&-Uf+`qV{e2_n+G#xMbgA@{o{_H7gP;mws%5p*Hy;U7b)tZ`s$l~G4}vNgx~5-BmY@r!PBp3CNIHlQfG(Tp@Wul#%6P*&X1oXzHR*=YmRqdK4Gj;id(ezT)@k_DIYmF6OCar2JZQuoMcy{4D#$*a#^H{KO5s{h0Dd*yq->b#WiN7Er6qnhzHAi%Y*+*KWv6jCzq!Gr5ja*g8NUoK2bCGFRJkMcD}%(*yu8Any;rOvfMIDlKw+gQ1b53dd40d)G!E;B^~%NhN7{=V@3-b_i)p9vC};h&@u|||pbCa;w{UU(fOn#RSA?u2s3XmwW2;DDUQ#eGMUX|t96OD}D(%)}!2H;00=(c6`Nv)q@D({#Y9*bfd_ix><3SS8Zr$^{{W!|pQjz!Uadj<*urJp%LiWUI(pm;#A;Z|RhmM}H6Q@Z5@|FHc66$vnRLRh)p6%X=0`8Z10T>jsgQ$AS-hd}g<8Yp>$T-c(APH!}UV$f06JY%vr9<o|UgY@Z5|f)t0W#&hFlH42B$q)NrrYR$*%8br61b}PT@zHv(9)T#6Q>DqQ!Ux$@}huu>>PCRIk-tT3w|R+nOj0VjEIAJ7z8D4Iam%6tpM5NEV$vJ7X_S#P(4h=5UNt;tM#Jl@mYQtRKZZE1$~?!dQrfejG#>>VcXe_GQC(zZ<9|totyOOZ&KYaCTAtef<;)|@Gu`++)(CqO^5s*I*r3svsEm}_hC?l<vCeS#ws5Ul7N!E_R{`#1!;vpv<d^`TGT+owWtWq@l*0B7oHKbU{znCnN4DX@glQ{OKc(&*+|FTjO9c+T~$Mx@{by+4Ii^m0T7g)#psTLI|<88_nrQ@6FDB&*hU(zu|><NQr&RuQW9Q$8dSkRUM;8MJWHMGHwJGeoJLu)bUWRTrn~p5V6czbj{QcECCe3suSCq{e1c%C+=|hTk(~(Y#&|^!b<hNOyCURvC9Rt)^Oh`|Gl~E<J!_GkdXeMnywI;1+8R5JGPmTaS<+_3sTT!&)ulNZ&pP#@fb-tX=~(ZkF8U3QXFIhD2P-xiep<<M;dNCN1gr`PYsy)>t{O7IYEw1L2VF9C{i>%QwbLjImTSz0V!ja4opyS|4U&Xjr*s9T(*(FG(wZKv7bRT3OW4kxDC2q8ONK!f)`a>s`e0EgC|``w%gfzN`mUauEy?KDwPyE}d`tCgKK8Vir(-pGMM2?R1X6hg5?5YEa7aM_V33Io!`G@L;jL#*<8YqQ2k>l=1aw0<;oH|#3lbf7W)%T6AwmV2MWaQdkwN(IoK<6=9hh4g<6`)S2{|FCH0u}g+yO3Rx<g>UpaF|#gTz+|r>oUYSbJ>bv9-r(aV<qN&4DhM=rG4z9_DDx(n<mvMFPo+y}4C5s5>+nY3a<JCc}A|vJcxFZV+s1`Z6DCf=g)Cu^^DS7X{qJ>#`->LFERew{<C**qR4bFl0SxInM`4K#R+^CsE3CFA8|6R=j65kFsQG>EgM$(*(F-{l~e}1o-K!Ez)axEKid`l??P8K9zF<kinO^Rm9{0>^eG4fODEXz$yY*DLUIYcbW*d3~fcQ>1Jkrl+sO?m`Tzxi)nDTg6A|XJNb9Eiv7k`d{eFI`H;?rKAEW&XjtDI=z@u+f0*ZT`iGp2-OO`&=%&4L`59sMher4m3Ag0P?P#+2u=~f00#3e|^FsP$wncTFlIMAl1hglAkr76+Su891may3@_A2o`v8mYT;oNCL>Wk$Sxx=g?<;X~zoP^`gy(r*K#nx@jy(r*)x1Ob!d_l_GY)M|a9LW~Zl5mc>6w09?*5;enBjND|=I76g0$$Nu(<%a}pO=j9*sFqpoV{8)aZNre^s&*i*5t|YAahGgSJTg}!oir*Dxyvk;EH}Ets;O;Y7<al)`=oslRnbiX%bB1QRjmsp|+#EqO?<GLrB+!9Uxs7u?UZ%7X{oV@*?!0akyV>O!u0;?xHMM=vzc?XY?7Lz?yqez)LB{Y#wF7(wLqv{RJm-e5+q})s~&eC<_*qu_xYX0-SH!p5#WDdr`vKk&GNfPNrq%R^i}|H@tQu?XDf~DeRh&++d5UB6-1#B7m>v(ir18&;=7&0CS#73t)zl$po|#M@<$E@?JQ1ngr9NXYw;>vf2?&nnLf^q(gPS&P5EQy#p-DIZh08<<$AeswoyvbuI=|bu38zTn<w2Xq)$3Z1U>f>g<xf8FXJYxfI_H9c}ZTi%s6H$_w%)J|83jHF?bmY9#@!C|HS@86l#FIcNgBqofq4pg%eE4zY>==F2O3C7s4$Gx9_q=yNX$cymQxYv)emuzo9%zsxE;P1%YpA9=iz7LW8-<`1R^`#7jV`m?3(YwB)7MlzrUS+HcP*`~B#@HoocQuE%yW2bSr>4o`-$3f-!64NDL_V&b!0=~-0ILebj63|VZlfLc~r*T+!@^5-YLwlb@S;+LbXi~ZY@`)D(JS4*eG^k*J;bujih9`q0p{A<AOd2E=D;^+owNqr``N<$LbSt#lFUA_}TeVoG8~kuwI8A^v)@;9UngAE%`Mj`-0CofuZrANvXro@N$C{`bCu8y#YcV!>yQV?X7i%#>n#HwVh#{@poUH%8$fd>K+ltKXT~yNCp1~^8JHBulht1NRf}NwFGQ+M~;Ro~+Mi4MMQ#~?6ZKFKMbNR`1B%{PlzFDM;Egew#WR$Jt=~~~3-H>$F=C4()Zb=Lg<4=!<ZKfgN1I8u((#!<9mr?W_cy-jb*5BUQRW<za(Riel<dw>w0m+FI-bO3Ucq@5dO|P-(<(Hm}(<o1F^pHfk;#q_VbHS;^8FM8k&YT;qG<B}zHH)riG_z~mg)Q5`^SerWGRb(c*(Bqg;Pcgt=7t5{e3kG7vC@8Qs@~a<t2g@hygKf4vxLACCI}^d$iNem@kZZ$yCng+WW~GQt}2~4*RJB&Z+Es)GGX`-p=`pE6D9|aMw}g3zO#oc!SJT`X@X@w)arp2Q2$YKg|xrX1M>b#j+p;9T3`ZT(c@;2XW~Kn`Q_x!qZMw3JMMy^(xsmeCblHb3rpT%@@WQg_eTFP3zeW8zT!SYx?<o3`HDpk%3BP4Byq9mbqS1tD`YSp<2O|~%Ud5$hn;#`@}P||b>co?He_JO>5#>Du<5T#kGSo~-t~lw7v|0@@*MdqpW7d2pMMdv`oG8D>><lCc%6eZ%d#g7b3+pt;TByhH#P`7t1vVuI@W5HlKbMNK^ymwHij=$C9=bkB6k;&+xDelqq~jTslCMH)6fpHPs_d-s0n>AQd9QjikWgX<p2q+feB@>mVLGU)+uTm#0l5-l2}eI4yM}{yg6}4TV$b9cEL;|<et?hyjj&W>`Zud!ndjlZX3i2mwr?9+~(AApUe0SJR#+`%%e=+&_+^u%kGVmtWKTs)p^HUbw2e(H$EvB^u)AWqQ@0}1CII0*%VK2jJBPmVODYE!fD0F+%Ua3ws$DMxa8l_w_E$(*UO~LlTTFUtW5kc$T$w{DCM~9gZadv6DJfO^~%m^-;I9J5R;XrItd^rIqE8)q~x+U%W~Gmu-b%2i|jAE=hZ2n9Xw>dL7njFmXgUYp)zXKO{K$O!=&3JkY%^*J+NWYT~#G_R@2=!l*1i5NfLM2t$Qk&aDu%&;cTmJT~Xg4PPk&icW8qd-^HPWlsVcoNs}Xe>rXt4E(1L9-P@a@x0Jq^pj}RQfbY*wCU~D59vEVF_z_3n?U<$Sc2gc9Sv<7cZ1Ek*7BBCq&>sap6ml=>Q{I(iT;1i$Z<Jsg)G1%Fo5hq($Xo0Zn7K*zmpLD}x#!ghU$g0jhbPG6&UN1jV@3CZJUQyZzN4<z>9ot|=*PC0q<_@sB7}%91PG0e4aGQXGAsnctjFB)h|+XlHP#A%uB+)6J}4RhU9f6^?2FX{pbwT081c1fKU?+s-eNb-u<g)o8{bEvpW(}@$k;~;Y?yGzk^|5RYYvS0TmU1sg$PE`Rb@LHpC~_{daDgny!#n7`>FNEyA$?sYV~PvyG?7sIyds9v+XLO5qb}9nefLl3D67cB*?x{F9F&>!35dWmcoy<<sHApUMJP$yQHDt;wGJ>W6c8Ofkg{sXD-|@uqc7-ip2?_4OS-@@pZcQ>T)6>r`BUuB+(no762oxTOhkY{Q~Gi1q@^-8v?x7PmTaC%uIgC2l#_L<>V6+_nbK8>Pz9v7~}~jy&3zdd$I4jSzYw>;nZ?+YUFX}mbMHpCR&E5dIOknz~vi8oS}>ZGJ-k|V?I#N0b5Z)2iaYw(&3irT}NB<zU!V7CtMA6G?R2!@!tStA7q!%twKe{Wmgw6Z$g_>$9)TGxpzK6E7IuLyZ>N{28Abp2UnhuouwHHn2Dpjd&9=$&e2|9#{yUn9!~UImTT!&THkdit<AMzf23C@e6f56^uhWWBR*J116gq)4cQ$EYCtEbs3E(2WesSGr8VT)PTC5eZh<d#1FK|HquZ&Y+LUCJckkrk#3=8wqRq&?YO4JR3S&SEsEje<iWM@D50=Onb2cgqi(If-ZvpFEWd9~#Qsc%i?;CMcjc}-&s=4DxQKb%K#icrAw=dZNjj?9Oh-X#JOdIPaz0Qk*T@|zW9@sp+r-FUy_kuj(tgfi3x|-rqeGq6P1wv%Eum1s!u>i=3r{<?7RsxYdp&|%0fs!Di3l#DIHdM(&_Qet%&<AUD$T1LX(0*@v%pR1~fF4j&Lw4ah7|^;&^75|HbmOnenNR7B?Nyn?)ZP<rJ|y7Wcf^-yH;(hiJD|b-Bm3|LJ&-w8^cZuoUgw?@CtPKjn;?&#{k3t!xO-POIXhA(j=Owm5#WinMI=X-W*PbP?OSQW;R=pGN2oY5;$R&>Sb9YCC{@p5Xgo0L4G9d8m)&hnZSBP9Q7A_O46z=G?11G)pbgg>5xt@A2=IZzBeEyt%7!M8EPKqgn}xb1*ttvQv2uy*E(&TZiYXqJGJ!5!%VgBcza^xoiR`omNTf?R)E>F(N{R(c*j`u#6LDY7Zno|>HNR5LE;(`=#@)WW3Gl`GCSokyjDOtj&!)d^xHby#k>V(#H{&<q{cQRkgoRar3sqJTeX+s{u)z{5va6zwiEAHft^ht3U6CE3_zLuZ>MNp4cL*ESF}d&637@H7LXXgi<F0n;R-6LUpiOwXd_yf=zL|6g!y33=jOc@PV}KDCjuD-pfDACA3NoTE6ovsVP#H${*y1iTl*|~~?dF7JH5Ma8)1?vz%}qI&JIBihcTcBo25&z#cSEYsU@s~|GvdzatO%?}BYQwy8fd#xceL$5)fwmmWoKj;4e~okry~3`U$LIiffJ`((mA{%g7I=eW>^mH-J6U_W_?Cj(nj_Ox71yClNl}(f|Z>*;d_-mu&|uXNMy8b7U~;jHr6gU@I><4v=Bg<9JGt_j=vbz%YjB*Fh}-=!a2|gD(8&2q*L79b%wiA(FvRbCyu*JxgGvvUY+p8dOXkv3-X9QSC|KQLS>#2zLVd5dc)oCKI7h2js9b5!G7VkO#0bOCn^vmyBg(FRY99mCw#FK5cI)XK%y@c`2j9a<!9V8tE*xsEvFgm$!Xj?zNew^&kQ7P2KyN{CMbimycaf;buc}XwMrKi51csk>V!`ieLPI>7<=@^gOFwVS5zakt&OWm4kz2!umTZu!V*NXk9Qjm)9D_=N>vRH&^h$#xDV7H0zOoLNcQ<cM9>v05s4nXNAeCmw9>SLy$lb%I^kP1Y0=SP#ls*^I14h?e)!<{V2X!Tmf%m}GE1U2rosS5m<U65Ri<xQ(Ra43yp$YOQ*Z59f(iMqCx5THy6WluF=!K>@`m0VR+@0=R{xS(tTyfmRhNJVlwFcNuKW_Tg!)Tkjxv@>!M+k!N*QrW6Ss#!o^XPaPSA;JI*Cr*eOHCXSP$tCZkh6Lgk=_oJxcaF;sjNtkQJ4clD$Fz)t!-3t9~bh-5q*$+_xi*>`={0rprofy_o7&ceY+au`94bHdebDaqxi>RQ5`CnPG3Gn9s`-&N37KK2tsGxA^-)*)8mxY+bF>y57xHnXzx(k=c^mFSE%n9<1L5y|93n=nM6<fD07Vl0Brb7PPX;TH+pb&uSKGegV7I6Hxg}_I9S(MU8_vu{JwY-GVE#LD?<Y73*q28!W6fvJyNL*g^}zL4_^Z*EDnl{Akc7Jh3_#biwjmvd>j%fTmEUL3V(8UC@OJc8Shjzbj|D_tiDD194<FB`>*6ckJP^Z_3;k8KL_)2pgyNVxsbRm-`58m~!)`=$)h2sAw7Vm3PI#p@L)}DFCiWCg&4CMZjP}0a68Q)ZGXJU97&>sN2{1BHmc&OLR8EcNSIr8gYF(XP!^zQx5iK2Q|P%N2~<~Jg^v;=(-lB6CPaOF_!?VgMp+Ds63eH^JT(-Db@*-9b0xHULLe@Pesnc%a0yR(V%)5@Zj=cqSGY7BRB8MgEs29N^jCD^7p(lXycwxt_*lUy)rqU1>x8Ed*A7k{rA4HNq+N_zet|szxm0Ry5wOx(S{1O&%kbC@iW=c<O??O^NLp|e4)Gmw1N5pvMW?kgDy};O?1WjXut&vq=~Lwv)bJd)1ZxKiGan`K$-|#T}^gY)Kg8-9qn^~0%{`;9ukiVq=~LrC=Iw^r8L>K5Ze2=WSZ==6XY%RId#g%J(K(m8^1puw2Ay53t@Hou~(;jJHfS^_P~N~(1$C&iC&ZKhX?H)n`}SR5qleY4*O-gPEPb!eb-O?UjI~WOx-AY%SU}8*U3_4!mQ*;)F;|6)U(>9O=5C0z4wFZL_;e!cXi^`N#9n?PqdvpOzq2rwJ0Y+o^ndIyF49x?oi=9*;PKJmh$No-?XM1EBsR2FqPouO0kqU?UkBLio;viu!f)P>6^SurMoL`xWhf-opvhS2BuBa6DLl()U{-@>V)qpZ<V2vg`z88HezP46R=^z?F%15W2}5Ad-O{!r6VjSUY+t?G0)W$UuLsqRd!89&!t&`yXUq{_-%P8;Yfo%<qd@!krPyI6n&Mx8EKQ@#EBEGBCD?11@!8KZ$mAcDH>F8gdSAFam3lOgaxRU<Ah6C{_3oEEP>Vj&eYFna(={N!-Tt$u0(U!m56mHkqs20lzk>gzBHm|<9hEL(!+Hsp&J*f6uo`B?2ELSZL1CQyKTvZ-8R0D8{Lm1t?H9O8&6aQiduqPWvHs9?CV!+x~}D+6USXcQA=_YKJ@B@uTE*d`r)8Wc$$nlnrw<k^)I1~6u=bSs1PPFlS-JfS4y;mOJa`ul;~5FK4D4voy*b7sxiHcawd$6JapTVI|fKleNJSD1v=$~dKt^7mrW+%^MyT;BUJX3J@mMyrt3nfPr%1opR!|9(^Mf32W`|7>x4!REEFnw@`5(#9$9JJQGm*!z*S_)zk-EB$Gq&7Wt@}mDqD+;csA)&ih@{F6j(r2(Q%L5{usP>w?KS_QskU?$AQ|TzygbpiU}2A5mJy(5mzCVokhxCJEu;Za+#P_-Wopz8z$VPINM2Un~r$9oW6ZdojB<Vl~J(|ltz`EwQzdsJI)R)s|tO%uIh-lqH986<<t>R$1UBYV`%@fl%Y|d^qRFHt~?($`wbKBEqP6xzI1UomDn^(3!5sGwd79CCYvpEvOQNTVe!VPx?}N1t(r@<>}CsoHHIz8z3FQL>ct{&KRr%Rt8T^v;7(NsYBh?!e0jz4|DI|wd0bDqV$E4-gGFa$pPAp5S6iIgZFeuYsHGv})4PU@O=;Q%?T4H?aon{b>8npqCel}%s<!m2c{*s59@?&frEp~r{i?*8xH7NXPnVT#<<oYXt&gj>nO6Q}vdl}t_n@>Z-mlWhnVj`*#Cmrw#hVf5jcOKY{_5lxYO#{dzeSD@x_HA|_tI`UFeV!@-nDQ}yeisv=Ngr(ksrJ}nvmvY@J<)HlI%5VGCplHa#c_CXKFJQw%0bY5!Iv=joFAXFSDuWigr8V+oq<h_Ed5n*?68WR5yA5Natp!ugY%Iq-rYFzVIhjNtP!e2mjR49?7f9M74GL-uI_o5SPt}^|DFJ_r9IxlQE7XUQ@huHPOc?MPptjYyHuBs4~^ukzqLRMs{FAOZ1&IHF0(=S?%PQ`ai!uG0(9OPjZ<ii>lQx!K<l3v|9XwYxDn#_Nt#sJ1!Zo6H}H_=^s_EPI!xH@5JrDY-Q^|yr$2QZma*pe;W5TmE?Wz%`z!WO^l?eHt&6-{D&`0t*sFDkS1-fzf)IJV@qr4W?nVvrT$)+E46N}({B1ob%nf(I^XFdNR#ta-`v&IqEIF5piR>LGTB#s*Dlx7U+b2|L!Wwe{7UnCx=HHyzL~W4LZ_3z=<D6nJ$QY>OMmv!R12xGGa&lAZ(7JgnzhpiBzLA<tDC%BvXS;vuTJ?|I*4*QXj4TGinMNdv4cUKC|R)34ZxWh7-D@byD51%Y`SX?EV|g)C&P>DUNv1M<@-3bTkcBuQTLaZJ2{!;so8XQI?37;JzH;Bj{DQ7k9t3?n_DzR@*fP^_=_i93JZbGygKev*;=LK^LysR30FtobZ1tYaOgi=SVVIc^$G8_YFagu7pt5NTa&vNtu#3g<UPx$LwK8f!{Ua|25sUaV3z3fi&2@C`O{aUlE!(?s=G#ctdA`lKJ)5?uV1ZaJmvnG(Ua-K`-7J~o`ZGr>1?*Tfy4etCyu}8Q<EM-C@5m|y9$b!T%EI`U$S#MH(Qe9VatTSxHkC)xI5?*UNgf<eO8<B=$9k47-`BuYh%r=G*K8PZ`+Dj1DZ#D!drEG-fr&I37^SIB>be8$DK+ud<uOY<Oyfi)6t3fpiOv6W!mvA^96mv+wdvAyE}R6sad|?HT{wYLhGl=EZz?rC->4-JMKQOrq0kM=_$?+CQ^{M>-3smK_^bQ@&)^-&7C;m(oHcTo@;LOI|912cgtMcX<qT)*-nj<wYdqso)xO%>w@NXTXO8SP3)swrMf99>>zHKaI>;Q^L(=4P$(~oYB^1%+h~iFhOE!6G~qD4EdCS(`Hr$twWivcDwkE?=%z4lMh#V@P7RjaN7!$*=g}nxaKFFR@`H9$@jT7*O*NgOS-Z>(u4MH3M6s*o75xNSX~J>Y@nuMJuTJ<jEDm5kXcHb2)gdMeo!hXEJ5z-Ydw^Bj=`L{bc5xrIZcNaY$=r#PF8)!g?-;{0F5woaVX;=(C*?bt*LNj5X=|1*XI@XH%W0c@R_McF7o^FP<3S(ywyZ$Kd_GyCqU|d7mA2A^LpPvS?A`0tNng#LU?)zw@;cO8M@Fwtcv*6rc{iEZMmsY8_HyF5t6$hqJoeg+`h-_}a_)X+`dT&m<wGm)1$n}$-&jH^(RtLTyk=N}I|p^b*XmcfnS7N8ROVs(-Qy|kHoc**IV(*#RL0*FPMmPrdYSa)?bRt?%S}@wJ?&0tg6{5Uf$kc?)7(*hc2QNd^sJF49IxhA)M2CvM=2z?I8VzvQd?->jnJ7s5AuYwR`OkSuD9HMKXqx>@zY|p3C~kn4%sN<ys6?tUzz7loN&<@xAVzG*QTP6SvpM%Tdq}dWaSAbE4h5Wo-DWAtsA9yPMY%|PZZ!>UKQ+1dhXQ;pUPMaz_}JDV*pHgrkVc8G2ccdb0beU>Da~esD<Xc-OMGuVa9HkxRf^&d#I%R%IDQx>6JSZ)Yeg#)h0Z;yF%}-L7VW<vsl&1nchAz_Sl(fYQ$xwDaWQ3Zjc~PIP)^kgyb0KV8evlv}CJhmZh}ueQq`-Rg>(eQ!Vh$j281B_v(bNxnkd^b0<!^SfIqY6USY;hb-KnUY+pebZP9ll_t(7!QcD4=IXs~E4%Dz;@#S>gz?75t2@RU`&F@{mSU=q@0Bg{$9^Zs6D5E%)ofF?T;Ork$Gx@CpMUJcaaYqz0e6psJnn2~x(`<DOd2k+Q10V-^2h;q7t8Hix@`CH{K>@9<^E<tQ{z0g()hCAw6HZ#RXbw^x1RWI|3j;v!`;+QHg!%P;U`X<aCN*B{KSdlE>)_VUa|Z%Poh4t271w?EL-yvuTJ=ig0*#?IB~*Nc7kgVCtS^nzQ3Og+PJ6Msh<8-gEl?^N1ll%?|nB@)v!YH?L=)7H~ahEcP8#nvqqY)X}a+0gzu>^0d$c*y<`4os}{?YL|tDD+Jq<L(^?l!oN}#b$$*PNoABgxk;jFVCLG;N_y6b!<%Q}JleOnWO^#G<*Llt3B`>@>?qk_dE+!M97=G5SQ$8MNe97Exxx>$r?hoe4wEJ6q8+E*8auMWF=hIC}?#hoFWt4yBh1pJ}&5V^{_=HxIM^kkec4lBTr!K2aR5D(X*{Dw#Wt6{>G9`ZUu1twHCZ=YwWh3XGjQV(YmwNQ;tSWbDcB9)?O`2@_x$dt_#hsBJ=`a5B7eD{U&;8=3|M(}#KYrmK|L_;zPk!;kU;IS>-#fqf=`Vi#i@*KFUrz)Tl7o5wtMC8p{hz-71O3mRBp-b7gV)~w$p^3L|NCt6{?Fh4*$1E1+kQ4Nze*N|zyBBBljwhZFZtlJAAI41&wcQ@_y1P!|L>++G^6|Z;0y2nt^U{Veejj{f2w!&CuUb4{Ljhzf2a5OmigDIL{)gNzx?_yzx~UvC%^pPe)$dkzc+sQXTSW;RKo?EfA#HOeg9W~^Xq?~{Q8Uk^-uoG-zLBQ+^@d-tGA~rj#K}y|L|Ae{M8$JKi~cJAN}gD67#RW{zEPPt@#hL^~d@b-Z0yyvM!Uo{@}m-)vtb__x0;9CBJ&h?(*N6Lo)~aga7&`Q>)_ej&5In<Mx|hx_$jSx3B-~_Vu@JzxmnQ*Wc9to*3zye|-D;_in%WnuaFstcLFKP2)1V`%AmK*Y&>MwLkJ@yRUbr=9uZe-o1VO^Va^FwSPhH?)LTX+P%MH|M@repP$#i@x|NMe`LAguXyYB^*_IT{pZGD#P6Bo`sQm>3C8Ge|Jd5~&woqrFtPqG$v-s_)<~Ya+i(5#?YDk*`>oI4e(Np$FUjq<zH9&c9sAF}x&7APY3beDZ-43bTVKBY_G|jz2ju6s-}<`!=YO19$w7YWjqlw4)%R}S`0DK&Kf8V7uW$cK{}FHe@b-<L-~QG2Z{PUy#BTrN+cz}w#?-hG+3TCH-@f_g?VCTpee-Sm&$n*>=C$PZ%`e`*`RBubOpOkaeSPos+wcFo+wZ+~`~A<|e(x*xpZeebIJy1ayLQ8uZ@>SV{r8ETUeQzh)|YSJdgJy7ubF?o_4V7gzIFT7TlPQSx_#^C$?aR;x&6T(-@f%dNBm%7*BkN%zJ2@6+qd7kefw{2-~QR{+dsH{`}Nx&zGnXU_RnvB_|xR}?JwTG{Ua;Ab^F85TJ-Z%Gpl6p?|k9*o&RwAqtD;I^M|)T`swXEe|Gz$@87=jN6GDvzIgl2=k&i>^*`!=P7QLAoxb~@Z{Pj1+jqZz`|g)+fBgB|cmLDvkN@cQ$A5VH?pJQ#{l>&uC5^=2eC;d0`Pz?u^R++y&DXwR|K%_IzkJ32=a=w*>VJOjH-GUTe)F~e<2Qft`QLo)&nLdJ<e2}jcfb43fBL2W=YM+ZpTF?Msf=0J_0M1V=0AV+um9<DZ~oKgzwu9B`0PJ@;XnV=7ykYK{l{PaZ~yyGCjLw^iu&Kb{MG;Whu{7G{`BpC`TAFrfB9d(n*8_w<*)zcn{WTi7u{Q{?Mpir@R@}xJ38-68-x1y?-=Eu|ME-!?YloCsBSiOeX|IY!O;S@h}P01;Yf=RloYLQOJcT&*1C7C;^?uG2>Sr7$QngPTXG~?5J6aF8=R$ll^Au@lI4=csG}Bsc8q28%z%>5z%huj0aV`w4yVeNzU|1_w~`3+vov~!U@10$J5{#CDqp}ch@!#Q*NC)HL=@&9jks53OGe;K#y}2E06SH*kOYR&1vbbJC`w8K9?zi5PZ)?N2M?K3M=aNrz81k&JtYTYlrfZ%BIxI4B59Q5cb|FT_kRx>)TX{H@~7rC`62UCn;E+?-rv**dc)tpb5E-+hij#uIRQVlI_KM}s5m{>s=$7_&ux(r!QeM>mwAhELkv4bY?CeoR;w}C6!C2<;H_|87K^QL4t<CNBJ<UvsuseI@98(%J+nzPnfHb4iRoOh<tA+!>B<fp1jq1xl#a}8N&Z#xsDVYrk=?y41v@HY4n3}<GPk(0%JMITLd1d(7b8Y4lW{&@3Z7wu;BfC;!Ga27BG2&F6;7h7x+q-TtmgDs5jN;E<)OIKl!r>p(=QlYjVJCIHgLyK6^R>$%1DVVLn;4JmuV;2I)SuFdIZ?&@-5(M&Il%0cLq6JjTpg#s>dLYsmH>3TFM1kOcfBp6N`gD+OJ072D1_&xtB^uwMusqzx&X=e0Gu+!c|<E<lVwkc4+mHn`J0fAecb80>s;r1Og9A6=1&VYZGiNI8g3?XtFuxxdY^x$Mn!jkqpC@k-vRNo-Wux0(Hc@MvLIkTauVl9GXI<HQ{9u%B;1LFSK<eBgy0pou-m=nF>F5JZ#{OA#ETxz|?`LeUM9^%+p-@X8LB7WH5_<=VqH^yA}+7<s2d#wJOt6c!W>g7VdGmU<AvsWb8v`W-{3inPH&Ut%KrTv=$0Fx@sr<^)A@Hm6}sSysgxvf|0n$<Dy6f4~j2E9usU?<fZgOev{yGQD}k*#iyY&pxdW{!GsjGiEg$EU(2BeEcZNqB|-IJp~+2g3#MU%c5cf=w{!Yd_``;|Lv9}C4|AW-$ZWr<R-XwA&Mj^3<xf^C^Jr!$F{H;|O>2`wUw1-!#J_BGvw*7UCBvm^Qh`4(vV`|tYJNnr_)UUsm0synl3(^$(!m{qt%CX0o!;>3t`eLt`%QwaOs~?+e3J#=!>~;->W*BQORh)52EkINc}=d<U^yK&h?cVLyGry7TLe?1Zu&(o{?eJ>B-r#HTIsVZ{Y`Vf3E51R-5tC2PJ)VH{Vm&uINt!D2Nl8Bx$0tsZlIq;8R35PEPz(PNWPlU;jf76o(&uU<JK_zg*=0b;AP+8L)q&)awwPf{p2Q519uQq1Q&yh_j&9^ayi=8#W#S9F=!M-BZ!cW8%8a3-Ir+R>%aW2%D(Am(y>0&8xrw=t6G)9C3vLe<dk0noApR#g5z}9BAS{?HxP7}QaZF#w^2Sk`#ZBDukl@Fe<V3JGRIBED^6P#!DjW^kghL~^FhLx{<fC*Z=DYk#_XCRcK;8nh|bxaZ$?xw7zR@U(p5I5lk704_#I$sp$eDf-00Fp>C61G8tTvn__5Ov_*^zKeRzBn&t=IVBJ?9ZW;bvjiQ&2)dU0k_)2?-E!MEO^;l*Uwn$)Om=gsM|smxQbM5d@>IO_}DjK(J<h!|CR5BU=RkuP}>qn8c7a#p~|iriOLz)0TIMOxys6-0~{F4bt{ijZbBLWQle*AlQu29?4+drJlpqZ<|0Z$;FL1g-T8nfygg!=RhPh*TKngUD>58`~`dlR@TqmKXfJYaL+=HZ|!2vqm7u%7z8f4>8n<VN=srfY&hC5~$_C%;ad!*mY{#By3<7-MP7v9A0Mz{oaxtVS`{%MIl?<2EhVXIT90I=!k6kEs%<5AZ}r%uA13|(#+FU$*_T0K(Sur*uql1z+j#!kgpng%%<cL3@ZVfo6CZD$Q}`}-mGOS*c}&Tj*Boub<1sM>ZcE}#jru=Wr8oSnyT6m*oh2nRoXGsiX81|BOs~-E|wMf_Iizig?Q_m4f4HjwwQ@N$>DWoFt=&S@Ihs8MP5Z-BVd`bU6v`|AH8VoYPHJz0HK`7P``{Cp>fePK(ACM?bpi$H%Uy{E#pLt4ogWRwb&9MYsr2x+Ck^v2jSD8rM}xys_%9TyQUAuAQ3F%f1uL{xHbhC%&Mt&sY*qU(`-%j*2HZk=3+&kX|GYRpnqFY>;y=9TiFfbyK15Iu~+<r=wq&gbJBLRSXCI{ZI{5R!qLz-ewH54P9z<~<!)IJ(rK(GNx!M4AIZL}HrS!aJ4RZOqi)6@qhYEJ^?_rKDBS&p38J7u>?}*2Wc~Ka31}sPHQm}RYyhAW3EHZsJ!ymm5u=5EH4A6K$kKVxpa1N#Dl*alhB`4+x(iC~GpA8-OTV99BVey)YR3+sSBX_ITxB~mcvSN5fZmdXEzIOQXUr2e5KBd`bycwot)-obKEF~7-6exg4D^n#*zI0*9esWViC}$c@)pnRq&C5aP01ooYC~JbXnKyx0Ox{^Y%Wa3vX(MS_Q*8pP0kudQ6;dc%@$T(0Nm(F%!C#VIe$Sqjes%62#|1Y9H1S2$_5Ez{bHfpldGP5SFD^Enc!Df>=tnv0gG7K6rd>iZ-nV6$D(J09E-lG*-h^>0+Q?5w+t{VvD#R61+sQivW-<&qOCJYzI%EIU6)vu!EOx=Lc<!G2tK9XbgSUuN7`szvi9oItRl-uQ!R)D)qSO|qI+~AL1RsJfWnIG0Hv2_392VWj2<F8I`c{AEe4~D4F<D;|FY1EUZ&lp8ImHT6DhhjslzEch!k!6obA+V1T=+mW^v4w9kbb<pzU}E3-T)q`U?tws`pe*0Uz6fF%<C<;L8%<n0rRR$Xb7-$k%SqX%sB&lpAZo?zt_=8EeOClfH`dV7*Au;iM@Fdzs+Mp5K{YqXitpmL#s#0w&cIx|L6w40}MQhAq9wdrl)@UMTXA?KzEr)i4iBKP`L12C%L#SoFo%;E&+mAYrUX$;kDdRVdW9{0at@!#hsW<1>FHJ)=%z;5B^@?s<`*<ayj<?dxS>Mt(A%I1-RnkD(*Luq`RNrPrtE7li3a6LGmIFEL^Sj8y3ozx(#ALZG4`uhP9iVwj>Q&1n>@Hf(xvFQ^3Gkay#rRVZX*J?XIM9?+RV8b{p&Ix#e@B3F8l2-bC#opkjzXaH_DC8!cjwDs&V^!zgPD|Q*I#4sB=CVbfT+%^;t28?w<FQ1hNw)M$r05@nD1fk)PM6rkwt<sL&5MHEcJ=@YzOwHEG1slWEaNA~P<uZFYqAk?aE!Tx<wTag;Y#zCmO;69dRmddog8sEuA<**5tzHG#pb^m2pt@EK{XX`l{?wo|gW}Bs!{3)$0~*)&*{YBXhkgUI<mGIw8q-N_nak9lP)%}w$4=j1<U`xeb;5_XjYU6nY@ES39+kqZq%oM)%eD0P%>4#t>9(%u3*yhWq3jEQ{R#(&T8)5ZnVXZ>(<6^MHFVN&?jF#w;YQIni&YSmr6s?%`(C6deW}2bClTxT{`k>lO4VlAl#HqGN15P7uJ7iZ?nCZ~Vc3uy_B(1RbJ926A0&dcR|IOW7*eZ-Hv9I2is3w^!#(?hM6e>O+F5FbP)!IO=FPU`r7{EIb<x;#yP57{lcP3ra-J6S*z<Oo*ES9g<3T34ymNWq)oQhCyB+y->_?g4WR!isqT}nC{=k>~+q@rTf}7y;nKW|d;?nO)18C0XVzVV1iq0ms8icwFRu&0Q?D}et{OI|xg_ySGVu<#`jv!;a$%}$~3ih2w!IF*c?RycUeMjCS`&PlwPB(LX?&1h)6=W{<u*uCJG*RxSjo3Od`K$Tqz8_Q!7i!rxCLWyjUhcasLia_Ru6-^U$X~})G6CJ-*ogZZ5*oo0`9_rI?u{neeY($kPpVs&q(OXtkTBNk77^{}-S;9!-Es;<!X*{~+=;Wn`Wr4@vCDL+Y%Vu)D;{XwCUT><qcOCF@L4{98>of8-VZ=HdBm<1Zyy|JRcIYt>Q-G!x|0V^BVg0<Lv1?YC{1K!Nx(tF-~zwD4i@C4b*b+M{rZTtN+W8wB(P#BFl7~^vx;Ht(u$YW3}NxuLnqQWMb=t4a2f%dwwswegM`&`V)6`9yj_>1H+JAO3JQnXN=Mq2ip(+`I1Ph-`3)k`nw*HLr}=_>77x5g(5lI^l#qjl!K%zyOYOjm1g$dZaXrww{Jfg=L$aY8H%Kuh)^Q;Pl^6?~XFu>FL+SVYz-a_*6noDfcoCzGT3*pl<AE0`T9Pl`!5|TgO$Z+dbHOg9<!qBK*R&Ppa#|)QZrhZxopRD!l}&XV@TrbfN}jpHls;{+2o1ns?U{(OclTk+-`ct_nUPq(!$G1Ljp8{RB#ha0VHg`EjOF?rPM`5ZFA}sVW~Kfv`a;WqZ;Irh-@;77-EbIXj2G#qYAVw4I}9p?+g35uY6Prw_s9fi5mw8|QAOW7D^s3;?$$~etFEqka)t+qV8tbYic5;v<#-s1EA#?3tinSWSeO?vrLG92)D?v)ep5P)f_=?KY02`w0Po6brk;{%w?nNa_n*><H`64ZEzBqoJrL6@PVV_F+*J2G1krj<dm#kTt~X@tjzXsTt|HIhQBVn7iXRb^3t9XoSc4gI5=L;W>5<+h4dNIhecc~9je#rx`^bv~t?S)P@!--Uvmv=J1ecmcn2RdQ$v5IC$_)4UCJ-D~w?%ZD=5&nn$cqHM;YWPKkChxFJ+@)_CqlrA(1_`GWxa0nUq{9^j?flt%9qQYtX4R38Ua`9*;=WBva5A+WMzWu3qwew5J>ktXY2fmd>oF9o*Y>n8>&^uuBg)pSmZRe=*VdV+^B+nOpd%rP*eAUbW)DINYKs>In&*CcBGl@w^MYdM!`^TmQw51Y1hy{%WO$ra$5w`W#5#!T{p{Z2VomE!Xh)!gzL%x1A8~4vfvSHb!&rML8sx>j3$!=UdU(_3@ycu?1QD;k<C{neZ(IO5?M&8I|p65puuqufKCi$wWQ+%54=cFdBN1^8Yz-{1{lbSYhWM?J|2`EUGb5(O{xm~PI=%o40b%W`#~oJcE6e~`<olOVsOwfs8X^x=Vg`Bl{v4f=4w`5Ue3nHUtZQo^62t1nHY$9HRkt5K6YEaT9G5K=u!9OinPUE9wdb6JzwF+^A)QQh`euJ$?3c1%De%|m;Du|QLv*w*wILbB3<P8Svs}~fykW5aZ0B{inN|(sg159WNqrDFZq(iv?HysW2+Eon9C%b6EUjv8<4#JkDW%rZcV-_$4(<4S+91i=u)*pRh@1KNH3b>VUzf>(QgSlSaUo`1iRtb4aZC-Y!(}L98>~ds#Tvh<U|FP!kwMCSf&kWbZSRu=PmZ^CSud=!j^V{kAq6#T0DPRmrq_k!jIyuDWx&uvD-$B*Cu~*wIw%!mQ9A4Exi@0G;8&HX|^P>kH=<%ejAz8G}N-x%@`iTbZm7Yf~lx<hoG)%LOYS5<%$o}A8S<@rnj)Z-RW9Ciysd<H<W2kT6~s&Xk~)4kJ@p?zh_0iByY%LtB^IuSE{ecief9#Rp*L6JSR>gV3XxD-5G5OtL5adNn5tWS-h1_v@YI8CjO4RZB7P>V5}JiGnxd<7SzU{`xB=zP+be86&Y$~zUk2UiPeR{^NniFs>vI2xIv{b8D|Ii(IfPft;{@e8V2)hMFxdW28m!r?#rqI(1{eiqSzHhnud%KoeUDeU`9WH1{vcOk8nMygb>#ay^Yx|T$PIard23p?z)+sj;65LlGw>;*~IS+=Mip>9=}6Q`iugbO@5gR6MZLW3o*5H?aav_30Nj@>>ye)M0L`)bcCw35w!TsK6DxemG0^;$Sv~Fiv(>lvPY|6$S$*)wFMb-AL_Fw^MVe!OY3zWN^5n>Dko3lL#q&|*($bb>tRqyqK1qnXvh>r$e!q+V!12Gt?<w)95Ri5Y0aPIO><vd`&aHZ^|~SkE8zqZmzOm7=g}ZxET^~FqnzDfRgu}2)2`~tGybT^Y{Tgjb_+AnVQzz;(37sg9i_-ctcJj>t5T8s;?WS5^@`nqEhg=W7|~~QEXrYh!Zf8cKdG@Dh3FCYd@TM^FO0%h+mf}i9&JnBz^YwMt(ZO|RMd(Hd99qL^ra#N2#QgG2HdTyRxxx?3EWiVBAyNs#X3fH3>rQ$9sT7XV_Yfv;W-^7f;E?F+07R0IEM|%J$|&h1I^eg4zYAVr%t0_e=U%MNYQK6bmX}_4Jv^<9yD^QIw4-9Uh77KiAf-5Hp&FA7+En$AALm<&ZK2UA>Cym?c7t-Re4;?X>6oVfKOy2ehRFS-3MMI=xWxn*8XX}O3ry>zs}7p10k(Mu(q9v!AT}JUm`~+8I%57$;aZ<s>vgIPZVa#g`N^GV$`g|As23t7)ILtr-MYWa%WB#0i8(DieeQ*V#a5HIgz5K_!CWtbsA-Yvykc2ipNU3{Lz59rb&?$dmo=VjevQ%q$BF5UZjbZinMN7f~7$eb25p!m}pX^1zm+TWKpD8c}1X-^a<)~vYTtNk5Bg|RRcb#KX4iXo3t;NYy2`ga~c8JdX+O_wTk{q7gF%hnbyV7A!DG+qRyN~z-6cR&1OW;tS-!ny7ZF-2AL-#s6W+ghW{+61lCu!Z)m!uvnUgs4tk#{Ht5}`YgN*d>of*7t(u7e6KBK5L=K#2auREDmeWX+rdrU&)n|i5FcY0hzhGxUCGaL?S%1#F$WfY+>dcD-)%_sC8HGbLo6(3)xm((#k}UYVd($r#x>H1hh|i)-aI-*Ayyfi{@uqLn)oLf?I5V=8<4nJ~Nz-&bNCYdhw4l2jGy-;{X*#zGfqIfpWo{J=E!X;!F=NYh=2i#Qq=P}}CO#V+nFp1^z0GUR$BgH0Q*y`$j$0GSs|ao-f~lEV13+)3xl+lw(}|(DoC)!ubFC**Q0QO~A_NDA6ec)WdXgn#;Cq@R!oX}9$lQwrZP<Faxzh;vbOs7x1NdozYGH%ye<rw18kU?7o5YbxQyWlGnhrRcpcQhbScO2<$gfvpKV2yr2r_pX1#3#N+=se(!-u-(Mi$1pE#7jJKA>y*SMOLZ#ipaF6dQWYi<BIGk<!C2DjE(kA0&eH<kyTKq-|vRO@_3Mdn~_+&2T1OHM2p!Y@3R;*5^*cV5t-fZ<%|Mpw-p{hH^UUB;Dllid;Xd5a=>x-<-J?`Pas0u%>9o!+ToY{A_a4(w%#eqKY0R>w>jaQ?cdqb1!1F=8LlCwXiD7C)Z}AaFuHP3NPrN<3)-#jB6M~)=AH6x=y+^T@=Dp?5Pn`<;~?Zd2PL$Ez=D-*Yz&hGa^Qtd{*caL0`g6o*WM{##@@%Yu>WlUTvqgCakrksZE1S6QS~Gn7J1zO25%oAyAX%-K+W~Pi95ta09cL#J~)<B13D^*`7O%f_W|cT}@s~e^}G6_*%qylnKth#U1|+cVyaO-qCpnjnsK2G?c6^HI(|&Bz$AX8D)a&CqjRlNiN)=61dTwVbZ;wdl94ClntoNokl>Fu~&rC2<UR(V-hCBkNLP4RYh`f8-+mStYCrb=V_T7^N4i~(-a@)gG8{dW4~-AjH#673bzV@NVv>7i-GNwS+PPOD`9M1k-OpCDg<hjV$rMTK_$tKb^DCoV&`5YsP5&EA;EL4u_3{ZWu-aiDQR@WcNgm30kGU9`#F8QbU%qU*UodkN~5djJy5aBZ)Q)(!3`3@%2iKJ;2;r<W^+F0shqp2W?`J?P9vZxoj?z6&@iaqt%Yj%yX1V>AiPYpWmEGD9aIXJtw~?a=Sa`-CSuFUH8KK4*jl}FrxCF4*1AtU%V;Oz+-%W(>SUjF7P@}LZj(VGSaU^RROe2^iM>}OCFJ8(!E%2uRjJ!i<ZpT$Ws3J5zwI9zS-9`}GE>bqr2!m|qfBur55?nBPD0U_W<h&P8-S0ajPaWHIb5+20_vXpnq;bb>@-|JAzk*Q`S)ay2&S7S<SuyPGz_YhvO%yI4JxVLP!x1L^NG_4SauvNI{|DunhNrX(+K#Kd=Z{l1w&QQ*IiFn?>vbz!A<2Af?5e-_O9Wr;EO0@TrFtYw~Ij{SjO7R7fz$#icX1KIE{cg8SlBU3W3O9q1fSfv(A(ZX&9KCI~^O=ss0wwxs!{a5}3qC@Z>NoAs5fXwarQTm5ZF_UfG)ZIa>l*iD2|Kbdj?+khGRkTt>My<J|0vaS>DmKi!b{wU2LT<k~J>l2*Ydtb(Cxh2I;WFoH$8r%!F|p?`ym37voZ;~(dhgaZ6(dOd@0=mCHEr6<WAdO;%teyK+beX9o(sxdS0q`*u-anYE8r4?fWys$M#19vYJj0wcDs9NP(WdpS56%1xIV0;D%Tl<6Mkq91C17>iN0x$uE6<`Jumwy4LD$n3q%K5o$LGC+`(ULC#FZ%|b%7^wpF%qkj3=Awy5}{C=#6h4iNrX^k5(kp9BoQ{1UVRhIv06%oRrC}N^;{!tCBmhbp@zgjy>tocM?@@^>T}owP}nbG#UjkjIL<2+G}jV?P9Y#Da^XN!;Ua>ra)pCJ*@_6bni38O1tkE0DoS{cl#>AXMp4!&1Vm*697<{iV3?x<c%x4PpzMFLr`?qgz|TCYDFA4cb>Gt@<vzg6Rgq@O6%q4z6bU{IJvq#m?TwpVN_n?^e||y%<&yq6LWPWf01@)Kd)y{<KVPe44wAY9Ysl*E4Irg^#PZe5WT^#QzDh#5V#N6*i;;_277^$h?*I&A+Xw^^F_A@~FbKzQ6~hYe6qs(@gM*Ts@RtfmSL9%rq$pxlkzeD}=@kl=nQIAqZV)KemSlIW@SLF})DFZMr~w)>N_!BblLlDKC+#_yOge%w@3Z4z(r18ytj``qDWBtaINg}FyAa(A5=CPYVo$;h!~kp{)9}rmD~u74uB!N6$U9;$mEI5fe>0nQrG;dd91I$PU5ect-rgkdZiHRpT}K@}r0)urP1lh;l`gP^B(?AeXzE(Phm^D)1^H+r2D64b5T^_UD9Y~XVUpSt;BA-A$ft47h{>7ob&Pp9JsFd5LdYf43{cJ90U(v8r$8Rfh=H(M$Dwdr0LC<$9)vkGBN#JFIu53l1ehxV4mgm-5O64sp+`v$!-)Hwgbs`e31f>m%xJkrF__JYkW%$5rVn%^$sGvjYqRc`y(jmrp2)9Do7`>|vfKF<I!<i|XqdRp!#Hal_!D`f-^RR*xA`-nn=lUhjBSpO>DmIKmVKI4_$7KjY6M>GYJ79u_X+`r<Y<oBRA9t2GHqAk@6dg(5D?@sb0A7$7Qv_Md|@;F=CJv5AIYQ(WfGK`_8aa+ne=3Hr!qqhzwa=rBtkSrmt%Q;E@;Ur%w`pb@MjiI!oyx6esEB_Er5jtS{?)0vmi#!O)h<&Na84m(yUP!M@=7;)+ur!1Cygb`lSd7`H>v1x8R&gz=XP!AT3frR_RciIY5UgDAo+H80zOa7~coLn(VF?_7*Z3IS8aNicmge*>T8&;{yty96$~u34kIT67o2(>gXx9$#_s}0_NfYm`ldvnUIMGARxnz$548mi1uk`o)~mGqDJ5ycz6zX^vMZnaRvb7!~sZ|E&I#M7GhrFD7t%5mKuoR8|cUh6pIODJO{JKL=b$fkM`-tJj+xWVjUc1MHB0g{H{rW_<PI*Q?qyv&dU<vm_o&oFn>zKa0U>E()1qyFKHwGC`fc<5hb+nLyIJvMZ_C2c=Di;#!m7Ey|f-Q{B;F#UN{IQyogvwh9ywC3owMaNpVB-Wv>uWZPB5<Jp4Bq*-MvQieJ&kL852}pF5CH0V24odF%v&sYNKm?KrQ{amQ}mlgn@%H9EAoR2gX#oJ5Vnenqqg<8tT-#f8I;f~$rjX4eRVX8<l522|TMZl>5{P9dOfMyL2Ro&<@aO|`^F=oJF??XoY@##9kf5O=yfY#ChWn-V-H>}SfH4kSLz#eqaNdLoaUptYh7#0y2iNO7i5C)}eI2o)D$4iH>{8KJmT&{1%mV8H71O8-Dwf(QFFNE9v84Y`j`qefx3D9>{Z>vY$Ov@K4R)V6?2+&l-@w?#0lI0Gk;E<=knSli`Lw6F_+VY=FLV4^x=Vd0abz^W$z4QrC%0itC}kOb?L0*V$X0r(nFkDk!Yp!Bw5P`T|0hP6Kq0}Fouq?)dx;{>Nx6$c8y5|@EJGl{Un0vEu!RVbbcOHd+`Z#L*!oH>DD6}?aKVvaba0R#Qrlm?FS2WW#wT~J^;n8?W&`n%2h*Yjb+NC(>_Q9<KGb1P6v|Ea0IGf+ox4n%?%=`}n8`=1o4uJz-N_7^0MlG%xQkmwv#2!i$#P#^*t%s!a_8a7=tH*z9R8kx}D41U1pPT&}N8c`fD!pMQ5DBuX9uvmwZnAiw+s-A)D*$&rgg7RkrLx>^uEC?WlSYC%{zCe17!2QA|+dwx!)Ce5oCmlHmak)4^Lj<KqLHH!VV*I4%VDKaaTTHR0#1Q8QAQ<Hsskj`(QE(jyz*Gr$W&Shy-Dh6-ecCMuA&QX30g7>qX{cY}YgafpRI7;l?Db8Eo}hEDP%wmlc@D&W1<Zvzfgg3jPI6C2Kdb7dSEw`jBx*DWAcPe82mlaI6tNJ~<0$*zBfsB}8Q&*o(u}W(S;3<O7i$<K9YGhl;-C<=vR;~uRze`g(Vp4BLot8>g-Ljx1WEw>(zGsIm2gkfCI`S_D1^sxFa+8+2yO5*32p#53~%r>4sbw!CWux*e<_V(0HzqE;BgqH0KpKb5I_*B06`S25MUCn01Z`9A(TcdKo-U;1Otdz04(?jc@lkqAR6Nq0tzD+APQm^0*j&-5FEQ55r!QP2!j}g0HY`d2)j6j0ES2g2)S5>0EK7<1jPV_2*MBr2%{i{fRiu<YLIXd_Q48)jNu9ZBOwSLW<dzZg2E7@g#;o%%MgkXP#=r{5f_dSm=KTvAs><us2G%hFd-}<TExHvWDlVU(FB4MAQ}s;2NcF95Yz`AKsJUR02p+gA&WZDWZ(2Hfx{0F90L#{%t8>LBL*P^0}MleC<sIdEDA+HaOea?7Bv4cx=Q`PC4imC@wQ|~(Ta~DieU&aj$%M~h+~K_h-5%$jAe){jAnqJzI5{u^w~52EkH3u0gy0A0pp>pGN3_KWdz5Vh6ux`1_U>lYXpS7RZ!RhK=*JgLcnn}0^BzZHwYFUaDZ(fE)jT8NnT_KF$a+bQ3nu(aR&j$kp~Dzu?NvWq7RS-#UDfqi9kRWA6^jY7+`?F5MmHX5M%&R5M~fq6lj3p7-|q<7;FIH7;X?)7;u14T>dfgwE819`Gxj?kAVsZMWG52C&3EP;=>gJ90L{rMxqfsOyd!dgGMAo6OT!NMjVw8TqG_5IbdW$G~n0-WRS|-MWY;i0Cs?53%rp=7eE7uF9<k_Fo5s|wT5w&0pviOL4Z-D0fa%UL4Z-T0fcG1L2&Sh1K77AF$bZ0!=etbDaW667<m9e8ha3U9({mqSw;D*l0f>2gfslO3s+JSMj{}TeNIrA0Yq`2LBMIK0kM!44vIE_XoxomB#1bGU{5-EAb<d1AcVk!D2M=|F^nLxFpvPjHQQ}1?lpuH1P}xiKoHFE2NcZlBh=0EM=s3sBMi*+M-<KVLmbWa2cFFL14Ee7_biyyM;Msak0_ehCpfuT(BwWw>BU78{0NOx{E>x|{18T8Nk7pKfiTsNKzXho`r-tBFu^H&h~i27fYWJwG~9${=i_)2nV*N2h7A#*IeLVWCmzhxLoCkJ2N2HH0~AifdlpZ`LpV&u2NX=k!;vUB9Uq3G@Ps_VJN$rvNqLOXju)DkhbWku4=kFTN8@I2dOnVv;R$+VxK^*~??+Ay*Xrd#<%4Z-PCpK{;aPoT@bmf+jx+lZ1k>>WMHBK6hEwu^#*^|0kJIvzh7<D;CX?*Jz^2)uX{Wz6igtQWcKUmx_M~1foSFAHo|}hoRnC0o<p5V@5|b|@7|hW}8qLx}+)T@(HxHbs2cXSuJR^;Mldm}S>5bv!12BT=`(T3;_y9#y_+bzlPvRpSPUA-&Pvk>`VjplcQ;*O%S07n8TMuC{10P^C2an(|3m;i94-e5{HauW{J{%%oMm%t6P8`BvRy?3!UL1jVW<26_ZXB4v?6~Lg{5WLe^mkz41UN)1evR=YIE2lZ%@w+T&YZ;2mOij&PGaNlaB@A2zvJn3gvUH_k%npF&{PDQW{-0c!bCf=+L?9ah;!`_#Ix;zrt|I40;ki10Z*tCoQ<cGNp&<^5~kJTR0)_^NAo0PYCTSvu*r33i_`1D04LZ9%8mxjo<kVTp9h@GphE+hLk|`<i;hhB@(MQy=T72im~xLOm~_WzUK0?_xkDDsx(5T9cZY^J^B!nA_m1#5tsZ$ev5w)El0vfpOs{(oPOw8VPO%3PPO>A^O|wUkOteE7W&;WaJl76!v)pU8EUIpe`)W3YPqODWFq@m54|JHHhY*;d4<MSOM{t;>k1Uv{hp2wRp#I{y6(|Psmv~T`(FYDZr|(U4Rv#MTyndkJ%sxcJ+<qYW>^|V(#JzXmse1^!$@>6G)Avu!yO8wpKJGOO_hv3OPld_;$HNvr+Yc=?_d+o7^b6F6GcX_{O~L@JD8L}NNQ412gaiu#jyV<}=VJ>ni=zu5kHQNAPvQ%p0R|WZ9!D79KQzzC-<XT%14kkNoQ5JmTWLB(X^b5Rwui$8Ff|BmF@zx)U<?C7Ll8qmK@<Z*Q5ZwSNgM;Rz|0HLLBko41;#T(3kYa{w0>!s99W2b>@)^Hhfm3K`-%S0HmYiuRqY$Pn4g8bV$cOri$NT;LjsMOAP5Gb4UtB%4G4F^4G|5|4G44L4G|0R4H!cS8vspmHXsuUbch}j>A)<aVeB0M(=Na_0m{69Jt*=4cu432G7W(Y5%!S`2y&qekqWU42=l=Vk&Dp`7!<-8fJuyJKsx|Q6rvBtDNx#{Qb2Ufra*BY*MRX5*nnP4F|q;CD71m@pS?P8a0A9;bOXRycmwhjDLsCx2w(_=04RurKyd7PMHqIv5DcRbB96llupz`D02~A&U^qr102+oOAUx()h%`*EfWE6B$RK`JQIrA3W0(QJVVnWR8$vcB<kKiXFlJJ~uzj{kGawy#;Big`z~i(E*wVY?nE>xY_DqE0z=z1=$OmL`sTd*~vN0fxMo2`She!}3h>?IU6eNKyDrK+HJugZ)O8fvVIQIi~g-{G&0I?Vt?iY(4VXeeb7`G8=9JqlEC~^Z>NazMOndA@T&jkq~2<w72AX-Z=E)cc>SP-{?U=X+wX%xAE@EDB|X&8=y;SgE@U=Uk@VH8{e3?#Y&nS6Lf#AAE~1Y=H!K*F>T2*t4&kte|z*h8Z+fQ^S^AZwo13ct?w2Z^INbR+U4b_080@CLBp=nZU<!Z(0bj^9AL@cAR6E2fZuAPn3HERNhj_z=1gNff(*NDz+^aTJh&`gJ6<B6jUqYz499q*Vc<D=^v!J8wqzOJgyjg$H90V^%RoR*5KUD!@1h-0S5nViaeA;393;jP@eOaa=}p(7+68qD?Lont|XDn-N(MoPkgwBSbW@q!8FjJH8;Y1A-v5BcLd@1H&=61JE$K1LHN{buI5X1b9RgM0g-nKViD#sY?9bKa4WBggg@X9MW78$P>~@L_B1aKp+S?iKrI^+=ZP0HpHD^5Con87)72yLx>~^FbE~VAc!RaFbXE226}^|a1sKuI|>DqU^qsU02+prARJ$FA5?-6oIoP7a$E_v!ZZ@Vi8DzcON>Q{JPby`@J7EcGxEoJQNTM@5Y{LH*tg0L#sb)@+<?PkqJ_rAU=zr20W2uV1s=;qku+d1mxR(FQ^!YPQ2q%#h8tsF;^-|3enEJZWAf1hVTja+vc&Px7|TMyYkH(8ngtKMUh6OVy4tp6==EBE&(}W1G9Fa*0VH5JHAaviRAu@P#wYp2X(HTj_;AIE)kj7wKmrP2cq*S}kcJ|{AQJ^<V+nfz!xHuwkHInkhtV<!_a);a8%xF`(8s<EO&x5JQd5X#`UT^WGsuQQXQGM3&ftNm7(5e4%Te?U!b6Blgh7l8L}NaRfWnj%2z6DtBM3`<!}&qvvQ0$%r;arnLEubeVdM;iLEY*Aqq@};4z;Th4r*6pgUf*d;6@tr01-A3RU_>vlI9{B$g)%HaYdH_U5Oxw$%!lq%E5Su$^kS8%Rz9+kP%ssBm<)$PX?f2stm$|Y#Gpi5@uk_HD-O75Q0FQP$W^H5W+*GP=rCK5JW*m*}$TTvKS6ALI8$ALYQ`WGyoe?X&^9$6Garp6CoG`6h#_E6fwLbCj-|>MRQv)Rw&MG;b0+bh|xlThv7mPZ`c?ZO5i~z37ac6&*nt|XR%1YB?Kd3b4dIFOfen_u|A(iBx6bs41zEu0HZi0Jb_v9KNyA<;i=154G_#+!fJpRC!t8d!(x$;F$N?3|FwN-lN`x;-e0LNQY>w@r|;t<27`->0U!((5FOzUSx3**PIp(cjv4d@KhO(OB1Q3#Lo_XuG$oM~FHxjShL&7%tqA@V>;T}uaAsB>@0<B%P16w$(^^dC^JLeNm6`96Pg)AhMsmUK=z>H)T(Ez?D0vCP^?8^8Y|q0)P$zH661>DEOf%_7fC2K69B`YE1feJ+387I+lBGB~Nr+;Tk}TfMO2Pyq3IYf~7X*WC4iiAbBqj(4=}86+^OF$PCMa1f%usS1<Eza1T)iwM)H+fGu^gPJgdL(t7sOIb>Je(+rW08t%qPO(eR%8=i16cMmk`A!7g;=!T?9EGTgY%wx)1`Jd?AbV6NV7ODuP%F6a|4`m|kSiIKK$NU7Pk9Y0lb%YXHz5Tmzx{<QD_9C%>Gf;%FE`apXuI5#tGt7`U5&qzHcc5vJheBS3Ofk1P!<o3sp9*u;QM(vbq%lp~8lVkRxj(K0bmEM?MST_qC(MnWbn*3mHm_mrpTc5>pj9i<Zu^@L6g#my~J6hE`bQh+qdkv=E-!hZ)q80APGh-|l)Ss0c@IRb|ilRvISQI7N}x{fA_MIuQQ1&4|#1_{!K6b>a1S>SZRKj8|#tmz`!8hgkBVKQ<H#97D|2vt)Q5{sq)DA*99p=dvdg+j#?1;v6X7OM496wJz{Scq0jQ4lMZ0w6#uMZ=I(iiK8Uk^sBC6}+mVx<H$~Ed`6KD1xi4g5d<1f*N5Jg#)@OaD0FXNp_S#=|~WdWmq)cRbc@HEW)A*t_BMrh=^vf#@D0ET(Ht>Q7|LdVgXvMMIo$Mi-j1i7KH&)EdWF*wP*q@)B?y>r$tksOp65ql@<j=A}t7*=)=JQ6lk;{tTO~Tk}CkphcWb?+5!&-gjqDu*JZJIAj_iQNR`C`!7dO5M4LYVu)sGY|8_w#DG8z+u@pE+)@annN-3a4Ae5q!NGHWYZEBK6!o(yn`$9PrHTz;U696p{s`LTwmx+~3EYJ}$QD8^M#KKiBkH(oy9smIfBnpKDNG#AU*ELX;_&^|3VxUN;1c0$jiH5r>C4gWQM>G})jsTd|8__r@H)4TMZA2ll*ocKTF@rGvr+;}sVnoBB!UzC50wWsj>5D*$IR?eT!S*bG#Ofj%?23z6g3%UHP#`U0K(4Y#3-yFW0N&FT(G)^f#L^s95yf#uMF1XYifFhaDPrMU1Pcg=7&wvxX-SS6h=s1<D$vmau_!17qM%p_#6qDEh=O7r5DWEWKop)(0kKwrD*~bn178CKQgSqbAO#Q$^8`Q?n$Z7%BrX48&{q8ez>M&QhEZcal>RUV&xQn=Lr4q|oI-+t?vu*NQQFl9QD9FV1QGB=i^V}K&}xGy9FzvJFh1t!#1jbivQ8ic8%9t|#DJibNDISCA`n<%ROLf})`*57sSyC(y1%-me$?uWC>WF(u`qNliH17KBmfRYNfa1rk^rEVB+)3VNCH4mkVFGTR!C*`cv|odehub85eu;LBP|4~j{p!9AJIUpJ%YfvCt~Fh2z0sv)*S&rAUmRwNOi<Q;k;=yM{G69@X#<PzXQO5(ul$$p%DO7sTu}m5;XwG5hGDhPm2Wjp|BK*c0{>KB$iORRyWom0YE&kKot@T0wN>|hBQblux2aRhfux-bb0}$66Nl~LM0YzbxITv%9L0)6H+NrekMnx1b}Pw%|M9~2)e*e5DS!8Ak-&ONGwkRpmKn#5L6ZUp00E3;X3yrMp#6HfUbyz*_;rKgBc+J2r@7<66Ie&D3B`AP^461p-_25L9y_Ng}S;U3hv8}Snpo$`HUP55dgI+r5XtZN-Yq{hbX9{9%8^YT|yyYvIKx}GYF0z59Qx3XqEQ(0NIl|BM=;v7_n5KFrr9EV8j5izDNso<wXEk<vbW*>Dz@+QAEKqavn!|A{vS0L@X4li6|%*69G`GC8Ci~O2h(T8iIzRBm{`PfG8t6VgXQdM4_<ch=p3k5e0;TBLL>;jcBkZH)1GIZKOpzVj~s_v_=#XNsU+_R2or8EHr|lHM%pL5&%5aNIXP&svYeR;C=ViK(rg45(5E5qXnYzKnlddkgSJ7I;tMPd2dxZwC5g*bO5)#jiVdaJ&dA5s4M58@xGdeB>^!H1xH#Q5SVWq7%^cY#Se=lZ_Px^4baBR0SwE6D5$FnV&SeRh$8r!Ab?_ZJ~SH2d_W*LT*G3q(uaj(p$`Rjbv`T{$b2ZQr}6>7K;%QCk;VsvRu0aePNBd@3q$%I76;@#6b`9-0ARL3C|BCUB9XF(f;++<7R*ilT~F;>fCNz<-B#r;NlcS)OnuT8c(5IM09O0MI&;rUmOBI4JEqJ91ECHDrF1$B-jV5ODV|D)g#(ceg+&@27HB0p6pm2nFlZ#u(c&F_4h!WAvwG!VO_>CX*^#f`<XIfqX;E?`^#DgMA1Q<%yrj4&NNlN2oS0&6o2uIN_zZdOu^)-5=zb1557mN-z{!Si11bpD)&%(?UXFP-Vou?u!;>#st4h6QOO(D(zHn`;f-R)hA&Ka&qmtrE7ligeSn3^99Ap}c-?D(wPcdLL-;!`ZpW>0v=Gv#y2DqKR2Ljv_M-OL~Ax5+gyc$aY-V7%cz7^N7=+RLaJ3coFF_tiX8)U?gy*GFI?7a@G3T^|miEop573l_e6YLIsN#vI(KBU#2-=PUhc;BI{iQc;L<oFYvU!#sgyWb>=Pm|m>Gz>^OI!vN%<P|Vr@HNEp$4DGqC3#xM0g$Ya1I;iYRLB8QRFY-a(SQY)&?E~)IROm?I!T@lc>)@YdeW?_-npEr?ih(cloO1$FwjY|aL5xdK}DEtqn3aP1D7-lMI|BA2~3h~8v_JP7zU(S>mFaGn)LysuA>uO)5SN@LBwrK!}FMp-{E=8iR;mGAho?4&V_DxEqd$dQOCfM@t*H=s#~%sylAoJ2w1W}V}xXx;0z#v&<xq(FO!}aIQSy2&SVycw@yl<!)G_6x5Pm5OrT_5$0wq@N6|%|W<?e82cQZ6Dbb-VdM!qLD=6GVvTPg)uwW>OW;La@5g<*KhF38lf&&&YD2UU=>%rK&-#~=p@N`T5*8*chG-u}$Iy#DtDFFfqE75B-6GMTkG!RCiSvF1rX)shm@|=N&ced`u%2~!g4rjq~w=D~Ez~)!LLc3o{9^7^ch<M*A#dN|amg_}O$VIORA~0vk+m>}Kc(rdHu6M0_p5j<nvgJT;GRbjW#()aF#vLt`r%oS!C`!V3>uClQ=xip9y4IlzOgZgSrA<KXGKIFE^_o(gGD~~f8){kDAxiS{)cfoow`F0&BsnXJl~Mcy)`_eDsTw3(IIVi_^md|4!#wME0yI?^HgKTV23R@RaYHimTKI1qo+=EpO15z=Dp?d{0RM>PAQuVED(i-=dSLGzWXsA(ZNiJ*diuCyp`bSxSiap|K;pAl$(RC0TP8WHtP<&Ib36yzvqkT#`rm(GN`pL;yKhN{vM9(v(xH}h(-a4pIsxC3Yz{t+$JzLh=O*M+d^a`U@^yB8Z7e8~&leS$LzG29M(bPJHtQ{>wT>lO9^|$kz5eDc_r#Wmxn@TJ;DJpABnNrl08e_~x}OY4__suq^H2U_{=DAxHY(4@5~qtW2ZS*!0mU##mhxKwit$^}_<WtYgnZrcrnRR75R9jT#A8nfpj8$2IFes!>t_JpsP;3EXqAr+;3g%V#OvgAK(P7gBqM*1m8J8<4pm{8WjzIe1w92M3yMJk9?r9-nMM^7@<7%#Ilfu_L@>HR0Y#F9Eq}mtEq{7U&1?QIZ%9?8VID9_01w$BBu}T%0+P+5r5GvOBwpV=QiWYC?*%~pIhrHnAzN=8WU10H52e-urjuPub1B~dY=cg{CEL;(aDZ+_;3$T1Bv=M;B#;b{=nF_F*O%mhBwfHmdAj84!b!fhTtEMo<Y)ee2wfN?2PdWiqMMsavQ6?SAcFi;io>mK=L@{Ub{$`zwYLES*xMurWM~2w67iyW{1v4xOO}N>J7*d&S(y}CL~HocWwr9&u?X5kx~7xA^NG7IhV>#q67(XFJmVAqEZ`I%IasU<5RF<_)y0O{oREwYI!P`!f_mB?0jRt<vJMG~nQv0>8^5<nJHK$p6#<EkD}rQOO)S8KNtP7L<U3jpNO=q}JX;02JV;LVp31lfoVKjPf{^*+Fi!v)5wbE`HrK4afF>1SLs2S{)e2Ez5)h{%IqnS}cix>!Ty!Y9G;G({OhsVXz+^?*8rrzFP?znsTe*|y16dSgSof5rK=%~M(P@u>Vly8}hU?G*Oy8kJwxAqZfM^_AB;Go-00la<NJ~;>Spgf8<(n=%$h(9jlzK@sH~y*>=~{(YM&AnafWQ^aR7szZW%52rMwWRW@1wRX%u(r_?tPi!4(2JJNmd?Fm3HtpO5XsoHb&rp=5VtxE%S{(I*BaP$W(<}C|2HA^QbNB;B0o{W?Ysk?cfz2r|86kj95t0#U0EGhojxOBpM{k0t(8PrM)%U4GcXs)(uQ^g!SSMI*)W|kO$m|mWDLENES$!1vHc~8}=npexwc#OrixeoJUJDpZ99E&0OO1NS1bbt-OAJq6#}$Mg$A8+QJUsQ{~x|Cv91Whph0wOO&5WvbKcLi?U=xEaJyd$}G*xYnPLE^m&}R3Rq6|D#^700ziZT0-9y?o*)YdKGCc;fxPDrIwz_s>K=WnUF>~1C%d@wy8+p+mh?mwhFLZj7O-GCEX~R`e=_V3=6^CgbgA4R8O;A<2Nwoi01*dWNTx}F1vHQaOL9bfrIlWA9}TPt^Q~4DphB@K(#PE9$U49HjxG)IF7mi!wY%VYs!Ka~CQJlrAWTHF%2Rix_OvYvb4(sC;Iw5yj*SUf&UG=N%c4Bzt51id3MK2kSj^Gb%923&)c^CLn5u=9)t1Rvee_gjhXnZ`gVXR;**<(X=A+wy5ubh9@v?k%Lnz00pO$niK{p^G348HWguw9l-}~^CuV2#+51;MDQa*n}J32Yui>H16hA0a5VnTTs!&dq*)qX92LB+P93ioP3Bs5BU&iGJGJEBV3bJCZ(Uu!be5nqlf+lz1G4Tjzp?Zb8=2)YFjKiI1ko6l!jXp8n^+q^tWZ_D=KOASLvJ`x3cF-Z@+X~xgZ+oR1^{{h`hs{pary;y|@LzX4`aovv4`m6Wif^$R+Tb1p_$9{9ug!P*5)r#?-n+9abUR*8DV5p*CA12Jw(`1ukw-<j`VeW3PcWpiShAB(-;sTGpVXLzJ_&{aBHlPmQ*rx^KdDm>|ci)dG6a6YoZp-%LTMxeFw`KeAt%qB)TmSZcT;%Dt4VdD+)+@s6j20`RV84}$NVlu-B1IPM#V$6d#Y*nq=(YK_s3BRqPdmVutI5ifyANA<Lyad?^MxPuPvK_py;?HrIi?v|vKQBSNDa9y+H0lP`iji@?%~t@)`!B+(-Q|5)H}RB6cy0}S+P$`YL_&61&>wPK74cfxh8`xl6&!y(y(d7l<w6=Ym9}uqq5cZX$e?SnyqXopDnmMar@LlR-kv{QNZjKlHqKdP$X~PgwM0b^g$j}DI<B|jRdL*wOZM_*#cy1PV&5J!polbc}^m{CVH9h9@9;QS4=+_o?z}g(yjyVB$q3WmtF4jWH48*>p?aSY(fI$>K<k0kgesLB&*!le6KAGvtZt`;^4$(k6{8EfC3^LG{>q-Ko(S(AbHi9IX(vPPR@XkFUiBHrHTgq2r+*u10uK3?sh$ti1yQNa}1+LcE797M>};P+1ab>Gu`}6NcQ!WeLi`~o!4sfDE+$(a!?*6;yL@632t3TKZH*;6#=GrvGhBU-owtjti@Tq0kWv-X0xi&yMZC|hAIxQ;w;sN??Tq0Dh{#q9!A8myBH}(u}QPa=d{HkmO2j{QAAk)52hSQL30kl0@gL6p?z;Y4`#$c9?pp)cxbmAVmkZf2(Gr|5lt2b8EW{$3^V@u43UlI5=1Uqa3rzzJQ_z-ad7-8tD1kG>&zd3cn$wP*TFZoY;ztENoPIyXlq460?Y^_IOvQ?#B+|B^tr<NGJE?VRhVEvrkP--V3miMM`(rSGl54H@=yjd!747ir+>e=2tId|U4TY!oL@kUs3I1r_S~ZZm7CIb=RL{W5uETCYGXcl@C8vHdep9{0Xsa-6Z1;fjM7f<9_5)T4zg;W5gZ%jrcw_t3qy>2<@N7p`6}462lL)8V`bGVeBP%;Mf6aU-(?qdzHC;SzS9o$PpJx!Ebn8L_G`Ym;J=Wc>bQ~RDiPRw5YXLLRX1tYCL?&woT$3)7C_(fT0kAlZ$Tc=dCo_7mwp#igt)uyrl{H^bU@Ul0T$S+<}kr#wJ=+T;DxyKiaBrX1XW4?c~NF;W7+Lt#j-2@;k!S+`qoFU|M!=!e)?l63vTrhU6z(#!4xaO;^Fhtp1TyqT#kq~-j*V_9T*zJd@OL{^4yRZ=K5QqT>dtz)%S{-kJ|FkGXkO*-jhPY7#_F%{v4A22C1j3L@^u&6vpsaR;t2bLAeT#1w<zt8WNuHcvf`6p+VsZuXh@yd%u5T5qytnJrfQOIwxFKRu)Pw50h@S<s`?`zQ$BS0^4svM;ctJP0)8arz`%(Gvb}!Q57^x_{0g0EG8Mi|A0Bj1>v)-Q`@D%)O3#r_MJOCwD;WQom(FOro9c_0Nz(!Y^9dzWnQ24F8L1-W5c5s6FuXY=$XU>+PWafI_1too3uHH08;1J#b7x4>}j?srNx-DO^+o~zqNhsy!OUZVKfS7{|!^)bI<d2u_*xMQ*0}>Z=;*5qCVq@PdDeRW(1YblLfb+*}9i%Em_runjWGfD=3SY?RFuVo7byZe#tf^w}^9g##T$v%mWLH-g+W&2ahH2;4Vjgf@nF;SR>~*YksT74s{K*zVTzc=oMRT^$+`lNl)yh<^N9ei@Z|vf_|nK(L)Z41S~q1u;@s`{8kt9K{}aC7vmv$F>#Sn*D{+7`&l{}w$2itWo+lb-3x%u9q`zPy0WVUZfMi&``IbQoK44LHp!O#3CS|rzlgL<#-nVQvhji>i4(dyFH!*HYI&nRaIXn*rq{tU10mk}bTnj1I-k>*a9ONb@EUgZN?M%L!tTH}^eoWOG9G1vWZX|s|B%TQj*|+1eBit{{ng2$ced2a;kTD9=cE1%;)`m#VpQ)-nmX$ZAhgj_H^OD{V8O=Os6W0QJ08pigFcIsJ+OTC=0jGVz+(#(<Cdz@ntUboNab>`r^OEx({YDlMt|AQ#*^6~0R)wnMZi@O*B^uJfmsN1qPKH$kc7)w%|Po|gw}ii71D0}cTk%iI(E*$h4Ex6D58AYy)s*_+DN)#$_jaG_~UHJv1e;zfw@hfWwvd=SziZPs7qeMliC7CU_ehOR$Tyr?FwE2;nE!;l{E(T=PQOX#?T&pf~n;P5X)*0V8&S~_Exns5hTfSHT6(KQ#{DBc^1#6kR*NO+tAcEXQN3xoF{O65NDx@k)Wd9rvC)Ow>}$XY_=SX7#v~;y_D@DzS=IR=8Fsd0S~6VGZAistm%J@?#eQsGwcK4uunmz%kg43T#hGjk{V73<Onu4A{!gQ4^HbyB7_MY_h2+pGaem`A5jBkzc&J~G5On*!C<)@4VGxu;)S<);qCc?V9d`iN`RfeeL)SKo9t8!uyDB(GkIPrHJq?y4Q(6E;HAi<aX8KZa3cwP!Yy(sA|`mWY8eN&bqz@sOV6J0eDxdwKii0aM8fqIc~XA(jVzb_{%pp^@PoRMHY=*<GEttDaOrttxnw!@w8e-Tmwc+v>K^Z7{8eW)oPloef%UMhkKW<{-Z%K<SSSC9TKeidTFo_r93Dz1Ljj~ng(A^8>a#$!!^ia!ZrSlCpP?^SQlgu-iuiCB@noFMr)&;+-0b9Y%D7LBaC`v^Qt*tiQ=x6^_zLT@Rffj+8>)oBHXHN>G~|2+%!RQ~uDaM=W}-*ZrovdrSQ*GQt*!GkUGe9+V#usQ%^gb&x6&B7dO*gE{v5Q48M0>dH*r(ru4{MAflYa>m2{)Ub(u+y@wLfW`+j*}^#%-VfN|)7%DX(tf@2A6p09d0!Wy{tx*sXv-WOi2g>xg++{yYtcsRNnneO?vrhnwyn(q0wrhnwynsV!(x11J9BNl$F++BO&M}ly0WEp$kf{e&rcl|Otx9`R8-PNZ54_$4#Z&#cCv0ZJ}gAcsB@mT~P_1^7^mvnv00=0LW@?l@wrhLwOwmIMb1<v<>fueQsR!~E_5WK2Pq$CB*9e$B;8F%C9)enAo_4%Jr%j15QEQc|hA`b+Mcae~Vp{75E4BJDKuHm4{%tNXo0-a7+Jf96lb7W=39Sl~Vp|)#k-d(V4$|i$!GDWSnM?n+#G?`CF*)W;H^>^!R33_2Xw+o4^YI-3k7Jvuc3qZCU%|?TGz~CDd@sp4rE*Bqsa(>qE1)lhaL$j#^h&D)u)3`sM#Zw1=l+$m3|4dwF+z|E`Lt4K)ydsKorK4mRMnnnY+C4yt3f&?P)s4i&Yw-gcOvV3(Q|Q!^4MlMgM`!eMxcwzr>Hg5&5F_8DOBKX61YJhqMVb-<%L2j$#m&S?JWd7^jJClq+;EZZ65Op+357K>Z3YW8+9)jgCc|hMtBA8rw&ZWV$48);Rhc;L9kZJ%x^cmHcNbZ-Z{4`iD9Wms4W{vQG#xD#UK{x)Sv4tX7!K$2crji~7n47R)t|;$!vAK-6<Ub>6U4_d8nEd&O-9gV5f?j{(t}M~nYQ1nRylN<9?I`0(i?!NSI~Z8>wI<Y^NvMnh*S0WpPBGuHk;FurP!I@LZY`6=97^IeS&T<OC2A#E~3ym?&b1t3Rhfiybn$k20u6(snu{8qIIyF&93Koybk47r8~68D{jPr6MTt!+Bi4BJI<XZa1%`>qD{QN*L7YxELjtsG$v^PyM4#=#bC5xGc>N#V|v1%-<phvu}!+l5K0t~-g~y*vix-8J{`dz9rCPnjP{$X4A|^^_1zOGJhAMy^=^wVsg7>($^&7Ro1{L>hhcS1!|`<d{HGaTyzpr|#UX<ZN^+KE<tpQyy+lz%UJBD$oLIxGpRoCKk~x9K)27UOr!3>&FEys{IcT<+^SK+-wp*5yVU;Epa~)rNiXEY1bt!`kFv`-z2gj<Ia0-rCKU<{z{sKRZf<N>uH1UaaR~8rTUWT67R*tBkG7{U%Nqc`WOVVUE9Ky#V+a)6;ZCZj#vxO;D;755)@NI~t6kkoF8Skbkqw&J0o?q}^Q~DChmoEOi%vkBPq|lL8qc~6=cJX%=_?{EtF5F~m_g-u%F^{nMIGGPeqXBww8*WQ9@&Xc+J&gP0WHe8w<8hh>xY@f*XoZP4N4lej)5UT&Nao`JKlH;%u`P@389PNEsVyYFgCw2C<N2UJM2u!rm%EA{Sd*gJ;_<94ppcjDK&DCvY*|Q6rc8#zWH)rV5^<yu2ZtuB6dMZJMUGibM$Rc^Q?pesd%l$o;vOqF<OnreOcsO5c%DrVd{^<d+6>-k-2ap4;c^+BF#4IayTW_wzggPjj~azOW%(zgn;P)R=s``64t&bYMKrKMIToOl;*_hMJG0*ug`t@pkKRZ8x~V|2kg0`T;z<5Y;mY$~#UEF;M(FZ92tLm@4pav3NxTyfIAS$@5pDiHON*@>d0?Wyp|(W_Hv}k4Bb@Z_bUAMCxx@33D3rr8$yjEIYj7UfLW;3!Di^Pci0Ek1RK<J6c|*V>khq0MylgO;O&3W#CRk$2PnpMA)QfJd`RvC(kn4JSnlmS6bfiis>}kF(5cE`tVv<m`L&6}<<_HH@$}}RhJeT_-q9=@8ohSV{8;<)^WSt)6Rnp_L?-8FGH)-fzvl*KX;$%EUA4`5wlnH6l052URfKrNs47MZjC$-F5F4<@?oS?U;bsT8NQCc$e*@!<WR4a<tGaK#<zO9JluDgRH7Kpy3WwSvqL;g(}w>#{#I4XCvuOhujxnaO6=i9wVqbI7AcvWaXyA>GFvh);>CAZ=gwJ?ka@n|%RXCwHyZ`tWRsxNc;nP;;pTlU!q+8EcY3+8dsXXCivPxt2xrt@qu9VRG*e;sErn++4zPhxme=lt{EL~qsNwAF}Dc=GmmQC&oF@tm?wGc{76)q);AC_G<{!S(np`8V<G`or;%&Bg=x>~3xIB+9mVRnU%`vVha%t+J?SRL$*jXWiLm^6Jb-GLs=5E#qM_i+$EbL3e=GN7<{`3XSTwD*hXsM_%3YM2yB4=y94dqQ6Xr*<><aX2U%RVxiowhI++Ptc^rg5uVv^nZoF%K~siDe>j_r*fd7{ZYQ*tE9#?PqR;Yn;IniE(KVbGS5OSyCFLjvejCU!JIK6rR~)y63U^?|u@w2WTfTzi?MWL=icX6FMU7h6L^lBH;Hd<V&FORMEY%)T=cIwHbG|MS2XS)Rdm?-yGzR&i1FsTpi^{0$rKgM8crneA5$wE6{?&?$4I7DUv*Bh!f<|7Iw|-;8!o0XZ!D~f1EXZ)R;_&GbyO|a1s0cWk1N)0G+uvM7wE=boVLI9pL@_T}S?1IaKT{P{xFwyYX_la`=5|)rd`bUaI2VrBb6ZCIr$QYs4=q`jE|5&-0!IaEAUr3~!Im~1-k?jE{_bQdCH-vLPf?C2C&W@0p8kPMxW<b3UA~6oueK78rEq>vK%$2d!r!lk1Y5)J)szt<<7S7E>#U6Kr3GnP4q1P~7E^{sG?4-+l@oIQ;Uu)vVKSI4CyV)P0@K}ZH>)-uJmPQdY?IZI+(=G-F5ITwurfz%Rpg^j(U5y5qKDkcB%4oXY0`(D{yQQ8mrPP)v&C%MXK;mbN-igPsYt=f(j977M8RYs#aJOIna4CulX-tI7-a}bXD6kzWI7!7hbh8t$)CnoNnM`U0-Kz%%_+Cz*7-(%uYi_q(yZ(q^8W}2#%+iqdfZ^PnDd)SpsRt`H6rnu@EOgs<sh5R;?##n2|Aeu4<5Pn`1aOC#d4Trb|){nN%kH!l8?u;<szPqQ8MJ66<ZhFw50ka*mz{oft@Gw1)H$RV7@?|b5+FL1U=5UQF)!+xm=E?*>E_Y;j1gkUG!&-$m+X>pABZ*6rS;q81joWI;8hx2qCf*ty}M?k^pweYCNGx{Fade!h%2QF`J_|!{25df#c)xPwdvcq+O}@;#I*vCX{z~XSX(6cn)>7-^v*p8}0^{W5SUnucOD!93c&}(i-P6nl|ogT=dox1w7EY=Ld&H{0TBv$ojKsHkr+xhIV{?Q3oz&w{2p+es>&Pl6CM%RE6AJGqxO#`hz~Q<L<I|^OB4Qj7O8@e6g6u3j|*+$?zr1M#IT4aj{X+)WXO5$w+K);`2hl;d)wZ-YXDyot-iA37CC%1`0OZIjP-)$#^<V7t_7qXRJgnySwsl0++E>eb%cA2BWEWWodL$kb|o|<pp;-=a3hl^O>gID~2+dCGF4Jn&@d6;#L`d+%lfCbIB*5ieMLIi57Kt+X4zHRKnRRS@AJ8L5#MdlG`J0%IYc<b>gkmB8(}f7vW>f@Ndh?PezZpJzM8By>I5MsC(76#5U92qK-~vVMSB26-JXLyG+O*d-?b>7e9JfM#pB`rqlc-w_Fh6GI~N;8&$*YO*hJZw~-mpGEz>p-mJwDb<XsA7nBklwckD#?u|<;1**xa`rr`O`_1I23*QTjo5R6ink38VVv6DPdNSw5RP<HARTpv(yTcRWWI7bH$OMiI_s$vbQqd{BG+K_*Y`V-AvjwJ*+hq9q;WTT7O(0s7wlNWkW5mHU90-Fs$TUYwhkI=SWj;^25t~lua0w*n{L;j!u^akc&3YXEL~x0oj{CD=G91ouAh&}tT}}t_V!2oh34HX{1IEqrPed{xPd(eUSo73buVN`qBe*9{^Vrajtg6e#F`4h#LSi<Eo62dsS&`qCl>fZQvrB~5WkldR8E3O$8l#Cde^i`j;_NS(?Lc}*vu)36DCyr3S*6_YD98=VRVDsEfCo0vjRuneo6qnbnE-Y=U(TnCS%TJIZ;OmL(ndYsWc)=r8*Ja^g?#FxH`bmvn<5vs6u|2uV&hProUib}^mbD<BGrKm_EkyYK+g;EF4=s-zxWy2RQMnM1LbyN>5d4O-Dl*|SOlKSJZtmTS0e3&A#?A(Dmpk8&MSITxTC9VHc6g_Qy5oSQL{3w5MCCM;LFs>&cDx#4zTC|?RyiuTPn7~dog95l(!057-G=vtwiL}+x2u`l(rk0qJY_&E#q0AEiz>3-7m=LXvK@&)v$numciU0sQey$Uz7&BFgGTgdyoYO5Azj?7PsB*e1a6xH3?Uo$5g$yzxp`1p?ckOkUe_uIiI%jgst4{gX6Y1l%h6DWB&j8!v)@LdrcP7x&>^-*=c1imQve7EIpl_uo86e$e^M}8bvw-`4^YA4@Sxo>0{7Ma}v-#r-Qo&LGH0V?@4z(+Fna`f^~0*Q3W5t$oX8%XU*E}l*h6()Gei!oH)B`+((=;Y0BLvquaXrlhU>?xNTq2U)~yt7aZR?v7Yg$%|jI)PCAQL9A~>O@MhzC4{jVky!zcY{_wfay?p;?FJFA`<%?gweDObDzW5#gN5I>{mt7@Z(H!TSJOGxbuJr6_V}Ma5Oq5q$OqU|ds3~zg9?r+{7_Jc4xs2_I%^}-xfBQ_6A)jx@NWLyoWK$f=zlq6zGU^ZKGd5hh;Ls{*U92(@?&W>%9Dn4h;^1amLs8c~D+Fk0>*%&DtY}9c!j^K^2c31fE*xLaaa#~V0!c1Ji0*Bo`|Og=_233KkS;PjULGOkBJ5h4vvI%AX2=15%vXK+mI*grP~u`OF{`Ynf~}Rumx^mrQI4cn37RpF+X5=tYB)>>lL_*pb9A0W6%=&C8%u_45-;NvC5t~`d<f>(Bs@^pc>gBcQtI~;Zc8Bknw^E5$kV|j?N8?!#>Y%ZQP9zsO@@}W4>DGh`}~d8umN610VmU#W$A1-PbUe&Kd;+#pXkXM+niUY`GxGN%svM)BR&yfx^#Cc9F4u!(Fj`Q)zTMw&^jVd0*=VhXq2$Qd@zGwR-0{4twH<!{%kUg`vde-0v)ZO$|aS&FZD`1+9O)UWK;CO*_)bDL_*_|%!XjeV6n&sXlmzpKH;1OuBs5*w-H+WP2BV-oes0<Y>eI-w~gK_$Q3=mivFA}d4EHAG9a)KE4j0xI7d*vj=L+$DDkCpzHDH8$-Y6-7-<&WkcEWv2ae_sN%zo7L_AuxL3!YT`3o^QD1xT~;x;y{;xip2Y*=*CY_|nDnGJ=?#e6=S_Yo!Q)%*^lz-SmxvvIndr3^+}#MZt@j;}Cdmt;@-Y%rRjuKrNS5_a>n*tublIl8<r@Q%ipq$nR8@mfHHa>A*W_#=Qhfe+>16z&X14ITz2t#;08t+UJ{C<~382Grpb*>k?OKpSAx5fs(IEm75w2AI^T?HN&Lt<J(Wd;vgyXhzspg-#Kvt&xtjC!xqHpA%V{^DnBtK;*VGdU8QJRi?>s#4<D$ZN>JW0i~Q$=B@tOW#*>0w1@5<z_WLqB>#+C@8bblB8oH}ZvSs-VVjbh5jFaWwuIU#F&j>2@c^YfhvCcFV42RxlR>r@d?S275Xp!7fL7JGKb{OH^JR?Se4KBMBI-8Pj$BC4Mbz$-CXV6f_^1%d71TH^MxMMt&@$kc(ueV4a9c#7kyDi0d1P-)2ea{VxWp^uNBrxq3(^{>_{C)iTQV~BGGDic`eN0i_C()=+~qT#$J4<u8N*b(Z3jUg8thr_`rP1P#t3J&XaDrzpo$u3>!VwpgYIO(zsq#KK)WkAS)>A8yF47G*|0y%l9W;8XVN>$hduu11s{)l(L39yE}}_rttA35306sbq>BjuUxR(R9D2duRrI8x-MZUqmz)*Ck(#eoXwH2kYgR?;)Oex+lqa@78_nYR6yC6mvW9jo4d;{PARP_SBIQvRBbl;nFrJRk^!bP$`b&m3u01Bbl%+@$bS=}zyijBS(BfF5ellQ-Iod{6k_Ojom@MMKcr>4&#xM1bAkx-aCjDf_+sCa(6=^h<S(0r<@5NbKk6|(47hDX6<5_=#)~RKt(tOYIEt$T&7)|;6LK*{)McsL^&dEy?Jr-Y8TS8$gnJkRax{Si}VVqB~n`RxO&ic5mh#rvkXj$No;&DNL4C5iUFh=Qo$Piel2@NUp3#z0AjbZV^VS6WJf2>%(D)`E`L3yDkvQ+LuC57SmXwE;-9nyuPEk(6su5Ok~UwiIE7E`Rex6Bc~&Fj6Lha@nnj8$SU2p>7}6q#Hns^;LXsv_*DLAIEuqY)ZOPO_xnFF=Yqkv|9yN4FGsGCDSp28($-AI^}+^CZhsawqa&xtz}yX*Pjhj7|(7W&X0d$8DjsLEBnRvRcI7MJcJt#_ig4HsDJr^efLJw%ulA5}OG1YnNM3%--n7o*VaX^p>dn1l<CDWY5VrGM}?#yj-A>T419_WU9$5c&f`YB>r_0@QjS1<tYXI=yeybDr?std?E@%?%+ihk4F7vjO6-4dm_{EV3I5|hVscy&UO)B1XpA)AB^KAo5p;Mhm8Dr^ngyiTMlMI)nbV{c6FXzk`wB*Kc0`+Jei~Gx&N4YGOGslvsFWW{YY<;)R>e<B`NU%{uXxn-<}X;IHzLPPlxe>jnk1wii4yvW0PsWpQJFIxw?kL&4+ZE%@fAFUkV7{R7E=KqtL*~!=q9E>TiB@^_ySu1>MW{fAaFhH(tK~Tj`hoDcQoZmM$;Y1}_Wc{8h#IIXBoUw1Pdcg#?3}py${YInhNFT5J|r^|IwMOYnPYYoc4KhT2%d$G~hbM6SS-tx&Qcf2k;)A1F$)-Gx~5B*V!JnzKS2HYGpN$#OB7E@Lzy)l8<oiX-~SxJ6ZGm#j?jdicZ^Qt3f5*W1nGI?=@$%_+)MSld}8x4N^_201TI0N~)JMNmy~lY{j(e4IAN4x;TjClV07^#CKtF}vBsO^G^`Dj`<Pi$#ALGrnj=aOn~wN1fAV1rzd4F8SwFP^;VOl21!cKh;IlE}#B_f2gw*E^MpIfJ0l9qqo!+5aR}4k;dtAip0^iK0qYW;>hM(1pxE|N<)A!rTCL-kSxd(a_LrMnVct#+;ur-314)GxWV;UZl%{nfpD^bKyq6}dQE!+_<Y5|MF-%VSdzJ^S+YXC`iUu{a-P#cJe~JPaLldG<ZfAcB2YvNC;3XYC_ZXVLyZn1d_pGfMQp;Y>VCXLcPTfo1bj7heqJNb_LH`NLW&%Xy4WJ{T1Ke0q@yo?uR%K~p5%coFYwGOjip5i_*cKFgbK3SC6<*1mM?#T0MT6qAX~aXLDVO00fDUKA`bnEE+VG)bjkWGT}<Jc=be~x4v(h&(PWw=(<xGUPWe)FC4IRaTZe^{6JF6fQnFfaASRd>y(D*bg+A@w%mW)kFIbruP1P%sq}i(Nt$^6pMh`(P(MBGZ&VI3{c}(u$jA#8>952!8Mqs12>a#2=_?^{fB2&Lf&Z|$5Kea{7Er}^l^9`Qep31Ty7=404?6yIAO;5SKPYv1^#V!+zn)NozoO$7?uA*q@`IRK1S8P`3w#w+CC?T*A^`wc(DGmnBpY>X?|A@BQFB$f%JY%#=h2v`H43lTNh(OC!13u5^o2rl=3s&{=wY$K2*21Dk92Wg)bZ;G6aLE%awCpQvK$L5l*C4N0_INMsWxK3e3Wp1RcWoOFmyu9&zr`^Jw>5~;k4p>mbmiaFPSR;QUL+H==zB&d7tM#$`J6BHC(xegnra4%eSz~mfx|vZTIzx(@pw6(C3B>z&_&o4r*O>rwD^-kiOF50U)g^lmYCxM4=|Z0>7+j%qcqk}w=vehu_|$&n+8M9ftU93{eOJ<;;*<_B<-UYFW>+9%lCit*6Y9h;N^?2Uj68Qe4<k*0}VAVU;O3E_rJ&4vW=g}RH(mv`Qm@ce|)LS{2KS2hW_g1`~Up%{U6D;{{7|q-{-Ww>^NiuzI^eO_HJIj_~Og=e<5yB@V@!#^WS~*&)<3dgP-l$B<dxc|MJB@%SQh~aNhs*Uaf!(Hs@CVmu%%{FJJuN<%^$4{%>VI8#k6p{_mGBe$EU3=-(LrfBFsHH2egv{^|3tUi|XaH@_xY;qOcQ(wF5w_IqFHpr4Hf<9H6&5?3Gm=;Pn~a<6>4vmR38ef7B?wte~P``_jla##M*zOUcOmcHm*3}3=s<mqP<b8Zg5q{hbAPh_<{LZ@<A=8SEU<(w>ISnB8(`lr<CFYYg?V-87*I+NRB$TK~9Ds_hB$pfz<bcC#7+tam4s(Zw?;jxm%B;y9JaIp5UL;6STfrsv|#PKD~(5D?*WLm9h=+VisixnICX|Skq(L!Zch>+5Z{4@d*rHCbze}g2e=?gggpH1N9AF4{1Bjj;uf<49?poQFR0B)6VAzldHRw0J0bU8&4=uC%2;q@cF27gcN*4oevUF)%Ok#G{=<aWCNV6+EN2Chukx~x{*l;%L;Q#-!2!in_g0*^1Z46$dMuO$N<QOlQ*9;;Q2qd9Gz$7pp70~9E7XgTj?fiLBzsBzG#RG+f$uY!K5Mx@HXoOZHxK@xAR3wK-wGBNbfEMmbYP%#E_#j)lgnmzIyFwV2^P<dNqoe?ADlGOox?IN>vTF|4|ZCT~wmjUo?cf?yNd1D%mw2v*v?#H2NydG`M0nF9|6re%(kmZ!wCeYPx%PJQybcAWRsBzGzY;zj3!2RD*l^$oC2N_%cd9|n0(|B-1y~XF{N(j!0|I#d85sB?VW+#f}3YCL1k@HS7O|{D_>a#qdIkL*dmm-TQ^ed{;;}p$S>|zd(M3%D2p*JkKsh?!XP5mBP?q9D0gtpS<r0v$#0O_dR!s@ZazI2*lcdQ$<*z6se%kH&x4&%JtV@NX4{zJQ}WOd-#-WN3vy3LfL@8Gzta~b(+8NlDWf7?T^mo)bHw!5;G$=Y<wZ6deZcClQF4E0b~dMK-jzEp%3&=399v&hU1U{Bp%SLlpY60a)V)w#+6q)9qM&|}G?etVlH&FfuYO)n791Br0hWtN_0ETw<)v8r_K0OjMRt$^%#WIf)7GhGDH<hR6E7?&X%;H0f{8O5>|doyW@s&qLj+Dda!DAscLLS!3QuAH=WF5^-feSw=%l@6z78*Zm<0^h(Bw&6C~#`_BDj8&oAdD7N-j4WVuiilDLgGrX7BRBz~sdjlXXc8c`bq?b~=)we6$WPlkhjE$330u>@@vN<D8RBD0^V81?b*7CNx95{dJG0p1pv5P5l%Hye8E_c1$6k!IIo=cIoLKpx7L+|6>9bY>&CDh;O{WJBbTw_rEF65UtA7_`ecUGg{daU>fVOB)`)h**m@3cwd#Wk|cR!FuKBgJt-h+>)!dgdYW2Jjw{#x|OCc<#XEMu^Hw83!PZ>{&9sKYc-9Em?ekE1^{Ryk%OYutZ*17nywG-#0f&tuZs=9pt`a{u~fb9Dlau%LH7Pxu+?P+y%4wXyCH!HG50^W-;IoM&51k|i`{Ix?m-=IFw}<t^aRA(jPgXyS<+BuwNnoyyl;AnMJwM!xYPcz?s`L9*Q74tDeQgJ1_63}*+<F;SN1o)Ja--e{^Vb4-O6xknpKgmK=h+FT74zX9BJbYiOlopiA{09!*L*`_KJw>ulT^74S{2+R{-l&jxi$Va?f6$dVObifT-wG#$YZE>IrjtNhL(**5d@b6$GoDIF!EJ97(S{D&CiG1p?f56vF!g{mYiY@(l?~bhrJwE>H&(HEW2Pxp71y~bmVa8ji%WR!F+_o(6E%ue~!`)wD_^tcH-(KOriiy@hZSQo2hb<+8dRx~8ztV~FeYkAn^YCwCc3`za0L8i^{EMARIaGNry!(*}Vbth$13cu!Xf$y(N-W*=g%I7vI3W;II3EsK@J9y&{$U$yA2Us9Xzjzz{Z*Q6dhNO!lVwfRuDU}F48~CN&~l;bAvFeyHJ8#<!3!=ZwBo<f0XMdVWFRKBMZw?dD^hQi61+$s%S}=B@AZVb@uuQeMmF(|tqolGs1-{pjr_D};vOgukjKKH=K~(%-EWHmL+4Cc^*#O`dTl`Yw839qYuZa0+BUd+r`ZMjHE%CZPcvtAd#uWWQ^(|>$notOB^dvjr(%n+P-f8=tW;Mlca@50cJ!xFYou@+CA6{{n*FqvZLD?w{`m4)S?-vk%0f?NfwuG+8s60Bzt1_RU0}w;r=cI2_RT&yOwombk*u$6e8f_weRyp%IVjuIN=#E_p;2IhcV__81?|ru2B4`he01g<G<j;{Odtlz;X$=7yb=0Dm4#-)iF6iViYN%(RsW#c?z|sqi-KeEOk^%^drP*?ovH2wl!tzDq5TXF6ZjX1h1~%-oePkFE{1=l{qe|J^oVE-`Cyk6CVlUcZLsCS?c3;?*-J{z;j@EgYqV&rjk*O|G(;EaYkvS@AwK|hdqYm+Q{Sf6$KnC1EVph!Vn9&&a}Lku&-rhmubdEw()u1k=5znx`Sa(!iccOQ9T5@#{LlY9I?)xO-ZE5KL%tQ+j_AOa<iL0H_ul)gI(R#8GwiokfPphU#R0$n02GIq?F4KXdh#Wa?E#m(By~8Et>|EDBOVgB#)2m}ahxE$_&bOd%apt)bjUDAmPae2L`HCvvywlgHLDQQmIir+IR5;MRrn`Ganu$EnIfLr6Ou}59=2pr6X}`|KV@mVsm1Wxk`UewVTJ%lFM?qgXNGYG7H0%wQwX2g3O|cY5w(Ru*2O6%T$~26+jd{H5VFg&8sCnpi*#M6jWS<lyIz^)xDU(XNEQdbvF!P}9ewQg)fNRA#24B9HC8K|j%zu(u<PshzWYveFECg{*IggSK%GcLPSIIv0k#n45)0X?*mw=_I=O~5`}e3egm5s(w6_hwiV(YIal1#u(Att9UhOrvaJ$bue>Z2vXV<LlNw2^7uOEN-{oj9Z^@Cr2{M)~H^Sv)1)ZyVx2oit7>eeT!Yfp~f{Nlx{Z~PsGT(*aK8PKIUexU`_O?9?|h$pfDLck^n4f^;uzvTbD`oX`w`o*shRvzc8m+j`}zVNsF{{Hads|fm;yk>j_ae7v4PBHr5KK|{0fBn(ly#DYX5g|Ei-fNPx41xdh!`DCj?wgPP2_a`QZbIwhvkml%-@5wR&)@v&SNwkn{VsoHPOD%1@YTP6?#(}Z^XeC$$G2y_rw04A?}<n8weP+D;$Pq=%kpi;4Yby3v+!SB{q;Ame)MhrKLo!ligcSLO3~ZEzw!B3-~Q1be*InCbkS@XdLdWe`sm{ie|Ys@KX~=!ui&TLY{Y*N_WS?y(d+;7eg1ERTs3U7YBmV@FaLJ+;m<z)&A)#9JN$s3SLwS5_=~T-`T4J2fA?osU-}^ezL#HS=t5t8>C61TufF<2_tBp5ewV*@)-c=~Uj5bgufF$F_rqu>!fl?MH(P}M3hzE&e)aXAz4@1)IGt^aAHu6|e)G*g;zzZ~a;G1>`sUwX{otEdfAIzPVxQ;2OS5Z)#*lZ#-}&0r*ME5R)$j5S=Uf9T;%xIg=Y#~mzE}V7gIC}F=Rf?@-@W-7?iK5%Y!LA0U*X>#_2Dtm(|SuGj(`aN`kku}e(>=}-@f`6{JPht_!YkT-A`Zr?Qe)z$d@Dqze{|*AN|YK*MD>M-#>6KW5>rrr7ESdum9%TAOG&7H{bidbG`W)hW*_~Z~pG9S3mvn>mTDL&-wW9ZjRo|>mPr3^~0|_y|-AQOMLymzr-7R^Y!n%`RbSOkXSC0AwvG@??3+V!`nB9_-FIF-aS8W&=~vrw?F5j67TJ=|N5s0E!=kQclPG}Z}I=~Vd2f!{t9=r+8OfReB=Lo{Oj-VG4kr`f9(uSo6{wFOmBYnPp`g>`z<(_$)Nu2m;4js|JVJ<<=!)d{NP8gKKH|`FXG!to$vb(FFv~Z_4`EUIQ<N}K)|2=k5|9`!VTriNaD|CO<DBHrmA?a@5vx6N8daXo~M{knEa7`>sPP-+s}Ug!7UDq9=AXt240yaPMPpLbdv8#2&T1%S9g$(h1=PoNRL@JN&3tLEqZIx*CBFF-ei}ZOrh6^er;2f^;wUtvocSvc{mRQG`gXnxS3XUt;|lvX2PyUS{1g(5{R3qq-yA1S8^f+@aQWMtDH`<aN4OyXR`}9aWJoo;h>XR7twHle{R^Xi&6hN)~JtJBhH#!%bGw|m3&qmWp+}R`IZleHRup}Ww&N)*6u_&utMIgd-#}F{r-a+Ku86G(+dt#yN?mxRCtt4>q188jdmX+pghh=Y)$g<qAI#&@`@m>TyJw2!$3q?i2@mbsw4G~ahU2|fe<J>6MPx$-N>P-@F_C;+{4?PbPU!@H3w~D-4I@w1tWs1Vh^ql{%D;VhytoynmytSGT<3!2)t3zE)3q7fENU#6VpACsEzb#={^}pcM;PK@FH5B$rM|kq$^wsI>j4OoTI!U#YTx;juSsdq;=jqYm}%QCav@6ZevnyF-h$ab_ix~Fa(=ZC=nQ(L5aXHij4_4kc~(>e$7Dq8k2Pho1qXkY($)r;qhdl2W{fm@6JbUsSC~$bxsAu-b&0#6%e{wdO$5(3}8!eY^wwJPISez+#e0$p{@w59a<P{eOd@?4q(M-a0)AgyQh;Pl7B=grV?K|3~fVjzFPaQ>2_P{gDdiZs$vgrmy!q$5Bh}grY!yEBMV(9jB7(Q&Z~!n_I$)x{>Nj<(&(_Qbg3foyGPuH$oY;wMcjutoS+a38m}MSwKX28C^x&FR%JpYQ4?8#CQK^*-T@B{gJ67e6=Jx@R{@$mO$jpKkxB@>T#>(U&s6vnv145*5ZhcL%xvqi+&pMNpUeYE_Q)LwY#J?Efv~FBh4Y0&P2S6WQ{htJ`5xXi!Bajef@%)hC77}<x?%S6Lt@512Jfbh+foml^S&(PvCcgLuaOd6=RQdubU;3eV^HPOHdUSZOT}Yd?h-aq7;^2+0}ph$M`#t=MRJYDX=U0)dW}!xmd(3t%b!o>J+}wknE8~h^N5W<pFe1b*<9@+STTLP7-XnD1oxReY7A1##3Pgm0XyCKxKn?mEOzX?Nc}hWP?x)eZJw10F~~pC<sQKtAcEj+sSm#JkrzG;NY^4P(yxVtcK3pc%pyv=Yr({30ZHq<Lil60^{=|j*VGK~IA4<!fRNX8u~uFa0kupfhUU@jJOJ(m))6f!3N0t9Gj5-4{q^gKF82vV>EFbek;R8l5HCV#6f%MYBU^&tK&u3TYZ<BWU#wJoBj2kGF4@yjFe%$c@SGHvW@Azw4W1%^XuKcw{4Y!<Sws(sN82Px6Z^)|i7xjETX}rbC2?V*Dtcs7>Rg)IO+fNCaC1K($~2Ci&f|bInaUBJm|PA>%Ik_8ip4esdLY(mItXpjbRbX|!M%=o=!pPCU9*vR83b$V1A(>`0waMdKxj@^yI#zyS{?KTN$>Ew=up*p#4=#Ty;FvaxC?RAwtsC;Rj~`dWMZNvzqV(f%A;vb9z?LhJP=x}<DONWLj+zGLH#*Ed)_OVH-!Cp^qBc0*N(}@-fQ*7x2*PDNS|&I(IbnHjm*|-5k@`Gxs(UP_L$7s@$nNO=<)3@z5e_ED)Lgr5y%0?Y(OyXvT~(QC?+U<g3=)%@3%0X5-psF(;$LBIvx`gJ{d$ew%byuddjWw(OsdJ_cX7x9GBnFa85MzI9oM|JrI;&%?OtKD9!lqk*FstWYkRJgvS_B54M#U5n}jYVeL_=$AhvlJqGm-sFO!LBJ}|EcCAPpMi~0V1wp)7H0Der{|Qo$@WF1qJrj!JIZHx3>N98+*Fp^H(R&%_K5ZO&h@po!n3CPE)o2&*I?@Mt_*Ck_AF)jme0<aczbp35Z_mmi&Fc_xNImx(X|ob15e2_ca#Ro}XN4FO@_u%ykmm>vJ`|^HHs@eVKQS&6tYcPH;*{k_e6S0CBqM69vx?w8o_cahmM9WNdw94QQJog98GQ!TX`kq0ZUY?ZHQhYRnB4ef<<fj2IRc)%^Wf;#<69xlg8UBG!O?k4Jp(1y7aj7oPvmVF^V=BHFS|Wd)2h4qM5;e_9S`NVKz-ce6nA-qTr`+Q>TLHVJ}T31h<e!a;C8X8GU{>Tx>SDzTA1_$qx6lc%EDhH^}8nxUy6ioc|tvH(a|I8qVh@9la_+U;f^~bJJZco6Z414?UqXDL5gki&x-OqI0X$yb8?t!t#01JF%w~pyvkO=S!qJOWh`y!bEuzHUhW$kzN!md@PxYSJ1jKPP080Tce;i<{*)TDtUuPrkLYLU9;f3IC*h~?MC>&VzPBm$%=H=QT|@trT<$ri*?25+iK``WJ3AP;o+iQ>K5<A6Tj0Fm5OG94nkHc~Hv~zY`ef>j087XxP%q+;Kb0qZWQ*=Jc^dj`=43C!`(1nzb#u<S%RY%3lkOMAIa}rDK~hKGJj!Y)i0^Z$PIhlo)n(K1#^>bntR2fjE9fCPd*`e4tSC~oDKxl1BL`3>=G1Cyj{Ed~lX@_BR;*(lS&;Ufl9&&YsE6nryzDP=`+fR}2>*5)!4ERY^;UbVkWzsNQmI~v1t$m+)hqAp*3r$CaMy*elY0Jd-#dQz;9-zL+IGe*zYFrnHJ;FtzvfYrld3)(GRUI(qkCWlVH1)@p*VmQp0!HwhUC(`5U#86k5O;>n%*&((9>hq^<@tRGjd?vY<6AK+ki9*#eo?caro@5vZ(Wf1<8xhdlS2ugWuec{N`-VOmK1>3_E7W2l?jR;FS)k_we>6%X)Wt_l!=8Bxq(1NXu0H=t;3k^N#DKp02CkN;ne+w1*7rKP5=yJl>wG8KO*Ruhgc3GAaa*8Xv@o8=YN^v;es|(dqLUjH%8djxBFiEKC}N?4ORuJ|tOp%3|APRZx#YD*2ee3qhKMNRPtv=wM9xm_X(YK?&HhZ4PGG5FL=V?BP3azkTEFTR{%>ekr9Cf;uO?$Wk*f$e{)wCo<r(NW0bsh6%!ew1_}jBf+8F=$^a-!6Z$iqN@uINE7;r$fpNUC4xrv+#`AF4F8nFH0mu+7eP4bbj-4?IQP_~5)wS>?V>y?!Zk|HD{e+5!5ff{<;&BK!Hl$F9no=uMZK!_+_&gB4?lF;@P%n&1czKiC*emvozdfqBi2idn<F{~ly;4Qq^s_viA6Y@|KvNtb>EP5K|U_Fnee|n$-~|$(nIQ{b`cMT>WksymHY;1cYr?YCPX3!9+)6aaHu=Hb$S|I`(q>8PYom{3DWqF>|vz0z-r481lny=c66-4oE!y;%~Bj(l!ez%q<`U-J?w~Jki-0LQ$)9(2O|&z(k1aw9+?+$n?EbNx+3YC5J{bp6)YlHq+8Y=9ZE3fqzk0;(nxp2ZoA>EU|e>vpx)M<-pMv>J}d?S*YtIrob-PDStA0Z!NG<c6z}I3S#*a#zDVQ&i@?XNH17&n)9%}%gy*djLnIj}XQc>q^Ofw=;C+&oz_o#o!GgNiJK07kC`bAjjv$%3#T#o@hl8d=()q$4OD3GM=xio}OZ9@IB5A}o9(D*0Nw<v%`>$Eh^*AIQHb?oXd@{#H#quOb9g_>7IOrW8l3tXD+(e4TZTu%lB;AN<v1+A%gTY!d=2%>Wqq{>gh{}Q^<&boPpu@`v4jJST9<tyAAcN!Np{+!Q#+d9EHd9<vSlg%HWfv&lqTSZom0kddV}jV7r~$~x>!R7Ws`@Oe^CVigVd)?nxllBl%Ax=q6mQd<q^as+9sV8a9?A3-NSaY3BJl#ggdxG9lMNtiO0ZO*J^b3{1PNyPQ_qg#(6LIuLW>x~;_I=K6}t$(s5$j=_lf($HmD~<rUJn}*{9yZ<DwDHHFvEBc>}6z1>($*M|R`RJQ&2L`Wclgfk@Pwyj#@K$+qlzm)LQmiJ_zuNSso=Ko01C8r{rRnK*K1*FmQSijG_j$eoi<h=}9^(u}%KxL=ffIMfe4DvNbqB~8(U-v`xkI^vyxNp)~9Bo0R<>c0H=HXL23-szqwNbwedK{FILhJzDzTYKg=z{g6y#Edm{zHC<A9d<%peph@Rb{^_|KH#gJ@Y9-2$*!|UE(Yv?<PRSgY1Z*!&PU-JrP47FcS=qobg&mq`xA2fA)-QnwIKVh36i~h@!Oj>!enx(Km>c?$3=~jZ|Cb`Q}7@AbaT#X7XH%6xhE8OguhCSlw_O@lE^ntM~oqDL5@6m8t$mn)zR@@G^Y;8r2`oTM{_Fm&O3u$XquxgmW<cKMMLMH@ud55$<Y<;H6_1V@*T(o^6tTZGzu&@Ixlh_TBgL(dD}5dQOn>!&<p+^)yGcG_}VXp$74|6EV*)&A;-gOu600K7J;}P>N4~~!w)^e>5AfrQz;{{GreOjrn<|~tMB|gOd&^=Tiq0LChMe($nU26SExnv-7d;tI3Z_`x@6*nr6>z+o`7voO~^A1w_T&rl>FjCp+q#}QFloN_u#XkE|Lm%!cUv})=oat@WH%meLkjMTqu49KW%CZ@<WMm=AhnpFc=0W5UM*`2^wkuAxC5?fD6Ztz(Ws2fY4k;J$o`jh58irF$d#es85k@jE-P4>?fqj(I(gPH3~QA3vn8Iw&@s$#zT65UT3_8vrtS4zS6*iLOZdM#YA>jJ~4Dyyd$bRT>DcK>dWxsHIPBR7Ajx^KMU%PNWVPlanvncAC*Ic>4>xh$!H3^Nz!*DgCqRq8^L|*r4MOOfarEN+D$c8m*0?jx}=XCJt*pO|L}#ceEjeKaP^D#U;pio+Om#migaO#t<I4+u&bk|k~7UJV`0vey4VMD{hytNmoC#;h!!_>-SKRw9`Nc*UzUfd|1$g@sV5>&b&o19@eMvo>h*_W7V!2+zur;DeNiLa!>8flj2yl*xu8zz9B}wS4FAZVo6)mHN8ktE9O?0;LpaFsO)dkUC#$BCsoDSK{{k5u(N+"
def _official_cats():
    try:
        return [tuple(x) for x in json.loads(zlib.decompress(base64.b85decode(_OFFICIAL_B64)).decode())]
    except Exception:
        return []
def _merge_official(cats):
    seen = {t for t, _n in cats}
    return cats + [(t, n) for t, n in _official_cats()
                   if t not in seen and t not in ("cb|teen-cams", "cb|18to21-cams")]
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
        ('sc|all', 'Stripchat·直播·女全部'),
        ('sc|chinese', 'Stripchat·直播·中国'),
        ('sc|asia', 'Stripchat·直播·亚洲'),
        ('sc|couple', 'Stripchat·直播·情侣'),
        ('sc|trans', 'Stripchat·直播·变性'),
        ('cb|male-cams', 'Chaturbate·直播·男'),
        ('cb|chinese_female', 'Chaturbate·直播·中国女'),
        ('cb|euro-russian-cams', 'Chaturbate·直播·欧俄'),
        ('cb|euro-russian_female', 'Chaturbate·直播·欧俄女'),
        ('cb|north-american-cams', 'Chaturbate·直播·北美'),
        ('cb|north-american_female', 'Chaturbate·直播·北美女'),
        ('cb|south-american-cams', 'Chaturbate·直播·南美'),
        ('cb|south-american_female', 'Chaturbate·直播·南美女'),
        ('cb|other-region-cams', 'Chaturbate·直播·其他地区'),
        ('cb|other-region_female', 'Chaturbate·直播·其他地区女'),
        ('cb|new-cams', 'Chaturbate·直播·新主播'),
        ('cb|new_female', 'Chaturbate·直播·新女主播'),
        ('cb|gaming-cams', 'Chaturbate·直播·游戏'),
        ('cb|exhibitionist-cams', 'Chaturbate·直播·展示'),
        ('cb|20to30-cams', 'Chaturbate·直播·20-30岁'),
        ('cb|30to50-cams', 'Chaturbate·直播·30-50岁'),
        ('cb|mature-cams', 'Chaturbate·直播·50岁以上'),
        ('cb|30to50_female', 'Chaturbate·直播·30-50女'),
        ('cb|mature_female', 'Chaturbate·直播·50岁以上女'),
        ('cb|country-ph', 'Chaturbate·直播·菲律宾女'),
        ('cb|country-co', 'Chaturbate·直播·哥伦比亚女'),
        ('cb|country-us', 'Chaturbate·直播·美国女'),
        ('cb|country-ro', 'Chaturbate·直播·罗马尼亚女'),
        ('cb|country-ke', 'Chaturbate·直播·肯尼亚女'),
        ('cb|country-ru', 'Chaturbate·直播·俄罗斯女'),
        ('cb|country-ua', 'Chaturbate·直播·乌克兰女'),
        ('cb|country-in', 'Chaturbate·直播·印度女'),
        ('cb|country-vn', 'Chaturbate·直播·越南女'),
        ('cb|tag-asian', 'Chaturbate·直播·亚洲标签女'),
        ('cb|tag-pinay', 'Chaturbate·直播·菲律宾标签女'),
        ('cb|tag-latina', 'Chaturbate·直播·拉丁女'),
        ('cb|tag-ebony', 'Chaturbate·直播·黑人女'),
        ('cb|tag-milf', 'Chaturbate·直播·熟女'),
        ('cb|tag-mature', 'Chaturbate·直播·成熟女'),
        ('cb|tag-lesbian', 'Chaturbate·直播·女同'),
        ('cb|tag-blonde', 'Chaturbate·直播·金发女'),
        ('cb|tag-brunette', 'Chaturbate·直播·黑发女'),
        ('cb|tag-redhead', 'Chaturbate·直播·红发女'),
        ('cb|tag-bigboobs', 'Chaturbate·直播·大胸女'),
        ('cb|tag-smalltits', 'Chaturbate·直播·小胸女'),
        ('cb|tag-bigass', 'Chaturbate·直播·美臀女'),
        ('cb|tag-curvy', 'Chaturbate·直播·丰满女'),
        ('cb|tag-skinny', 'Chaturbate·直播·苗条女'),
        ('cb|tag-natural', 'Chaturbate·直播·天然女'),
        ('cb|tag-hairy', 'Chaturbate·直播·多毛女'),
        ('cb|tag-feet', 'Chaturbate·直播·恋足女'),
        ('cb|tag-squirt', 'Chaturbate·直播·喷水女'),
        ('cb|tag-anal', 'Chaturbate·直播·肛交女'),
        ('cb|tag-lovense', 'Chaturbate·直播·互动玩具女'),
        ('cb|tag-fuckmachine', 'Chaturbate·直播·炮机女'),
        ('cb|tag-deepthroat', 'Chaturbate·直播·深喉女'),
        ('cb|tag-blowjob', 'Chaturbate·直播·口交女'),
        ('cb|trans_asia', 'Chaturbate·直播·亚洲变性'),
        ('cb|couple_asia', 'Chaturbate·直播·亚洲情侣'),
        ('cb|asia_new_female', 'Chaturbate·直播·亚洲新女'),
        ('sc|men', 'Stripchat·直播·男'),
        ('sc|girls-new', 'Stripchat·直播·女新主播'),
        ('sc|couples-new', 'Stripchat·直播·情侣新'),
        ('sc|men-new', 'Stripchat·直播·男新'),
        ('sc|trans-new', 'Stripchat·直播·变性新'),
        ('sc|girls-vr', 'Stripchat·直播·女VR'),
        ('sc|girls-mobile', 'Stripchat·直播·女手机直播'),
        ('sc|japanese', 'Stripchat·直播·日本女'),
        ('sc|thai', 'Stripchat·直播·泰国女'),
        ('sc|vietnamese', 'Stripchat·直播·越南女'),
        ('sc|filipino', 'Stripchat·直播·菲律宾女'),
        ('sc|russian', 'Stripchat·直播·俄罗斯女'),
        ('sc|ukrainian', 'Stripchat·直播·乌克兰女'),
        ('sc|colombian', 'Stripchat·直播·哥伦比亚女'),
        ('sc|american', 'Stripchat·直播·美国女'),
        ('sc|venezuelan', 'Stripchat·直播·委内瑞拉女'),
        ('sc|romanian', 'Stripchat·直播·罗马尼亚女'),
        ('sc|spanish', 'Stripchat·直播·西班牙语女'),
        ('sc|african', 'Stripchat·直播·非洲女'),
        ('sc|white', 'Stripchat·直播·白人女'),
        ('sc|latina', 'Stripchat·直播·拉丁女'),
        ('sc|ebony', 'Stripchat·直播·黑人女'),
        ('sc|indian', 'Stripchat·直播·印度女'),
        ('sc|arab', 'Stripchat·直播·阿拉伯女'),
        ('sc|multiracial', 'Stripchat·直播·混血女'),
        ('sc|young22', 'Stripchat·直播·22岁以上女'),
        ('sc|milf', 'Stripchat·直播·熟女'),
        ('sc|mature', 'Stripchat·直播·成熟女'),
        ('sc|old', 'Stripchat·直播·年长女'),
        ('sc|blonde', 'Stripchat·直播·金发女'),
        ('sc|brown', 'Stripchat·直播·棕发女'),
        ('sc|black', 'Stripchat·直播·黑发女'),
        ('sc|red', 'Stripchat·直播·红发女'),
        ('sc|athletic', 'Stripchat·直播·运动女'),
        ('sc|curvy', 'Stripchat·直播·丰满女'),
        ('sc|bbw', 'Stripchat·直播·大码女'),
        ('sc|squirt', 'Stripchat·直播·喷水女'),
        ('sc|anal', 'Stripchat·直播·肛交女'),
        ('sc|masturbation', 'Stripchat·直播·自慰女'),
        ('sc|blowjob', 'Stripchat·直播·口交女'),
        ('sc|deepthroat', 'Stripchat·直播·深喉女'),
        ('sc|footfetish', 'Stripchat·直播·恋足女'),
        ('sc|cosplay', 'Stripchat·直播·Cosplay女'),
        ('sc|roleplay', 'Stripchat·直播·角色扮演女'),
        ('sc|interactive-toy', 'Stripchat·直播·互动玩具女'),
        ('sc|fuckmachine', 'Stripchat·直播·炮机女'),
        ('sc|couples-asia', 'Stripchat·直播·亚洲情侣'),
        ('sc|couples-chinese', 'Stripchat·直播·中国情侣'),
        ('sc|men-asia', 'Stripchat·直播·亚洲男'),
        ('sc|men-straight', 'Stripchat·直播·直男'),
        ('sc|men-gay', 'Stripchat·直播·男同'),
        ('sc|men-gay-couples', 'Stripchat·直播·男同情侣'),
        ('sc|trans-asia', 'Stripchat·直播·亚洲变性'),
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
        ('pornyteen|search/creampie', 'PornyTeen·中出搜索'),
        ('pornyteen|categories/squirt', 'PornyTeen·喷水'),
        ('pornyteen|categories/threesome', 'PornyTeen·三人'),
        ('pornyteen|categories/group-sex', 'PornyTeen·群交'),
        ('pornyteen|categories/public', 'PornyTeen·公共'),
        ('pornyteen|categories/interracial', 'PornyTeen·跨种族'),
        ('pornyteen|categories/ebony', 'PornyTeen·黑美女'),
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
    PG_CATS = [
        ('pg|18-year-old', '固定18·PerfectGirls·固定18岁专区'),
        ('pg|18-years-old', '固定18·PerfectGirls·固定18岁精选'),
        ('pg|18', '固定18·PerfectGirls·18岁成年'),
        ('pg|18yo', '固定18·PerfectGirls·18岁成年精选'),
        ('pg|18-year-cute-girl', '固定18·PerfectGirls·18岁可爱美女'),
        ('pg|18-asian', '固定18·PerfectGirls·18岁亚洲'),
        ('pg|19-year-old', '固定18·PerfectGirls·19岁成年'),
        ('pg|19yo', '固定18·PerfectGirls·19岁成年精选'),
        ('pg|pink-pussy', '固定18·PerfectGirls·粉嫩特写'),
        ('pg|perfect-pink-pussy', '固定18·PerfectGirls·完美粉嫩'),
        ('pg|perfect-shaved-pussy', '固定18·PerfectGirls·完美白虎粉嫩'),
        ('pg|perfect-pussy', '固定18·PerfectGirls·完美粉逼'),
        ('pg|shaved', '固定18·PerfectGirls·白虎无毛'),
        ('pg|shavedpussy', '固定18·PerfectGirls·白虎特写'),
        ('pg|bald-pussy', '固定18·PerfectGirls·白虎馒头'),
        ('pg|tight-pussy', '固定18·PerfectGirls·紧致粉嫩'),
        ('pg|wet-pussy', '固定18·PerfectGirls·湿润流水'),
        ('pg|puffy-pussy', '固定18·PerfectGirls·馒头逼'),
        ('pg|cute-pussy', '固定18·PerfectGirls·可爱粉嫩'),
        ('pg|tight-shaved-pussy', '固定18·PerfectGirls·紧致白虎'),
        ('pg|pink-nipples', '固定18·PerfectGirls·粉乳头'),
        ('pg|puffy-nipples', '固定18·PerfectGirls·粉嫩乳头'),
        ('pg|beautiful-girl', '固定18·PerfectGirls·美女'),
        ('pg|beautiful', '固定18·PerfectGirls·颜值精选'),
        ('pg|cute-girl', '固定18·PerfectGirls·可爱美女'),
        ('pg|cute', '固定18·PerfectGirls·可爱精选'),
        ('pg|gorgeous', '固定18·PerfectGirls·惊艳美女'),
        ('pg|pretty-girl', '固定18·PerfectGirls·漂亮女生'),
        ('pg|model', '固定18·PerfectGirls·模特'),
        ('pg|glamour', '固定18·PerfectGirls·魅力美女'),
        ('pg|natural-beauty', '固定18·PerfectGirls·自然美女'),
        ('pg|beautiful-face', '固定18·PerfectGirls·美颜'),
        ('pg|petite', '固定18·PerfectGirls·娇小'),
        ('pg|slim', '固定18·PerfectGirls·苗条'),
        ('pg|skinny', '固定18·PerfectGirls·瘦身材'),
        ('pg|slender', '固定18·PerfectGirls·纤细'),
        ('pg|fit', '固定18·PerfectGirls·健身身材'),
        ('pg|perfect-body', '固定18·PerfectGirls·完美身材'),
        ('pg|long-legs', '固定18·PerfectGirls·大长腿'),
        ('pg|small-tits', '固定18·PerfectGirls·小胸'),
        ('pg|small-boobs', '固定18·PerfectGirls·小胸精选'),
        ('pg|perky-tits', '固定18·PerfectGirls·挺拔美胸'),
        ('pg|perfect-tits', '固定18·PerfectGirls·完美美胸'),
        ('pg|big-tits', '固定18·PerfectGirls·大胸'),
        ('pg|round-ass', '固定18·PerfectGirls·美臀'),
        ('pg|bubble-butt', '固定18·PerfectGirls·蜜桃臀'),
        ('pg|perfect-ass', '固定18·PerfectGirls·完美美臀'),
        ('pg|asian', '固定18·PerfectGirls·亚洲'),
        ('pg|asian-amateur', '固定18·PerfectGirls·亚洲素人'),
        ('pg|asian-babe', '固定18·PerfectGirls·亚洲美女'),
        ('pg|asian-girl-porn', '固定18·PerfectGirls·亚洲女生'),
        ('pg|cute-asian-girl', '固定18·PerfectGirls·亚洲可爱'),
        ('pg|beautiful-asian-girl', '固定18·PerfectGirls·亚洲美颜'),
        ('pg|petite-asian', '固定18·PerfectGirls·亚洲娇小'),
        ('pg|skinny-asian', '固定18·PerfectGirls·亚洲苗条'),
        ('pg|korean', '固定18·PerfectGirls·韩国'),
        ('pg|chinese', '固定18·PerfectGirls·中国'),
        ('pg|chinese-model', '固定18·PerfectGirls·中国模特'),
        ('pg|chinese-girl', '固定18·PerfectGirls·中国女生'),
        ('pg|thai', '固定18·PerfectGirls·泰国'),
        ('pg|thai-girl', '固定18·PerfectGirls·泰国女生'),
        ('pg|filipina', '固定18·PerfectGirls·菲律宾'),
        ('pg|uncensored', '固定18·PerfectGirls·无码'),
        ('pg|blonde', '固定18·PerfectGirls·金发美女'),
        ('pg|brunette', '固定18·PerfectGirls·黑发美女'),
        ('pg|redhead', '固定18·PerfectGirls·红发美女'),
        ('pg|russian', '固定18·PerfectGirls·俄罗斯'),
        ('pg|ukrainian', '固定18·PerfectGirls·乌克兰'),
        ('pg|czech', '固定18·PerfectGirls·捷克'),
        ('pg|solo', '固定18·PerfectGirls·单人'),
        ('pg|masturbation', '固定18·PerfectGirls·自慰'),
        ('pg|female-masturbation', '固定18·PerfectGirls·女生自慰'),
        ('pg|fingering', '固定18·PerfectGirls·手指自慰'),
        ('pg|squirting', '固定18·PerfectGirls·喷水'),
        ('pg|orgasm', '固定18·PerfectGirls·高潮'),
        ('pg|lesbian', '固定18·PerfectGirls·女同'),
        ('pg|girl-on-girl', '固定18·PerfectGirls·双女'),
        ('pg|massage', '固定18·PerfectGirls·按摩'),
        ('pg|oil-massage', '固定18·PerfectGirls·精油按摩'),
        ('pg|shower', '固定18·PerfectGirls·淋浴'),
        ('pg|bath', '固定18·PerfectGirls·浴缸'),
        ('pg|lingerie', '固定18·PerfectGirls·内衣'),
        ('pg|stockings', '固定18·PerfectGirls·丝袜'),
        ('pg|maid', '固定18·PerfectGirls·女仆'),
        ('pg|nurse', '固定18·PerfectGirls·护士'),
        ('pg|cosplay', '固定18·PerfectGirls·Cosplay'),
        ('pg|bikini', '固定18·PerfectGirls·比基尼'),
        ('pg|swimsuit', '固定18·PerfectGirls·泳装'),
        ('pg|creampie', '固定18·PerfectGirls·中出'),
        ('pg|pov', '固定18·PerfectGirls·POV'),
        ('pg|blowjob', '固定18·PerfectGirls·口交'),
        ('pg|anal', '固定18·PerfectGirls·肛交'),
        ('pg|threesome', '固定18·PerfectGirls·三人'),
        ('pg|couple', '固定18·PerfectGirls·双人情侣'),
        ('pg|romantic', '固定18·PerfectGirls·浪漫'),
        ('pg|amateur', '固定18·PerfectGirls·素人'),
        ('pg|homemade', '固定18·PerfectGirls·自拍'),
        ('pg|casting', '固定18·PerfectGirls·选角'),
        ('pg|first-time', '固定18·PerfectGirls·初体验'),
        ('pg|wife', '固定18·PerfectGirls·人妻'),
        ('pg|milf', '固定18·PerfectGirls·熟女'),
        ('pg|mature', '固定18·PerfectGirls·成熟女人'),
        ('pg|pregnant', '固定18·PerfectGirls·孕妇'),
        ('pg|hd', '固定18·PerfectGirls·高清'),
        ('pg|4k', '固定18·PerfectGirls·超清4K'),
    ]
    WP_CATS = [
        ('wp|teen', 'WatchPorn·年轻成年精选'), ('wp|petite', 'WatchPorn·娇小粉嫩'),
        ('wp|asian', 'WatchPorn·亚洲'), ('wp|18-19-years-old', 'WatchPorn·18-19岁成年'),
        ('wp|blonde', 'WatchPorn·金发美女'), ('wp|brunette', 'WatchPorn·黑发美女'),
        ('wp|redhead', 'WatchPorn·红发美女'), ('wp|big-tits', 'WatchPorn·大胸'),
        ('wp|big-ass', 'WatchPorn·美臀'), ('wp|pawg', 'WatchPorn·PAWG美臀'),
        ('wp|bbw', 'WatchPorn·BBW'), ('wp|solo', 'WatchPorn·单人'),
        ('wp|lesbian', 'WatchPorn·女同'), ('wp|amateur', 'WatchPorn·素人'),
        ('wp|hardcore', 'WatchPorn·硬核'), ('wp|pov', 'WatchPorn·POV'),
        ('wp|milf', 'WatchPorn·熟女MILF'), ('wp|mature', 'WatchPorn·成熟女人'),
        ('wp|cougar', 'WatchPorn·美熟女'), ('wp|older-younger', 'WatchPorn·年上年下'),
        ('wp|lingerie', 'WatchPorn·内衣'), ('wp|stockings', 'WatchPorn·丝袜'),
        ('wp|pantyhose', 'WatchPorn·连裤袜'), ('wp|cosplay', 'WatchPorn·Cosplay'),
        ('wp|massage', 'WatchPorn·按摩'), ('wp|latina', 'WatchPorn·拉丁'),
        ('wp|ebony', 'WatchPorn·黑美女'), ('wp|interracial', 'WatchPorn·跨种族'),
        ('wp|anal', 'WatchPorn·肛交'), ('wp|blowjob', 'WatchPorn·口交'),
        ('wp|handjob', 'WatchPorn·手活'), ('wp|footjob', 'WatchPorn·足交'),
        ('wp|feet', 'WatchPorn·美足'), ('wp|foot-fetish', 'WatchPorn·恋足'),
        ('wp|facial', 'WatchPorn·颜射'), ('wp|cumshot', 'WatchPorn·射精'),
        ('wp|creampie', 'WatchPorn·中出'), ('wp|anal-creampie', 'WatchPorn·肛交中出'),
        ('wp|squirt', 'WatchPorn·喷水'), ('wp|threesome', 'WatchPorn·三人'),
        ('wp|group', 'WatchPorn·群交'), ('wp|toys', 'WatchPorn·玩具'),
        ('wp|fetish', 'WatchPorn·恋物'), ('wp|femdom', 'WatchPorn·女王'),
        ('wp|rough', 'WatchPorn·粗暴'), ('wp|hotwife', 'WatchPorn·辣妻'),
        ('wp|cfnm', 'WatchPorn·CFNM'), ('wp|facesitting', 'WatchPorn·坐脸'),
        ('wp|edging', 'WatchPorn·边缘控制'), ('wp|futanari', 'WatchPorn·双性人'),
        ('wp|double-penetration', 'WatchPorn·双洞'), ('wp|strap-on', 'WatchPorn·假鸡巴'),
        ('wp|wrestling', 'WatchPorn·摔跤'), ('wp|gloryhole', 'WatchPorn·荣耀洞'),
        ('wp|step-fantasy', 'WatchPorn·继亲幻想'), ('wp|stepsister', 'WatchPorn·继姐妹'),
        ('wp|stepmom', 'WatchPorn·继母'), ('wp|stepbrother', 'WatchPorn·继兄弟'),
        ('wp|stepdad', 'WatchPorn·继父'), ('wp|stepdaughter', 'WatchPorn·继女成年'),
        ('wp|stepson', 'WatchPorn·继子成年'), ('wp|taboo', 'WatchPorn·禁忌'), ('wp|cuckold', 'WatchPorn·绿帽'),
    ]
    HW_CATS = [
        ('hw|new-releases', '动漫·HentaiWorld·最新动漫'),
        ('hw|tags/uncensored', '动漫·HentaiWorld·无码动漫'),
        ('hw|tags/hd', '动漫·HentaiWorld·高清动漫'),
        ('hw|tags/big-boobs', '动漫·HentaiWorld·大胸'),
        ('hw|tags/ahegao', '动漫·HentaiWorld·阿嘿颜'),
        ('hw|tags/maid', '动漫·HentaiWorld·女仆'),
        ('hw|tags/milf', '动漫·HentaiWorld·熟女'),
        ('hw|tags/housewife', '动漫·HentaiWorld·人妻'),
        ('hw|tags/gyaru', '动漫·HentaiWorld·辣妹'),
        ('hw|tags/cosplay', '动漫·HentaiWorld·Cosplay'),
        ('hw|tags/cat-girl', '动漫·HentaiWorld·猫娘'),
        ('hw|tags/creampie', '动漫·HentaiWorld·中出'),
        ('hw|tags/squirting', '动漫·HentaiWorld·喷水'),
        ('hw|tags/masturbation', '动漫·HentaiWorld·自慰'),
        ('hw|tags/yuri', '动漫·HentaiWorld·百合'),
        ('hw|tags/futanari', '动漫·HentaiWorld·双性人'),
        ('hw|tags/tentacle', '动漫·HentaiWorld·触手'),
        ('hw|tags/harem', '动漫·HentaiWorld·后宫'),
        ('hw|tags/romance', '动漫·HentaiWorld·纯爱'),
        ('hw|tags/vanilla', '动漫·HentaiWorld·纯爱日常'),
        ('hw|tags/netorare', '动漫·HentaiWorld·NTR'),
        ('hw|tags/pregnant', '动漫·HentaiWorld·孕妇'),
        ('hw|tags/stocking', '动漫·HentaiWorld·丝袜'),
        ('hw|tags/swimsuit', '动漫·HentaiWorld·泳装'),
        ('hw|tags/3d', '动漫·HentaiWorld·3D动漫'),
        ('hw|tags/2000-year-old-dragon-girl', '动漫·HentaiWorld·龙娘'),
        ('hw|tags/action', '动漫·HentaiWorld·动作'),
        ('hw|tags/adventure', '动漫·HentaiWorld·冒险'),
        ('hw|tags/anal', '动漫·HentaiWorld·肛交'),
        ('hw|tags/animal-ears', '动漫·HentaiWorld·兽耳'),
        ('hw|tags/bdsm', '动漫·HentaiWorld·BDSM'),
        ('hw|tags/blackmail', '动漫·HentaiWorld·胁迫'),
        ('hw|tags/blowjob', '动漫·HentaiWorld·口交'),
        ('hw|tags/bondage', '动漫·HentaiWorld·束缚'),
        ('hw|tags/brainwashed', '动漫·HentaiWorld·洗脑'),
        ('hw|tags/bukakke', '动漫·HentaiWorld·颜射群'),
        ('hw|tags/censored', '动漫·HentaiWorld·有码动漫'),
        ('hw|tags/comedy', '动漫·HentaiWorld·喜剧'),
        ('hw|tags/cunnilingus', '动漫·HentaiWorld·舔逼'),
        ('hw|tags/dark-skin', '动漫·HentaiWorld·褐肤'),
        ('hw|tags/deepthroat', '动漫·HentaiWorld·深喉'),
        ('hw|tags/demon', '动漫·HentaiWorld·恶魔'),
        ('hw|tags/doggy-style', '动漫·HentaiWorld·后入'),
        ('hw|tags/double-penatration', '动漫·HentaiWorld·双插'),
        ('hw|tags/double-penetration', '动漫·HentaiWorld·双洞'),
        ('hw|tags/drama', '动漫·HentaiWorld·剧情向'),
        ('hw|tags/elf', '动漫·HentaiWorld·精灵'),
        ('hw|tags/facesitting', '动漫·HentaiWorld·坐脸'),
        ('hw|tags/facial', '动漫·HentaiWorld·颜射'),
        ('hw|tags/fantasy', '动漫·HentaiWorld·奇幻'),
        ('hw|tags/female-doctor', '动漫·HentaiWorld·女医生'),
        ('hw|tags/female-teacher', '动漫·HentaiWorld·女老师'),
        ('hw|tags/femdom', '动漫·HentaiWorld·女王'),
        ('hw|tags/filmed', '动漫·HentaiWorld·实拍风'),
        ('hw|tags/foot-job', '动漫·HentaiWorld·足交'),
        ('hw|tags/gangbang', '动漫·HentaiWorld·群交'),
        ('hw|tags/glasses', '动漫·HentaiWorld·眼镜娘'),
        ('hw|tags/gore', '动漫·HentaiWorld·重口'),
        ('hw|tags/handjob', '动漫·HentaiWorld·手活'),
        ('hw|tags/historical', '动漫·HentaiWorld·历史'),
        ('hw|tags/horny-slut', '动漫·HentaiWorld·痴女'),
        ('hw|tags/horror', '动漫·HentaiWorld·恐怖'),
        ('hw|tags/humiliation', '动漫·HentaiWorld·羞辱'),
        ('hw|tags/incest', '动漫·HentaiWorld·禁忌'),
        ('hw|tags/inflation', '动漫·HentaiWorld·膨胀'),
        ('hw|tags/isekai', '动漫·HentaiWorld·异世界'),
        ('hw|tags/kemonomimi', '动漫·HentaiWorld·兽娘'),
        ('hw|tags/lactation', '动漫·HentaiWorld·泌乳'),
        ('hw|tags/mind-break', '动漫·HentaiWorld·心智崩坏'),
        ('hw|tags/mind-control', '动漫·HentaiWorld·催眠控制'),
        ('hw|tags/monster', '动漫·HentaiWorld·怪物'),
        ('hw|tags/nurse', '动漫·HentaiWorld·护士'),
        ('hw|tags/nurses', '动漫·HentaiWorld·护士群'),
        ('hw|tags/office', '动漫·HentaiWorld·办公室'),
        ('hw|tags/office-ladies', '动漫·HentaiWorld·OL'),
        ('hw|tags/orgy', '动漫·HentaiWorld·乱交派对'),
        ('hw|tags/paizuri', '动漫·HentaiWorld·乳交'),
        ('hw|tags/plot', '动漫·HentaiWorld·剧情'),
        ('hw|tags/pov', '动漫·HentaiWorld·POV'),
        ('hw|tags/public-sex', '动漫·HentaiWorld·公共场所'),
        ('hw|tags/rape', '动漫·HentaiWorld·凌辱'),
        ('hw|tags/rim-job', '动漫·HentaiWorld·毒龙'),
        ('hw|tags/scat', '动漫·HentaiWorld·重口Scat'),
        ('hw|tags/sci-fi', '动漫·HentaiWorld·科幻'),
        ('hw|tags/sex-toys', '动漫·HentaiWorld·玩具'),
        ('hw|tags/slaves', '动漫·HentaiWorld·奴隶'),
        ('hw|tags/softcore', '动漫·HentaiWorld·唯美'),
        ('hw|tags/succubus', '动漫·HentaiWorld·魅魔'),
        ('hw|tags/super-power', '动漫·HentaiWorld·超能力'),
        ('hw|tags/supernatural', '动漫·HentaiWorld·超自然'),
        ('hw|tags/teacher', '动漫·HentaiWorld·女教师'),
        ('hw|tags/threesome', '动漫·HentaiWorld·三人'),
        ('hw|tags/train-molestation', '动漫·HentaiWorld·电车'),
        ('hw|tags/trap', '动漫·HentaiWorld·伪娘'),
        ('hw|tags/tsundere', '动漫·HentaiWorld·傲娇'),
        ('hw|tags/ugly-bastard', '动漫·HentaiWorld·丑男'),
        ('hw|tags/urination', '动漫·HentaiWorld·尿'),
        ('hw|tags/watersports', '动漫·HentaiWorld·水上'),
        ('hw|tags/x-ray', '动漫·HentaiWorld·透视'),
        ('hw|tags/yaoi', '动漫·HentaiWorld·耽美'),
    ]
    # PG_CATS/HW_CATS 代码保留待 shao 定站，暂不挂分类/分组（pg 太老暂停、hw 等看截图定）
    CATS = _sort_cats(CATS)
    _BASE_N = len(CATS)
    CATS = _merge_official(CATS)
    OFFICIAL_NEW = {t for t, _n in CATS[_BASE_N:]}
    # 165s7换站: 7MMTV/HentaiMama真机播不了下架, WatchPorn填7MM位/HentaiWorld填Mama位
    CATS = [(t, n) for t, n in CATS if not t.startswith(("7mm|", "mama|"))] + WP_CATS + HW_CATS
    OK_CATS = [('ok|tags/asian','OK.xxx·亚洲'),('ok|tags/japanese','OK.xxx·日本'),('ok|tags/korean','OK.xxx·韩国'),('ok|tags/chinese','OK.xxx·中国'),('ok|tags/thai','OK.xxx·泰国'),('ok|tags/wowgirls','OK.xxx·WOWGIRLS粉嫩'),('ok|tags/sexart','OK.xxx·SexArt唯美'),('ok|tags/petite','OK.xxx·娇小粉嫩'),('ok|tags/lesbian','OK.xxx·女同'),('ok|tags/masturbation','OK.xxx·自慰'),('ok|tags/amateur','OK.xxx·素人'),('ok|tags/blonde','OK.xxx·金发'),('ok|tags/brunette','OK.xxx·黑发'),('ok|tags/big-tits','OK.xxx·大胸'),('ok|tags/anal','OK.xxx·肛交'),('ok|tags/blowjob','OK.xxx·口交'),('ok|tags/creampie','OK.xxx·中出'),('ok|tags/squirt','OK.xxx·喷水'),('ok|tags/milf','OK.xxx·熟女'),('ok|tags/casting','OK.xxx·选角'),('ok|tags/public','OK.xxx·公共'),('ok|tags/threesome','OK.xxx·三人'),('ok|tags/group-sex','OK.xxx·群交'),('ok|tags/interracial','OK.xxx·跨种族'),('ok|tags/ebony','OK.xxx·黑人'),('ok|tags/latina','OK.xxx·拉丁'),('ok|tags/russian','OK.xxx·俄罗斯'),('ok|tags/massage','OK.xxx·按摩')]
    XG_CATS = [('xg|latest','XGroovy·最新'),('xg|categories/asian','XGroovy·亚洲'),('xg|categories/chinese','XGroovy·中国'),('xg|categories/japanese','XGroovy·日本'),('xg|categories/indian','XGroovy·印度'),('xg|categories/petite','XGroovy·娇小粉嫩'),('xg|categories/beautiful-girl','XGroovy·颜值高'),('xg|categories/ai','XGroovy·AI'),('xg|categories/amateur','XGroovy·素人'),('xg|categories/anal','XGroovy·肛交'),('xg|categories/arab','XGroovy·阿拉伯'),('xg|categories/bbc','XGroovy·BBC'),('xg|categories/bbw','XGroovy·丰满'),('xg|categories/bdsm','XGroovy·BDSM'),('xg|categories/big-ass','XGroovy·大屁股'),('xg|categories/big-cock','XGroovy·大鸡巴'),('xg|categories/big-tits','XGroovy·大胸'),('xg|categories/bisexual','XGroovy·双性'),('xg|categories/blowjob','XGroovy·口交'),('xg|categories/brazilian','XGroovy·巴西'),('xg|categories/british','XGroovy·英国'),('xg|categories/bukkake','XGroovy·颜射'),('xg|categories/cartoon','XGroovy·卡通'),('xg|categories/casting','XGroovy·选角'),('xg|categories/celebrity','XGroovy·名人'),('xg|categories/cheating','XGroovy·出轨'),('xg|categories/compilation','XGroovy·合集'),('xg|categories/cosplay','XGroovy·Cosplay'),('xg|categories/creampie','XGroovy·中出'),('xg|categories/cuckold','XGroovy·绿帽'),('xg|categories/cumshot','XGroovy·射精'),('xg|categories/double-penetration','XGroovy·双插'),('xg|categories/ebony','XGroovy·黑人'),('xg|categories/erotic','XGroovy·唯美'),('xg|categories/family','XGroovy·家庭'),('xg|categories/femdom','XGroovy·女S'),('xg|categories/first-time','XGroovy·第一次'),('xg|categories/fisting','XGroovy·拳交'),('xg|categories/french','XGroovy·法国'),('xg|categories/gangbang','XGroovy·群交'),('xg|categories/german','XGroovy·德国'),('xg|categories/groupsex','XGroovy·多人'),('xg|categories/hairy','XGroovy·多毛'),('xg|categories/handjob','XGroovy·手淫'),('xg|categories/hentai','XGroovy·动漫'),('xg|categories/interracial','XGroovy·跨种族'),('xg|categories/italian','XGroovy·意大利'),('xg|categories/latina','XGroovy·拉丁'),('xg|categories/lesbians','XGroovy·女同'),('xg|categories/massage','XGroovy·按摩'),('xg|categories/mature','XGroovy·成熟'),('xg|categories/milf','XGroovy·熟女'),('xg|categories/mom','XGroovy·妈妈'),('xg|categories/office','XGroovy·办公室'),('xg|categories/old-young','XGroovy·老少'),('xg|categories/orgasm','XGroovy·高潮'),('xg|categories/outdoor','XGroovy·户外'),('xg|categories/pov','XGroovy·POV'),('xg|categories/public','XGroovy·公共'),('xg|categories/reality','XGroovy·真人秀'),('xg|categories/rough','XGroovy·粗暴'),('xg|categories/russian','XGroovy·俄罗斯'),('xg|categories/small-tits','XGroovy·小胸'),('xg|categories/solo','XGroovy·自慰'),('xg|categories/squirt','XGroovy·喷水'),('xg|categories/stockings','XGroovy·丝袜'),('xg|categories/threesome','XGroovy·三人'),('xg|categories/toys','XGroovy·玩具'),('xg|categories/uniform','XGroovy·制服'),('xg|categories/vintage','XGroovy·复古'),('xg|categories/webcam','XGroovy·主播')]  # 165s12:官网73分类全收,剔teens/school/young擦边3类,剩70类
    HQ_CATS = [('hq|latest','HQPorner·最新'),('hq|category/1080p-porn','HQPorner·1080P高清'),('hq|category/4k-porn','HQPorner·4K'),('hq|category/60fps-porn','HQPorner·60帧'),('hq|category/asian','HQPorner·亚洲'),('hq|category/japanese-girls-porn','HQPorner·日本'),('hq|category/petite','HQPorner·娇小粉嫩'),('hq|category/lesbian','HQPorner·女同'),('hq|category/amateur','HQPorner·素人'),('hq|category/blonde','HQPorner·金发'),('hq|category/brunette','HQPorner·黑发'),('hq|category/big-tits','HQPorner·大胸'),('hq|category/anal-sex-hd','HQPorner·肛交'),('hq|category/blowjob','HQPorner·口交'),('hq|category/creampie','HQPorner·中出'),('hq|category/cumshot','HQPorner·射精'),('hq|category/squirt','HQPorner·喷水'),('hq|category/milf','HQPorner·熟女'),('hq|category/porn-massage','HQPorner·按摩'),('hq|category/masturbation','HQPorner·自慰'),('hq|category/public','HQPorner·公共'),('hq|category/threesome','HQPorner·三人'),('hq|category/group-sex','HQPorner·群交'),('hq|category/interracial','HQPorner·跨种族'),('hq|category/ebony','HQPorner·黑人'),('hq|category/latina','HQPorner·拉丁'),('hq|category/russian','HQPorner·俄罗斯'),('hq|category/stockings','HQPorner·丝袜')]  # 165s19:HQPorner排最后,官网/category/<slug>,剔擦边类不收
    NV_CATS = [('nv|all', 'NuVid·全部ALL'), ('nv|latest', 'NuVid·最新'), ('nv|hd-porn', 'NuVid·HD高清'), ('nv|4k-porn', 'NuVid·4K'), ('nv|3d-porn', 'NuVid·3D'), ('nv|amateur-porn', 'NuVid·素人'), ('nv|anal-porn', 'NuVid·肛交'), ('nv|asian-porn', 'NuVid·亚洲'), ('nv|ass-porn', 'NuVid·屁股'), ('nv|asslick-porn', 'NuVid·舔肛'), ('nv|bbw-porn', 'NuVid·丰满'), ('nv|bdsm-porn', 'NuVid·BDSM'), ('nv|babe-porn', 'NuVid·美女'), ('nv|beach-porn', 'NuVid·海滩'), ('nv|big-cocks-porn', 'NuVid·大鸡巴'), ('nv|big-boobs-porn', 'NuVid·大胸'), ('nv|bisexual-porn', 'NuVid·双性'), ('nv|black-and-ebony-porn', 'NuVid·黑人'), ('nv|blonde-porn', 'NuVid·金发'), ('nv|blowjob-porn', 'NuVid·口交'), ('nv|brazilian-porn', 'NuVid·巴西'), ('nv|british-porn', 'NuVid·英国'), ('nv|brunette-porn', 'NuVid·黑发'), ('nv|bukkake-porn', 'NuVid·颜射'), ('nv|cfnm-porn', 'NuVid·女穿衣男裸'), ('nv|casting-porn', 'NuVid·选角'), ('nv|celebrity-porn', 'NuVid·名人'), ('nv|chinese-porn', 'NuVid·中国'), ('nv|close-up-porn', 'NuVid·特写'), ('nv|creampie-porn', 'NuVid·中出'), ('nv|cuckold-porn', 'NuVid·绿帽'), ('nv|cumshot-porn', 'NuVid·射精'), ('nv|czech-porn', 'NuVid·捷克'), ('nv|doggystyle-porn', 'NuVid·后入'), ('nv|double-penetration-porn', 'NuVid·双插'), ('nv|erotic-porn', 'NuVid·唯美'), ('nv|european-porn', 'NuVid·欧洲'), ('nv|facial-porn', 'NuVid·颜射脸'), ('nv|fat-porn', 'NuVid·胖'), ('nv|femdom-porn', 'NuVid·女S'), ('nv|fetish-porn', 'NuVid·恋物'), ('nv|fingering-porn', 'NuVid·指交'), ('nv|first-time-porn', 'NuVid·第一次'), ('nv|fisting-porn', 'NuVid·拳交'), ('nv|foot-fetish-porn', 'NuVid·恋足'), ('nv|french-porn', 'NuVid·法国'), ('nv|funny-porn', 'NuVid·搞笑'), ('nv|gangbang-porn', 'NuVid·群交'), ('nv|gaping-porn', 'NuVid·张开'), ('nv|german-porn', 'NuVid·德国'), ('nv|glory-hole-porn', 'NuVid·隔墙洞'), ('nv|granny-porn', 'NuVid·老奶奶'), ('nv|group-sex-porn', 'NuVid·多人'), ('nv|hairy-porn', 'NuVid·多毛'), ('nv|handjob-porn', 'NuVid·手淫'), ('nv|hardcore-porn', 'NuVid·硬核'), ('nv|hentai-porn', 'NuVid·动漫'), ('nv|hidden-cams-porn', 'NuVid·偷拍'), ('nv|indian-porn', 'NuVid·印度'), ('nv|interracial-porn', 'NuVid·跨种族'), ('nv|italian-porn', 'NuVid·意大利'), ('nv|japanese-porn', 'NuVid·日本'), ('nv|korean-porn', 'NuVid·韩国'), ('nv|latex-porn', 'NuVid·乳胶'), ('nv|latin-porn', 'NuVid·拉丁'), ('nv|lesbian-porn', 'NuVid·女同'), ('nv|lick-porn', 'NuVid·舔'), ('nv|lingerie-porn', 'NuVid·内衣'), ('nv|milf-porn', 'NuVid·熟女'), ('nv|massage-porn', 'NuVid·按摩'), ('nv|masturbation-porn', 'NuVid·自慰'), ('nv|mature-porn', 'NuVid·成熟'), ('nv|nipples-porn', 'NuVid·乳头'), ('nv|nylon-porn', 'NuVid·尼龙袜'), ('nv|old-young-porn', 'NuVid·老少'), ('nv|outdoor-porn', 'NuVid·户外'), ('nv|pov-porn', 'NuVid·POV'), ('nv|panties-porn', 'NuVid·内裤'), ('nv|pornstar-porn', 'NuVid·明星'), ('nv|public-porn', 'NuVid·公共'), ('nv|reality-porn', 'NuVid·真人秀'), ('nv|redhead-porn', 'NuVid·红发'), ('nv|russian-porn', 'NuVid·俄罗斯'), ('nv|shower-porn', 'NuVid·淋浴'), ('nv|small-cocks-porn', 'NuVid·小鸡巴'), ('nv|small-tits-porn', 'NuVid·小胸'), ('nv|softcore-porn', 'NuVid·软核'), ('nv|solo-porn', 'NuVid·单人自慰'), ('nv|spanking-porn', 'NuVid·打屁股'), ('nv|squirting-porn', 'NuVid·喷水'), ('nv|stockings-porn', 'NuVid·丝袜'), ('nv|strapon-porn', 'NuVid·穿戴'), ('nv|striptease-porn', 'NuVid·脱衣舞'), ('nv|swingers-porn', 'NuVid·换偶'), ('nv|thai-porn', 'NuVid·泰国'), ('nv|threesome-porn', 'NuVid·三人'), ('nv|titjob-porn', 'NuVid·乳交'), ('nv|toys-porn', 'NuVid·玩具'), ('nv|uniform-porn', 'NuVid·男同·制服'), ('nv|upskirt-porn', 'NuVid·男同·裙底'), ('nv|vintage-porn', 'NuVid·男同·复古'), ('nv|voyeur-porn', 'NuVid·男同·偷窥'), ('nv|webcam-porn', 'NuVid·男同·主播'), ('nv|amateur-gays-porn', 'NuVid·男同·素人'), ('nv|asian-gays-porn', 'NuVid·男同·亚洲'), ('nv|asslick-gays-porn', 'NuVid·男同·舔肛'), ('nv|bareback-porn', 'NuVid·男同·无套'), ('nv|gay-bdsm-porn', 'NuVid·男同·BDSM'), ('nv|gay-bears-porn', 'NuVid·男同·熊男'), ('nv|big-cocks-gays-porn', 'NuVid·男同·大鸡巴'), ('nv|black-gays-porn', 'NuVid·男同·黑人男同'), ('nv|gay-blowjobs-porn', 'NuVid·男同·口交'), ('nv|gay-bukkake-porn', 'NuVid·男同·颜射'), ('nv|crossdressers-porn', 'NuVid·男同·异装'), ('nv|cum-tributes-porn', 'NuVid·男同·射精致敬'), ('nv|cumshot-gays-porn', 'NuVid·男同·射精'), ('nv|gay-daddies-porn', 'NuVid·男同·爸爸男'), ('nv|emo-boys-porn', 'NuVid·男同·Emo男'), ('nv|european-gays-porn', 'NuVid·男同·欧洲'), ('nv|facial-gays-porn', 'NuVid·男同·颜射脸'), ('nv|fat-gays-porn', 'NuVid·男同·Fat Gay'), ('nv|fetish-gays-porn', 'NuVid·男同·恋物'), ('nv|gay-fisting-porn', 'NuVid·男同·拳交'), ('nv|gay-gangbang-porn', 'NuVid·男同·群交'), ('nv|gay-gaping-porn', 'NuVid·男同·张开'), ('nv|4k-gays-porn', 'NuVid·男同4K'), ('nv|gays-porn', 'NuVid·男同'), ('nv|gay-glory-holes-porn', 'NuVid·男同·隔墙洞'), ('nv|group-sex-gays-porn', 'NuVid·男同·多人'), ('nv|gay-handjobs-porn', 'NuVid·男同·手淫'), ('nv|hd-gays-porn', 'NuVid·男同HD'), ('nv|hunks-porn', 'NuVid·男同·猛男'), ('nv|interracial-gays-porn', 'NuVid·男同·跨种族'), ('nv|latin-gays-porn', 'NuVid·男同·拉丁'), ('nv|gay-massage-porn', 'NuVid·男同·按摩'), ('nv|gay-masturbation-porn', 'NuVid·男同·自慰'), ('nv|men-porn', 'NuVid·男同·男人'), ('nv|military-porn', 'NuVid·男同·军人'), ('nv|muscle-gays-porn', 'NuVid·男同·肌肉'), ('nv|old-young-gays-porn', 'NuVid·男同·老少'), ('nv|outdoor-gays-porn', 'NuVid·男同·户外'), ('nv|reality-gays-porn', 'NuVid·男同·真人秀'), ('nv|small-cocks-gays-porn', 'NuVid·男同·小鸡巴'), ('nv|solo-gays-porn', 'NuVid·男同·单人自慰'), ('nv|spanking-gays-porn', 'NuVid·人妖·打屁股'), ('nv|gay-striptease-porn', 'NuVid·人妖·脱衣舞'), ('nv|gay-toys-porn', 'NuVid·人妖·玩具'), ('nv|twinks-porn', 'NuVid·人妖·小鲜肉'), ('nv|uniform-gays-porn', 'NuVid·人妖·制服'), ('nv|gay-vintage-porn', 'NuVid·人妖·复古'), ('nv|gay-voyeur-porn', 'NuVid·人妖·偷窥'), ('nv|gay-webcam-porn', 'NuVid·人妖·主播'), ('nv|amateur-shemales-porn', 'NuVid·人妖·素人'), ('nv|asian-shemales-porn', 'NuVid·人妖·亚洲'), ('nv|asslick-shemales-porn', 'NuVid·人妖·舔肛'), ('nv|shemale-bareback-porn', 'NuVid·人妖·无套'), ('nv|shemale-bdsm-porn', 'NuVid·人妖·BDSM'), ('nv|big-asses-shemales-porn', 'NuVid·人妖·大屁股'), ('nv|big-cocks-shemales-porn', 'NuVid·人妖·大鸡巴'), ('nv|big-tits-shemales-porn', 'NuVid·人妖·大胸'), ('nv|black-and-ebony-shemales-porn', 'NuVid·人妖·黑人'), ('nv|blowjobs-shemales-porn', 'NuVid·人妖·口交'), ('nv|creampie-shemales-porn', 'NuVid·人妖·中出'), ('nv|cumshot-shemales-porn', 'NuVid·人妖·射精'), ('nv|european-shemale-porn', 'NuVid·人妖·欧洲'), ('nv|shemale-gangbang-porn', 'NuVid·人妖·群交'), ('nv|shemale-group-sex-porn', 'NuVid·人妖·多人'), ('nv|guy-fucks-shemale-porn', 'NuVid·人妖·男干人妖'), ('nv|handjob-shemales-porn', 'NuVid·人妖·手淫'), ('nv|hd-shemales-porn', 'NuVid·人妖HD'), ('nv|interracial-shemales-porn', 'NuVid·人妖·跨种族'), ('nv|ladyboys-porn', 'NuVid·人妖'), ('nv|latex-shemales-porn', 'NuVid·人妖·乳胶'), ('nv|latin-shemales-porn', 'NuVid·人妖·拉丁'), ('nv|shemale-lingerie-porn', 'NuVid·人妖·内衣'), ('nv|shemale-masturbation-porn', 'NuVid·人妖·自慰'), ('nv|shemale-outdoor-porn', 'NuVid·人妖·户外'), ('nv|shemale-pov-porn', 'NuVid·人妖·POV'), ('nv|4k-shemales-porn', 'NuVid·人妖4K'), ('nv|shemale-fucks-girl-porn', 'NuVid·人妖干女'), ('nv|shemale-fucks-guy-porn', 'NuVid·人妖干男'), ('nv|shemale-fucks-shemale-porn', 'NuVid·人妖干人妖'), ('nv|shemales-porn', 'NuVid·人妖'), ('nv|small-tits-shemales-porn', 'NuVid·人妖·小胸人妖'), ('nv|solo-shemales-porn', 'NuVid·人妖·单人自慰'), ('nv|shemale-stockings-porn', 'NuVid·人妖·丝袜'), ('nv|shemale-toys-porn', 'NuVid·人妖·玩具'), ('nv|shemale-webcam-porn', 'NuVid·人妖·主播')]  # 165s21:NuVid官网189分类全收剔teen/college/shemale-teens擦边3类,ALL/最新/HD/4K排前
    SK_CATS = [('sk|all','SexKBJ·全部ALL'), ('sk|latest','SexKBJ·最新'), ('sk|popular','SexKBJ·热门'), ('sk|korean-bj','SexKBJ·韩国BJ'), ('sk|korean-amateur','SexKBJ·韩国素人'), ('sk|afreecatv','SexKBJ·AfreecaTV')]  # 165s24:SexKBJ替换旧站填最后位,官网官方分类韩国BJ/素人/AfreecaTV全收,Premium付费剔掉只收免费全片,ALL/最新/热门排前左边小窗照前面站
    KBJ_CATS = [('kbj|all','KBJ·全部ALL'), ('kbj|korean-bj','KBJ·韩国BJ'), ('kbj|chinese-girl','KBJ·中国女孩')]  # 165s28:KBJ排现有最后(SexKBJ之后),官网官方分类韩国BJ/中国女孩全收+全部ALL排前左边小窗同前,全免费约100%
    BJAV_CATS = [('bjav|all','TheBJAV·全部ALL'), ('bjav|latest','TheBJAV·最新'), ('bjav|popular','TheBJAV·热门'), ('bjav|korean-bj','TheBJAV·韩国BJ'), ('bjav|pandatv','TheBJAV·PandaTV'), ('bjav|afreecatv','TheBJAV·AfreecaTV'), ('bjav|korean-amateur','TheBJAV·韩国素人'), ('bjav|flextv','TheBJAV·FlexTV'), ('bjav|popkontv','TheBJAV·PopkonTV'), ('bjav|mafiatv','TheBJAV·MafiaTV')]  # 165s33:TheBJAV排现有最后(KBJ之后),官网wp-json实测官方非空分类7类全收(韩国BJ66483/Panda21213/Afreeca2223/素人1117/Flex761/Popkon717/Mafia115,FC2等空类剔),ALL/最新/热门排前左边小窗同前,抽14条全免费约100%
    HER_CATS = [('her|all','HereXXX·全部ALL'), ('her|latest','HereXXX·最新'), ('her|korean-bj','HereXXX·韩国BJ'), ('her|korean-porn','HereXXX·Korean Porn'), ('her|vip','HereXXX·KVIP'), ('her|jvip','HereXXX·JVIP'), ('her|china','HereXXX·China'), ('her|voyeur-jp','HereXXX·Voyeur JP'), ('her|jav','HereXXX·JAV'), ('her|fc2ppv','HereXXX·FC2PPV'), ('her|myfans','HereXXX·MyFans'), ('her|asian-leak','HereXXX·Asian Leak'), ('her|mib','HereXXX·MIB')]  # 165s34:HereXXX排最后(herexxx跳KissJAV同站实锤),官网11分类全收(KoreanPorn210K/vip137K/jvip89K/china46K/voyeur34K/jav17K/fc2 15K/korean-bj13K/myfans9.7K/asian-leak1.5K/mib628),ALL/最新排前左边小窗同前,抽5类详情全免费抽链206,未成年擦边标题剔
    EPM_CATS = [('epm|tag:asian-massage', 'Eporner按摩·亚洲按摩'), ('epm|tag:thai-massage', 'Eporner按摩·泰国按摩'), ('epm|tag:korean-massage', 'Eporner按摩·韩国按摩'), ('epm|tag:japanese-massage', 'Eporner按摩·日本按摩'), ('epm|tag:vietnamese-massage', 'Eporner按摩·越南按摩'), ('epm|tag:chinese-massage', 'Eporner按摩·中国按摩'), ('epm|cat:massage', 'Eporner按摩·按摩'), ('epm|cat:asian', 'Eporner按摩·亚洲'), ('epm|all', 'Eporner按摩·全部ALL'), ('epm|cat:4k-porn', 'Eporner按摩·4K'), ('epm|cat:hd-1080p', 'Eporner按摩·HD1080p'), ('epm|cat:60fps', 'Eporner按摩·60FPS'), ('epm|cat:vr-porn', 'Eporner按摩·VR'), ('epm|cat:japanese', 'Eporner按摩·日本'), ('epm|cat:anal', 'Eporner按摩·肛交'), ('epm|cat:pov-porn', 'Eporner按摩·POV'), ('epm|cat:indian', 'Eporner按摩·印度'), ('epm|cat:milf', 'Eporner按摩·熟女'), ('epm|cat:hentai', 'Eporner按摩·动漫'), ('epm|cat:bbw', 'Eporner按摩·丰满'), ('epm|cat:pinay', 'Eporner按摩·菲律宾'), ('epm|cat:amateur', 'Eporner按摩·素人'), ('epm|cat:asmr', 'Eporner按摩·ASMR'), ('epm|cat:bdsm', 'Eporner按摩·BDSM'), ('epm|cat:big-ass', 'Eporner按摩·大屁股'), ('epm|cat:big-dick', 'Eporner按摩·大鸡巴'), ('epm|cat:big-tits', 'Eporner按摩·大胸'), ('epm|cat:cosplay', 'Eporner按摩·Cosplay'), ('epm|cat:creampie', 'Eporner按摩·中出'), ('epm|cat:cuckold', 'Eporner按摩·绿帽'), ('epm|cat:ebony', 'Eporner按摩·黑人'), ('epm|cat:footjob', 'Eporner按摩·足交'), ('epm|cat:group-sex', 'Eporner按摩·多人'), ('epm|cat:hardcore', 'Eporner按摩·硬核'), ('epm|cat:homemade', 'Eporner按摩·自拍'), ('epm|cat:indonesia', 'Eporner按摩·印尼'), ('epm|cat:interracial', 'Eporner按摩·跨种族'), ('epm|cat:latina', 'Eporner按摩·拉丁'), ('epm|cat:mature', 'Eporner按摩·成熟'), ('epm|cat:orgy', 'Eporner按摩·群交'), ('epm|cat:redhead', 'Eporner按摩·红发'), ('epm|cat:stepmom', 'Eporner按摩·继母'), ('epm|cat:stepsister', 'Eporner按摩·继姐妹'), ('epm|cat:threesome', 'Eporner按摩·三人'), ('epm|cat:vintage', 'Eporner按摩·复古'), ('epm|cat:gay', 'Eporner按摩·男同'), ('epm|cat:lesbians', 'Eporner按摩·女同'), ('epm|cat:shemale', 'Eporner按摩·人妖'), ('epm|cat:ai', 'Eporner按摩·AI'), ('epm|cat:bisexual', 'Eporner按摩·双性'), ('epm|cat:blonde', 'Eporner按摩·金发'), ('epm|cat:blowjob', 'Eporner按摩·口交'), ('epm|cat:bondage', 'Eporner按摩·捆绑'), ('epm|cat:brunette', 'Eporner按摩·黑发'), ('epm|cat:bukkake', 'Eporner按摩·颜射'), ('epm|cat:casting', 'Eporner按摩·选角'), ('epm|cat:compilation', 'Eporner按摩·合集'), ('epm|cat:cumshot', 'Eporner按摩·射精'), ('epm|cat:double-penetration', 'Eporner按摩·双插'), ('epm|cat:fat', 'Eporner按摩·Fat'), ('epm|cat:fetish', 'Eporner按摩·恋物'), ('epm|cat:fisting', 'Eporner按摩·拳交'), ('epm|cat:for-women', 'Eporner按摩·女性向'), ('epm|cat:gloryhole', 'Eporner按摩·Gloryhole'), ('epm|cat:handjob', 'Eporner按摩·手淫'), ('epm|cat:hd-sex', 'Eporner按摩·HD Sex'), ('epm|cat:hotel', 'Eporner按摩·酒店'), ('epm|cat:hotwife', 'Eporner按摩·Hotwife'), ('epm|cat:housewives', 'Eporner按摩·人妻'), ('epm|cat:hq-porn', 'Eporner按摩·HQ高清'), ('epm|cat:lingerie', 'Eporner按摩·内衣'), ('epm|cat:masturbation', 'Eporner按摩·自慰'), ('epm|cat:nurse', 'Eporner按摩·护士'), ('epm|cat:office', 'Eporner按摩·办公室'), ('epm|cat:old-man', 'Eporner按摩·Older Men'), ('epm|cat:outdoor', 'Eporner按摩·户外'), ('epm|cat:pawg', 'Eporner按摩·PAWG'), ('epm|cat:petite', 'Eporner按摩·娇小'), ('epm|cat:pornstar', 'Eporner按摩·明星'), ('epm|cat:pregnant', 'Eporner按摩·孕妇'), ('epm|cat:public', 'Eporner按摩·公共'), ('epm|cat:small-tits', 'Eporner按摩·小胸'), ('epm|cat:squirt', 'Eporner按摩·喷水'), ('epm|cat:striptease', 'Eporner按摩·脱衣舞'), ('epm|cat:swingers', 'Eporner按摩·换偶'), ('epm|cat:toys', 'Eporner按摩·玩具'), ('epm|cat:uncategorized', 'Eporner按摩·未分类'), ('epm|cat:uniform', 'Eporner按摩·制服'), ('epm|cat:webcam', 'Eporner按摩·主播'), ('epm|cat:sleep', 'Eporner按摩·Sleep'), ('epm|cat:doctor', 'Eporner按摩·医生')]  # 165s35:Eporner按摩排最后,亚洲按摩15350条+泰韩日越中按摩排前,官网87分类全补剔teens/students未成年擦边2类+all/massage/asian已排前不重复,左边小窗同前
    YPM_CATS = [('ypm|search:asian massage', 'Youporn按摩·亚洲按摩'), ('ypm|search:thai massage', 'Youporn按摩·泰国按摩'), ('ypm|search:korean massage', 'Youporn按摩·韩国按摩'), ('ypm|search:japanese massage', 'Youporn按摩·日本按摩'), ('ypm|search:vietnamese massage', 'Youporn按摩·越南按摩'), ('ypm|search:chinese massage', 'Youporn按摩·中国按摩'), ('ypm|category/massage', 'Youporn按摩·按摩'), ('ypm|category/asian', 'Youporn按摩·亚洲'), ('ypm|all', 'Youporn按摩·全部ALL'), ('ypm|category/verifiedamateurs', 'Youporn按摩·认证素人'), ('ypm|category/amateur', 'Youporn按摩·素人'), ('ypm|category/blowjob', 'Youporn按摩·口交'), ('ypm|category/bigtits', 'Youporn按摩·大胸'), ('ypm|category/bigass', 'Youporn按摩·大屁股'), ('ypm|category/cumshot', 'Youporn按摩·射精'), ('ypm|category/brunette', 'Youporn按摩·黑发'), ('ypm|category/anal', 'Youporn按摩·肛交'), ('ypm|category/arab', 'Youporn按摩·阿拉伯'), ('ypm|category/bbw', 'Youporn按摩·丰满'), ('ypm|category/bigdick', 'Youporn按摩·大鸡巴'), ('ypm|category/bisexual', 'Youporn按摩·双性'), ('ypm|category/blonde', 'Youporn按摩·金发'), ('ypm|category/bondage', 'Youporn按摩·捆绑'), ('ypm|category/brazilian', 'Youporn按摩·巴西'), ('ypm|category/bts', 'Youporn按摩·BTS'), ('ypm|category/bukkake', 'Youporn按摩·颜射'), ('ypm|category/cartoon', 'Youporn按摩·卡通'), ('ypm|category/casting', 'Youporn按摩·选角'), ('ypm|category/celebrity', 'Youporn按摩·名人'), ('ypm|category/compilation', 'Youporn按摩·合集'), ('ypm|category/cosplay', 'Youporn按摩·Cosplay'), ('ypm|category/creampie', 'Youporn按摩·中出'), ('ypm|category/cuckold', 'Youporn按摩·绿帽'), ('ypm|category/doublepenetration', 'Youporn按摩·双插'), ('ypm|category/ebony', 'Youporn按摩·黑人'), ('ypm|category/european', 'Youporn按摩·欧洲'), ('ypm|category/facials', 'Youporn按摩·颜射脸'), ('ypm|category/feet', 'Youporn按摩·恋足'), ('ypm|category/femaleorgasm', 'Youporn按摩·女性高潮'), ('ypm|category/fetish', 'Youporn按摩·恋物'), ('ypm|category/fingering', 'Youporn按摩·指交'), ('ypm|category/fisting', 'Youporn按摩·拳交'), ('ypm|category/french', 'Youporn按摩·法国'), ('ypm|category/funny', 'Youporn按摩·搞笑'), ('ypm|category/gangbang', 'Youporn按摩·群交'), ('ypm|category/german', 'Youporn按摩·德国'), ('ypm|category/group', 'Youporn按摩·Group'), ('ypm|category/handjob', 'Youporn按摩·手淫'), ('ypm|category/hardcore', 'Youporn按摩·硬核'), ('ypm|category/hd', 'Youporn按摩·HD高清'), ('ypm|category/hentai', 'Youporn按摩·动漫'), ('ypm|category/indian', 'Youporn按摩·印度'), ('ypm|category/interracial', 'Youporn按摩·跨种族'), ('ypm|category/japanese', 'Youporn按摩·日本'), ('ypm|category/latina', 'Youporn按摩·拉丁'), ('ypm|category/lesbian', 'Youporn按摩·女同'), ('ypm|category/lingerie', 'Youporn按摩·内衣'), ('ypm|category/masturbation', 'Youporn按摩·自慰'), ('ypm|category/mature', 'Youporn按摩·成熟'), ('ypm|category/milf', 'Youporn按摩·熟女'), ('ypm|category/muscle', 'Youporn按摩·Muscle'), ('ypm|category/orgy', 'Youporn按摩·群交'), ('ypm|category/parody', 'Youporn按摩·Parody'), ('ypm|category/party', 'Youporn按摩·派对'), ('ypm|category/pissing', 'Youporn按摩·Pissing'), ('ypm|category/popular-with-women', 'Youporn按摩·女性热门'), ('ypm|category/pov', 'Youporn按摩·POV'), ('ypm|category/public', 'Youporn按摩·公共'), ('ypm|category/pussy-licking', 'Youporn按摩·舔阴'), ('ypm|category/reality', 'Youporn按摩·真人秀'), ('ypm|category/redhead', 'Youporn按摩·红发'), ('ypm|category/romantic', 'Youporn按摩·浪漫'), ('ypm|category/rough', 'Youporn按摩·粗暴'), ('ypm|category/small-tits', 'Youporn按摩·小胸'), ('ypm|category/solo-girl', 'Youporn按摩·单人女'), ('ypm|category/solomale', 'Youporn按摩·单人男'), ('ypm|category/squirting', 'Youporn按摩·喷水'), ('ypm|category/stepfantasy', 'Youporn按摩·Step Fantasy'), ('ypm|category/striptease', 'Youporn按摩·脱衣舞'), ('ypm|category/tattoos', 'Youporn按摩·纹身'), ('ypm|category/threesome', 'Youporn按摩·三人'), ('ypm|category/toys', 'Youporn按摩·玩具'), ('ypm|category/transgender', 'Youporn按摩·变性'), ('ypm|category/vintage', 'Youporn按摩·复古'), ('ypm|category/virtualreality', 'Youporn按摩·VR'), ('ypm|category/webcam', 'Youporn按摩·主播')]  # 165s35:Youporn按摩排最后(Eporner之后),亚洲按摩+泰韩日越中按摩排前,官网82分类全补剔teens/college/youngandold擦边3类+massage21684/asian143420已排前不重复,左边小窗同前
    CATS = CATS + OK_CATS + XG_CATS + HQ_CATS + NV_CATS + SK_CATS + KBJ_CATS + BJAV_CATS + HER_CATS + EPM_CATS + YPM_CATS  # 165s35:Eporner+Youporn放后面Youporn最后,前面站排序首页不动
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
        return "鲍鱼聚合tv"  # 165s35:shao改名鲍鱼聚合tv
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
                _nv = [{"vod_id": i[0], "vod_name": i[1], "vod_pic": i[2], "vod_remarks": i[3]} for i in list(_nikia)]
                if _nv:
                    self._shrink_list(_nv, prio=1)
                    self._seed_pool("nikia|recommend", _nikia)
                # 165s36:全站卡顿根因=后台预热/预解析/分片预取抢带宽,init只热首页海报,不再后台抓12组+home_list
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
    _pic_sess = None
    def _pic_session(self):
        if Spider._pic_sess is None:
            Spider._pic_sess = self._session(new=True)  # 165s37:海报专用连接池,上游/预解析堵不死海报
        return Spider._pic_sess
    def _session(self, new=False):
        import requests
        if new:
            sess = requests.Session()
            try:
                from requests.adapters import HTTPAdapter
                sess.mount("https://", HTTPAdapter(pool_connections=24, pool_maxsize=24, max_retries=0))
                sess.mount("http://", HTTPAdapter(pool_connections=24, pool_maxsize=24, max_retries=0))
            except Exception:
                pass
            return sess
        if Spider._sess is None:
            Spider._sess = self._session(new=True)
        return Spider._sess
    _race_sessions = []
    def _race_session(self, idx):
        while len(Spider._race_sessions) <= idx:
            Spider._race_sessions.append(self._session(new=True))
        return Spider._race_sessions[idx]
    def _cache_put(self, key, val):
        Spider._cache[key] = (time.time(), val)
        if len(Spider._cache) > 520:
            _prot = ("detail|", "master|", "fetch|", "search|")
            _victims = [k for k in list(Spider._cache) if not k.startswith(_prot)][:120]
            if len(_victims) < 60:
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
        if str(tid).startswith(("cb|", "sc|", "kbj|", "bjav|", "her|", "epm|", "ypm|")) or "直播" in rem or "kbj.mobi" in str(v.get("vod_id") or "") or "thebjav.com" in str(v.get("vod_id") or "") or "kissjav.li" in str(v.get("vod_id") or ""):
            return False  # 165s28:KBJ全免费正片全抓,短舞片也是正片不按短片滤掉丢资源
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
    @staticmethod
    def _pic_expired(url):
        m = re.search(r"validto=(\d+)", url or "")
        return bool(m and int(m.group(1)) < time.time() + 3600)
    @staticmethod
    def _pic_dead(url):
        m = re.search(r"validto=(\d+)", url or "")
        return bool(m and int(m.group(1)) < time.time() + 300)
    def _preset_dead(self, items):
        _pics=[i[2] for i in (items or []) if len(i)>2 and i[2]]
        if not _pics: return False
        return sum(1 for u in _pics if self._pic_dead(u)) >= max(1, len(_pics)//2)
    def _preset_expired(self, items):
        return any(self._pic_expired(i[2] if len(i) > 2 else "") for i in (items or []))
    def _preset_items(self, items, limit=8, wait=1.8):  # 165s37:预置首屏海报等齐再出,提前热命中秒出
        vids = [{"vod_id": i[0], "vod_name": i[1], "vod_pic": i[2],
                 "vod_remarks": i[3]} for i in (items or [])]
        for v in vids:
            if not v.get("vod_pic") and "lesbian8.com/videos/" in (v.get("vod_id") or ""):
                _m = re.search(r"/videos/(\d+)/", v["vod_id"])
                if _m:
                    _id = int(_m.group(1))
                    v["vod_pic"] = "https://www.lesbian8.com/contents/videos_screenshots/%d/%d/320x180/1.jpg" % (_id // 1000 * 1000, _id)
        _fresh = [v for v in vids if not self._is_short(v) and not self._pic_expired(v.get('vod_pic'))]
        _stale = [v for v in vids if not self._is_short(v) and self._pic_expired(v.get('vod_pic'))]
        vids = (_fresh + [v for v in _stale if not self._pic_dead(v.get('vod_pic'))])[:limit + 4]  # 165s37:候选12选8/10,死图慢图不占整页  # 165s10:真死图不补位  # 165s9:候选少抓,整页海报凑齐更快  # 165s8:签名海报过期只降序不整组清空(Thumbzilla/RedTube/Tube8实锤16/16过期变空组)
        _l8 = any("lesbian8.com" in (v.get("vod_id") or "") for v in vids)
        _slow = any(h in (v.get("vod_id") or "") for v in vids for h in ("7mmtv.sx", "youjizz.com"))
        _out = self._shrink_list(vids, prio=0, wait=(wait+0.6 if _slow else wait), target=limit)  # 165s9:打开不等满3秒
        _ready = [v for v in _out if self._pic_ready(v.get("vod_pic"))]
        _unready = [v for v in _out if not self._pic_ready(v.get("vod_pic"))]
        return (_ready + _unready)[:limit]
    def _preset_fill_porndig(self, lst, tid):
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
                lst = self._shrink_list(lst, prio=0, wait=3.0, target=8)
        except Exception:
            pass
        return lst[:8]
    def _preset_refresh(self, key, tid):
        return  # 165s37:停预置后台刷新抢带宽,预置已刷新+提前热海报
        import threading as _t
        now = time.time()
        if now - Spider._preset_refreshed.get(key, 0) < 120:
            return
        Spider._preset_refreshed[key] = now
        def run():
            try:
                import threading as _t2
                _t2.Event().wait(4.0)
                while time.time() < getattr(Spider, "_play_pause_until", 0):
                    _t2.Event().wait(0.5)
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
        _hit = Spider._shrink_cache.get("s38|" + (url or ""))  # 165s37:缓存键加版本,旧直连映射不复用
        if _hit is not None:
            return _hit
        _raw = Spider._shrink_pic_once(url)
        _out = _raw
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
        _direct_hosts = ("icdn04.teenxy.com", "icdn05.teenxy.com", "lesbian8.com",
                         "thumbs.externulls.com", "cdntrex.com", "thumb-cdn77.xvideos-cdn.com",
                         "pix-fl.phncdn.com", "thumb-cdn77.xnxx-cdn.com", "fi1-ph.ypncdn.com",
                         "xhcdn.com", "hctn.nv7s.com", "tn.upornia.com", "tn.hdzog.com",
                         "tn1.pornzog.com", "static-ca-cdn.eporner.com", "th-eu4.pornone.com",
                         "empflix.com", "acdn.sunporno.com", "cdn.hentaiworld.tv",
                         "thumb.live.mmcdn.com", "static-proxy.strpst.com", "javtiful.com",
                         "icdn.123av.me", "cdn1.sexvid.xxx", "cdnth.zbporn.com",
                         "koreanpornmovie.com", "image-cdn.porndig.com", "watchporn.to",
                         "cdne-pics.youjizz.com", "cdn.pornyteen.com", "www.best18porn.com",
                         "static.ok.xxx", "fastporndelivery.hqporner.com", "nvdst.com",
                         "sexkbj.com", "kbj.mobi", "thebjav.com", "cdnhop.com", "i.xgroovy.com")
        if _raw.startswith("http") and "127.0.0.1" not in _raw and "pix-cdn77." not in _raw \
                and any(_h in _raw for _h in _direct_hosts):
            _out = _raw  # 165s38超级直连:壳子原生并行下海报,不经本地py代理串行堵路
            if len(Spider._pic_raw) > 4000:
                for _k in list(Spider._pic_raw)[:500]:
                    Spider._pic_raw.pop(_k, None)
            Spider._pic_raw[_out] = _raw  # 165s38:直连也登记参加预热等齐+CDN预热,整页齐了才出页
        elif _raw.startswith("http") and "127.0.0.1" not in _raw\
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
        Spider._shrink_cache["s38|" + (url or "")] = _out
        return _out
    _pic_raw = {}
    _pic_bytes = {}
    _pic_inflight = {}
    _pic_sem = None
    _pic_host_sems = {}
    _pic_host_lock = None
    def _pic_host_sem(self, url):
        # 165s15:同图床并发封顶6,直开10路+队列6路雪崩打爆图床整页黑框(实测6路整页快于8路)
        import threading as _th
        if Spider._pic_host_lock is None:
            Spider._pic_host_lock = _th.Lock()
        _host = re.sub(r"^https?://([^/]+).*$", r"\1", url or "")
        with Spider._pic_host_lock:
            _sem = Spider._pic_host_sems.get(_host)
            if _sem is None:
                if len(Spider._pic_host_sems) > 120:
                    Spider._pic_host_sems.clear()
                _sem = Spider._pic_host_sems[_host] = _th.BoundedSemaphore(8)  # 165s37:整页8张同图床一波全开,6路必有2张排队逐张蹦
            return _sem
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
                ("porndig.com", "https://www.porndig.com/"), ("1024cdn.sx", "https://7mmtv.sx/"), ("1025cdn.sx", "https://7mmtv.sx/"),
                ("1026cdn.sx", "https://7mmtv.sx/"), ("hentaimama.io", "https://hentaimama.io/"),
                ("perfectgirls.xxx", "https://www.perfectgirls.xxx/"), ("watchporn.to", "https://watchporn.to/"),
                ("cdn.hentaiworld.tv", "https://hentaiworld.tv/"), ("hentaiworld.tv", "https://hentaiworld.tv/"),
                ("youjizz.com", "https://www.youjizz.com/"), ("pornyteen.com", "https://pornyteen.com/"),
                ("best18porn.com", "https://www.best18porn.com/"), ("static.ok.xxx", "https://ok.xxx/"), ("ok.xxx", "https://ok.xxx/"), ("i.xgroovy.com", "https://cn.xgroovy.com/"), ("xgroovy.com", "https://cn.xgroovy.com/"), ("hqporner.com", "https://hqporner.com/"), ("nvdst.com", "https://www.nuvid.com/"), ("nuvid.com", "https://www.nuvid.com/"), ("sexkbj.com", "https://sexkbj.com/"), ("kbj.mobi", "https://kbj.mobi/"), ("thebjav.com", "https://thebjav.com/"), ("kissjav.li", "https://kissjav.li/"), ("cdnhop.com", "https://kissjav.li/"))  # 165s28:KBJ海报官网  # 165s15:XG走cn中文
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
    _play_pause_until = 0
    def _fg_priority(self, pause=15):
        Spider._bg_pause_until = max(getattr(Spider, "_bg_pause_until", 0), time.time() + pause); Spider._play_pause_until = max(getattr(Spider, "_play_pause_until", 0), time.time() + pause)
    def _pic_dispatcher(self):
        import threading, heapq
        if Spider._pic_queue is None:
            Spider._pic_queue = []
            Spider._pic_cond = threading.Condition()
        if not Spider._pic_workers_on:
            Spider._pic_workers_on = True
            for _i in range(10):  # 165s37:海报worker10=前台8+提前热下组2
                threading.Thread(target=self._pic_worker, daemon=True).start()
        return Spider._pic_cond
    _pic_running = {0: 0, 1: 0, 2: 0}
    _pic_running_l8 = 0
    def _pic_worker(self):
        cond = Spider._pic_cond
        caps = {0: 8, 1: 4, 2: 1}  # 165s37:提前热下一组4路,前台8路优先
        while True:
            with cond:
                job = None; prio = 0
                while job is None:
                    if not Spider._pic_queue:
                        cond.wait(); continue
                    _fg_busy = Spider._pic_running[0] > 0 or any(q[0] == 0 for q in Spider._pic_queue)
                    _paused = time.time() < getattr(Spider, "_play_pause_until", 0)
                    for idx, q in enumerate(Spider._pic_queue):
                        if ("sexkbj.com" in q[2] or "kbj.mobi" in q[2] or "thebjav.com" in q[2] or "kissjav.li" in q[2] or "cdnhop.com" in q[2]) and _paused:
                            continue  # 165s28:KBJ播放时自家海报全让路不抢播放带宽
                        if "lesbian8.com" in q[2] and _paused:
                            continue
                        if q[0] > 0 and _paused:
                            continue
                        if q[0] == 1 and _fg_busy and Spider._pic_running[1] >= 4:  # 165s37:提前热4路
                            continue
                        if q[0] > 1 and _fg_busy:
                            continue
                        if "lesbian8.com" in q[2] and Spider._pic_running_l8 >= 4:
                            continue
                        if any(h in q[2] for h in ("tn.txxx.tube", "hctn.nv7s.com", "tn1.pornzog.com", "cdne-pics.youjizz.com", "1024cdn.sx", "1025cdn.sx", "1026cdn.sx", "xhcdn.com")) and sum(1 for _q in Spider._pic_queue if False) >= 0 and getattr(Spider, "_pic_running_slow", 0) >= 4:
                            continue
                        if Spider._pic_running[q[0]] < caps[q[0]]:
                            prio, _seq, job = Spider._pic_queue.pop(idx)
                            break
                    if job is None:
                        cond.wait(0.2)
                Spider._pic_queued.pop(job, None)
                Spider._pic_running[prio] += 1
                if "lesbian8.com" in job:
                    Spider._pic_running_l8 += 1
                if any(h in job for h in ("tn.txxx.tube", "hctn.nv7s.com", "tn1.pornzog.com", "cdne-pics.youjizz.com", "1024cdn.sx", "1025cdn.sx", "1026cdn.sx", "xhcdn.com")):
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
                    if any(h in job for h in ("tn.txxx.tube", "hctn.nv7s.com", "tn1.pornzog.com", "cdne-pics.youjizz.com", "1024cdn.sx", "1025cdn.sx", "1026cdn.sx", "xhcdn.com")):
                        Spider._pic_running_slow = max(0, getattr(Spider, "_pic_running_slow", 0) - 1)
                    cond.notify_all()
    def _pic_enqueue(self, jobs, prio=0):
        import heapq
        cond = self._pic_dispatcher()
        with cond:
            if prio == 0 and len(jobs) >= 4:
                _keep = set(jobs)
                # 165s36:切页清旧账,旧下页/预热海报(prio1/2)不再排队抢新页带宽,只留最新8个prio1
                _p1 = [q for q in Spider._pic_queue if q[0] == 1][-24:]  # 165s37:提前热下2组24张不被切页清掉
                _p1set = {q[2] for q in _p1}
                _stale = [q[2] for q in Spider._pic_queue if q[0] == 2 or (q[0] == 1 and q[2] not in _p1set)]
                if _stale:
                    Spider._pic_queue = [q for q in Spider._pic_queue if q[2] not in set(_stale)]
                    heapq.heapify(Spider._pic_queue)
                    for _d in _stale:
                        Spider._pic_queued.pop(_d, None)
                _drop = [q[2] for q in Spider._pic_queue if q[0] == 0 and q[2] not in _keep]
                if _drop:
                    Spider._pic_queue = [q for q in Spider._pic_queue if not (q[0] == 0 and q[2] not in _keep)]
                    heapq.heapify(Spider._pic_queue)
                    for _d in _drop:
                        Spider._pic_queued.pop(_d, None)
            for job in dict.fromkeys(jobs):
                if not job:
                    continue
                if job.startswith("img:"):
                    if job[4:].replace("new2.bnghgs.cn", "new2.efzstic.cn") in getattr(Spider, "_img_cache", {}):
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
    def _pic_wait(self, jobs, budget, target=None, direct=True):
        deadline = time.time() + budget
        _t0 = time.time()
        want = [j for j in dict.fromkeys(jobs) if j]
        if not want:
            return
        import threading as _th
        if direct:
            # 165s9:直开前先从队列摘除同一批job,杜绝队列worker+直连双抓打爆图床
            try:
                cond = self._pic_dispatcher()
                with cond:
                    _keep = set(want)
                    Spider._pic_queue = [q for q in Spider._pic_queue if q[2] not in _keep]
                    import heapq as _hq; _hq.heapify(Spider._pic_queue)
                    for _j in want:
                        Spider._pic_queued.pop(_j, None)
                    cond.notify_all()
            except Exception:
                pass
            for _j in want:  # 165s10:爱交img海报摘队列后真抓,不再永不执行黑框
                if _j.startswith('img:'):
                    if _j[4:].replace("new2.bnghgs.cn", "new2.efzstic.cn") not in getattr(Spider, "_img_cache", {}) and _j not in Spider._pic_inflight:
                        _th.Thread(target=self._img_fetch, args=(_j[4:],), daemon=True).start()
                    continue
                if _j in Spider._pic_bytes or _j in Spider._pic_inflight:
                    continue
                # 165s36:直开海报线程封顶8,旧版每页无上限开线程连翻堆40+线程全站卡
                if getattr(Spider, "_pic_direct_sem", None) is None:
                    Spider._pic_direct_sem = _th.BoundedSemaphore(12)  # 165s38:候选12张一波全开选8张整页出
                if Spider._pic_direct_sem.acquire(timeout=0.15):
                    def _direct(_u=_j):
                        try:
                            self._pic_fetch_now(_u)
                        finally:
                            Spider._pic_direct_sem.release()
                    _th.Thread(target=_direct, daemon=True).start()
                else:
                    self._pic_enqueue([_j], prio=0)
        while time.time() < deadline:
            done = 0
            for j in want:
                if j.startswith("img:"):
                    if j[4:].replace("new2.bnghgs.cn", "new2.efzstic.cn") in getattr(Spider, "_img_cache", {}):
                        done += 1
                elif j in Spider._pic_bytes:
                    done += 1
            _tgt = target or len(want)
            if done >= _tgt:  # 165s17:差1张也等齐,不先出页逐张蹦
                break
            time.sleep(0.03)
    def _pic_fetch_now(self, url):
        import threading
        _hit = Spider._pic_bytes.get(url)
        if _hit:
            return _hit
        _fail_age = time.time() - getattr(Spider, "_pic_fail", {}).get(url, 0)
        _fail_ttl = 60 if getattr(Spider, "_pic_dead_urls", None) and url in Spider._pic_dead_urls else 4
        if _fail_age < _fail_ttl and not getattr(Spider, "_pic_force", False):
            return [502, "text/plain", "pic fail cached"]  # 165s38:真死图404负缓存60s,超时等瞬时失败只4s不黑久留
        import threading as _th2
        if getattr(Spider, "_pic_claim_lock", None) is None:
            Spider._pic_claim_lock = _th2.Lock()
        with Spider._pic_claim_lock:
            _ev = Spider._pic_inflight.get(url)
            _mine = _ev is None
            if _mine:
                _ev = threading.Event()
                Spider._pic_inflight[url] = _ev
        if not _mine:
            _ev.wait(6)
            _hit = Spider._pic_bytes.get(url)
            if _hit:
                return _hit
            return [502, "text/plain", "pic inflight timeout"]
        _host_sem = self._pic_host_sem(url); _host_ok = False
        try:
            _host_ok = _host_sem.acquire(timeout=4)
            if not _host_ok:
                return [502, "text/plain", "pic host busy"]
            _hdrs = {"User-Agent": self.UA, "Accept": "image/webp,image/jpeg,image/*,*/*"}
            _ref = self._pic_referer(url)
            if _ref:
                _hdrs["Referer"] = _ref
            _out = [502, "text/plain", "pic fail"]
            _l8 = "lesbian8.com" in url
            _ft0 = time.time()
            for _try in range(2):  # 165s37:referer/无referer两试,连环重试堵图床
                try:
                    _h = _hdrs if _try == 0 else ({"User-Agent": self.UA, "Accept": "image/*,*/*"} if _try == 1 else
                                                  {"User-Agent": self.DUA, "Accept": "image/*,*/*",
                                                   **({"Referer": _ref} if _ref else {})})
                    _u = url
                    if _try >= 1:
                        _u = (url.replace("https://tn1.pornzog.com", "http://tn1.pornzog.com")
                              .replace("https://n3.1026cdn.sx", "http://n3.1026cdn.sx")
                              .replace("https://n3.1025cdn.sx", "http://n3.1025cdn.sx")
                              .replace("https://n3.1024cdn.sx", "http://n3.1024cdn.sx")
                              .replace("cdne-pics.youjizz.com", "cdn-pics.youjizz.com")
                              .replace("www.lesbian8.com", "lesbian8.com")
                              .replace("THUMBNUM", "15")
                              .replace("http://static.ok.xxx", "https://static.ok.xxx").replace("/640x360/", "/320x180/") if "static.ok.xxx" in url else
                              url.replace("https://tn1.pornzog.com", "http://tn1.pornzog.com")
                              .replace("https://n3.1026cdn.sx", "http://n3.1026cdn.sx")
                              .replace("https://n3.1025cdn.sx", "http://n3.1025cdn.sx")
                              .replace("https://n3.1024cdn.sx", "http://n3.1024cdn.sx")
                              .replace("cdne-pics.youjizz.com", "cdn-pics.youjizz.com")
                              .replace("www.lesbian8.com", "lesbian8.com")
                              .replace("THUMBNUM", "15"))  # 165s12:OK640失败降320兜底不黑框
                    _r = self._pic_session().get(_u, headers=_h, timeout=(3, 6))  # 165s38:慢图床冷墙4s+,3.5读超时误杀整页  # 165s37:海报专用池+超时收紧  # 165s37:慢图床单张2-3秒,3.5秒封顶误杀整页黑
                    _ct = _r.headers.get("content-type") or ""
                    if _r.status_code == 200 and _ct.startswith("image/") and len(_r.content) > 500:
                        _out = [200, _ct.split(";")[0], _r.content]
                        break
                    if _r.status_code in (404, 410):
                        if _try >= 1:  # 165s37:首试404换referer再试一次才判死
                            _dead = getattr(Spider, "_pic_dead_urls", None)
                            if _dead is None:
                                _dead = Spider._pic_dead_urls = set()
                            if len(_dead) > 1500:
                                _dead.clear()
                            _dead.add(url)
                            break
                    elif _r.status_code == 403 and _try >= 1:
                        break
                except Exception:
                    break  # 165s38:超时/断连不再串行重试叠等待,瞬时失败4s后可再试
            if _out[0] != 200:
                _pf = getattr(Spider, "_pic_fail", None)
                if _pf is None:
                    _pf = Spider._pic_fail = {}
                if len(_pf) > 800:
                    for _k in list(_pf)[:300]:
                        _pf.pop(_k, None)
                _pf[url] = time.time()  # 165s36:死海报负缓存60秒,滑回去不反复重抓抢带宽
            if _out[0] == 200:
                if len(Spider._pic_bytes) > 2500:
                    for _k in list(Spider._pic_bytes)[:500]:
                        Spider._pic_bytes.pop(_k, None)
                Spider._pic_bytes[url] = _out
            return _out
        finally:
            if _host_ok:
                try: _host_sem.release()
                except Exception: pass
            if Spider._pic_inflight.get(url) is _ev:
                Spider._pic_inflight.pop(url, None)
            _ev.set()
    def _img_fetch(self, url):
        import threading
        url = (url or "").replace("new2.bnghgs.cn", "new2.efzstic.cn")  # 165s37:先归一域名再查缓存,旧版存新key查旧key爱交整页黑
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
                    r = self._pic_session().get(url, headers={"User-Agent": self.UA,
                                               "Referer": "https://aijiaox.com/"},
                                 timeout=(2, 4) if _try == 0 else (2, 4))  # 165s11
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
        return self._pic_fetch_now(url)
    def _pic_prefetch(self, raws, prio=1):
        self._pic_enqueue(list(raws or []), prio=prio)
    @staticmethod
    def _shrink_pic_once(url):
        u = (url or "").strip()
        if u.startswith("//"):
            u = "https:" + u
        if "pornone.com" in u:
            return re.sub(r"/[bd](\d+\.jpg)(\?|$)", r"/d\1\2", u)  # 165s37:b档82KB拖整页,d档20KB实测200不糊
        if "@Referer=" in u:
            u = u.split("@Referer=")[0]
        if "externulls.com" in u:
            return re.sub(r"size=\d+x\d+", "size=400x225", u)
        # 165s37:xHamster海报签名URL改尺寸必404,不动原图
        if "empflix" in u:
            return re.sub(r"q\d+w\d+r", "q80w560r", u)  # 165s37:640档30KB+,560档整页更快不糊
        if "eporner.com" in u and re.search(r"_\d+\.(jpg|webp)$", u):
            return re.sub(r"_\d+\.(jpg|webp)$", "_360.jpg", u)
        if "thumb.live.mmcdn.com/ri/" in u:
            return u.replace("/ri/", "/riw/")
        if "-thumb-small" in u:
            return u.replace("-thumb-small", "-thumb-big")
        if "teenxy.com" in u and u.endswith("_1.webp"):
            return u[:-5] + ".jpg"
        if "lesbian8.com" in u:
            return u
        if "THUMBNUM" in u:
            return u.replace("THUMBNUM", "15")
        if "tn1.pornzog.com" in u:
            return u.replace("https://tn1.pornzog.com", "http://tn1.pornzog.com")
        if "1026cdn.sx" in u or "1025cdn.sx" in u or "1024cdn.sx" in u:
            return u.replace("https://", "http://", 1)
        if "watchporn.to" in u:
            return u  # 336x189小图11KB整页出, 通用preview.jpg178KB拖海报
        if "perfectgirls.xxx" in u:
            return re.sub(r"/(?:preview|\d{3,4}x\d{3,4}/\d+)\.jpg$", "/960x540/1.jpg", u)
        if "best18porn.com" in u:
            return u
        if "static.ok.xxx" in u:
            return u.replace("https://static.ok.xxx", "http://static.ok.xxx", 1)  # 165s12:HTTPS握手慢墙2.65秒,HTTP墙1.2秒,治新站海报黑框
        if "i.xgroovy.com" in u:
            # 165s14:preview.jpg实测440KB拖整页,640x360/1.jpg实测30KB 200,海报整页齐
            return re.sub(r"/preview\.jpg$", "/640x360/1.jpg", u)
        if "sexvid.xxx" in u or "zbporn.com" in u:
            return u
        # 165s11:KVS保留官网小缩略图,不改preview大图拖海报滑动
        return u
    def _shrink_list(self, vids, prio=0, wait=0, target=None):
        out = []
        for v in vids or []:
            if not v.get("vod_pic") and "lesbian8.com/videos/" in (v.get("vod_id") or ""):
                _m = re.search(r"/videos/(\d+)/", v["vod_id"])
                if _m:
                    _id = int(_m.group(1)); v = dict(v)
                    v["vod_pic"] = "https://www.lesbian8.com/contents/videos_screenshots/%d/%d/320x180/1.jpg" % (_id // 1000 * 1000, _id)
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
        if wait and target and prio == 0:
            # 165s38:等齐到真齐为止(冷图床墙3.5-4.1s实测,旧1.8s必黑页);快站齐了秒出,慢站5.5s封顶,无进展3s放弃
            self._pic_prefetch(_jobs, prio=prio)
            _deadline = time.time() + max(wait, 5.5)
            _last_done, _last_prog = -1, time.time()
            while time.time() < _deadline:
                self._pic_wait(_jobs, 0.5, target=target, direct=True)
                _done = sum(1 for _j in _jobs if _j and (_j in Spider._pic_bytes or (_j.startswith("img:") and _j[4:].replace("new2.bnghgs.cn", "new2.efzstic.cn") in getattr(Spider, "_img_cache", {}))))
                if _done >= target:
                    break
                if not any(_j in Spider._pic_inflight for _j in _jobs if _j) and time.time() + 4.5 < _deadline:
                    break  # 165s38:候选全失败无在飞,不傻等满封顶出页靠直连重试
                if _done != _last_done:
                    _last_done, _last_prog = _done, time.time()
                elif _done > 0 and time.time() - _last_prog > 2.5:
                    break  # 165s38:已有图到齐后2.5s无进展才出页;0张时等满封顶(冷墙4s+首图未到不是死)
        else:
            self._pic_prefetch(_jobs, prio=prio)
            if wait:
                self._pic_wait(_jobs, wait, target=target, direct=(prio == 0))
        return out
    def _pic_ready(self, vod_pic):
        j = Spider._pic_raw.get(vod_pic or "", "")
        if not j:
            return False
        if j.startswith("img:"):
            return j[4:].replace("new2.bnghgs.cn", "new2.efzstic.cn") in getattr(Spider, "_img_cache", {})
        return j in Spider._pic_bytes
    _warm_next_set = set()
    def _warm_next(self, tid, page):
        key = "%s|%s" % (tid, page)
        if key in Spider._warm_next_set:
            return
        Spider._warm_next_set.add(key)
        if len(Spider._warm_next_set) > 300:
            Spider._warm_next_set = set(list(Spider._warm_next_set)[-150:])
        _gen = getattr(Spider, "_fg_gen", 0)
        def run():
            try:
                import threading as _t
                if getattr(Spider, "_fg_gen", 0) != _gen:
                    return  # 165s37:已切站,旧下页预热作废
                # 165s36:下页预热全站只跑1个且等前台海报全空闲,旧版每页一个连翻堆积抢带宽
                if getattr(Spider, "_warm_sem", None) is None:
                    Spider._warm_sem = _t.BoundedSemaphore(1)
                if not Spider._warm_sem.acquire(blocking=False):
                    return
                try:
                    _t.Event().wait(8)  # 165s37:下页预热等8秒空闲,顺序切站不堆积堵海报
                    _ww = 0.0
                    while _ww < 6 and (Spider._pic_running.get(0, 0) > 0 or any(q[0] == 0 for q in (Spider._pic_queue or [])) or time.time() < getattr(Spider, "_play_pause_until", 0)):
                        _t.Event().wait(0.4); _ww += 0.4
                    if _ww >= 6:
                        return
                    if getattr(Spider, "_cur_tid", None) not in (None, tid) and not str(getattr(Spider, "_cur_tid", "")).startswith("group|"):
                        return
                    self._category_page(tid, page, False, {}, _bg_warm=True)
                finally:
                    Spider._warm_sem.release()
            except Exception:
                pass
            finally:
                Spider._warm_next_set.discard(key)
        try:
            import threading
            threading.Thread(target=run, daemon=True).start()
        except Exception:
            Spider._warm_next_set.discard(key)
    def _ahead_warm(self, tid):
        # 165s37:用户顺序切站,提前热下2组首屏海报(prio1,不抢前台),切到时缓存命中整页一起出
        try:
            _gids = [g[0] for g in self._groups()]
            if tid not in _gids:
                return
            _i = _gids.index(tid)
            _preset = self._preset().get("groups") or {}
            _special = {"group|site:nv": getattr(self, "NV_PRESET", []), "group|site:sk": getattr(self, "SK_PRESET", []),
                        "group|site:kbj": getattr(self, "KBJ_PRESET", []), "group|site:bjav": getattr(self, "BJAV_PRESET", []),
                        "group|site:her": getattr(self, "HER_PRESET", []), "group|site:epm": getattr(self, "EPM_PRESET", []),
                        "group|site:ypm": getattr(self, "YPM_PRESET", [])}
            for _gid in _gids[_i + 1:_i + 4]:  # 165s38:提前热下3组首屏海报
                _items = _preset.get(_gid) or _special.get(_gid) or []
                if _items and not self._preset_dead(_items):
                    _vids = [{"vod_id": i[0], "vod_name": i[1], "vod_pic": i[2], "vod_remarks": i[3]} for i in _items[:12]]
                    self._shrink_list(_vids, prio=1)
        except Exception:
            pass
    def _align_pool(self, tid, lst):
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
            _to = (min(4.0, max(1.5, timeout)), max(1.5, timeout))  # 165s18:慢网连接3秒掐死全站,连接放宽到4秒读仍按预算
            if data is not None:
                r = sess.post(url, headers=h, data=data, timeout=_to)
            else:
                r = sess.get(url, headers=h, timeout=_to)
            return r.text or "", r.url or url, r.status_code
        except Exception:
            if "rule34video.com" in url:
                try:
                    sess = self._race_session(session_idx) if session_idx is not None else self._session(new=new_session)
                    r = sess.get(url, headers=h, timeout=_to, verify=False)
                    return r.text or "", r.url or url, r.status_code
                except Exception:
                    pass
            return "", url, 0
    def _fetch(self, url, referer=None, ua=None, timeout=4, headers=None, data=None,
               marker=None, minlen=0, tries=1):
        """抓页；marker/minlen 不满足视为年龄墙/空壳，换新session重试。"""
        _nocache = data is not None or ".m3u8" in url or "roomlist" in url or "get_edge" in url or "doppiocdn" in url or "porndoe.com/service/" in url
        _fk = "fetch|" + url
        _hit = None if _nocache else Spider._cache.get(_fk)
        if _hit and time.time() - _hit[0] < 600 and _hit[1]\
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
                    self._cache_put(_fk, text)
                return text
        return text
    def _fetch_race(self, url, referer=None, marker=None, minlen=0, ua=None, n=2, timeout=4):  # 165s36:竞速默认2路,3路每页三倍请求拖全站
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
                for f in as_completed(futs, timeout=timeout + 0.6):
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
        if time.time() - _race_t0 >= timeout:  # 165s8:竞速已等满不再串行叠加超时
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
                 and not t.startswith(("pg|", "hw|", "wp|", "nv|", "sk|", "kbj|", "bjav|", "her|", "epm|", "ypm|"))  # 165s28:KBJ不进亚洲组不拖前面
                 and t not in self.OFFICIAL_NEW
                 and "综艺" not in n and any(k in n for k in self._ASIAN_K)]
        beauty = [(t, n) for t, n in self.CATS if (t, n) not in asian
                  and t != "nikia|recommend" and not t.startswith(("pg|", "hw|", "wp|", "nv|", "sk|", "kbj|", "bjav|", "her|", "epm|", "ypm|"))
                  and t not in self.OFFICIAL_NEW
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
                                           "Joymii", "高画质", "粉", "馒头")) else\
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
                      "hw": 21, "cb": 22, "sc": 23, "javtiful": 24, "av123": 25,
                      "sexvid": 26, "zbporn": 27, "korean": 28, "porndig": 29,
                      "wp": 30, "youjizz": 31, "pornyteen": 32, "best18": 33, "ok": 34, "xg": 35, "hq": 36, "nv": 37, "sk": 38, "kbj": 39, "bjav": 40, "her": 41, "epm": 42, "ypm": 43}
        _asian_order = ['XVideos·亚洲大长腿', 'XVideos·亚洲特写搜索', 'XVideos·亚洲主播女神搜索', 'TEENXY·亚洲', 'TEENXY·日本', 'TEENXY·中国搜索', 'TEENXY·泰国搜索', 'TEENXY·韩国搜索', 'Lesbian8·亚洲女同', 'Lesbian8·韩国女同', 'Lesbian8·中国女同', 'Beeg·亚洲', 'Beeg·日本', 'Beeg·韩国', 'Beeg·中国', 'Beeg·泰国', 'Porntrex·亚洲', 'Porntrex·日本', 'XVideos·中国网红搜索', 'XVideos·探花搜索', 'XVideos·糖心搜索', 'XVideos·天美免费搜索', 'XVideos·蜜桃搜索', 'XVideos·91制片厂搜索', 'XVideos·韩国', 'XVideos·日本', 'XVideos·泰国', 'XVideos·越南', 'XVideos·菲律宾', 'XVideos·印尼', 'XVideos·马来西亚', 'XVideos·台湾', 'XVideos·香港', 'XVideos·亚洲', 'Pornhub·亚洲', 'Pornhub·日本', 'Pornhub·韩国', 'Pornhub·中国', 'Pornhub·泰国', 'XNXX·亚洲', 'XNXX·日本', 'XNXX·韩国', 'XNXX·中国', 'XNXX·泰国', 'YouPorn·亚洲', 'RedTube·亚洲', 'Tube8·亚洲', 'Eporner·亚洲', 'PornOne·亚洲', 'xHamster·亚洲', 'TXXX·亚洲', 'SunPorno·亚洲', 'PornZog·亚洲', 'HClips·亚洲', 'Upornia·亚洲', 'HDZog·亚洲', 'YouPorn·日本', 'YouPorn·韩国', 'RedTube·日本', 'RedTube·韩国', 'Tube8·日本', 'Tube8·韩国', 'Eporner·日本', 'Eporner·韩国', 'PornOne·日本', 'PornOne·韩国', 'xHamster·日本', 'xHamster·韩国', 'TXXX·日本', 'TXXX·韩国', 'PornZog·日本', 'PornZog·韩国', 'HClips·日本', 'HClips·韩国', 'Upornia·日本', 'Upornia·韩国', 'HDZog·日本', 'HDZog·韩国', 'Thumbzilla·亚洲', 'Thumbzilla·日本', 'Thumbzilla·韩国', 'SunPorno·日本', 'SunPorno·韩国', 'EmpFlix·亚洲', 'EmpFlix·日本', 'EmpFlix·韩国', 'Chaturbate·直播·亚洲', 'Chaturbate·直播·亚洲女', 'Chaturbate·直播·中国', 'Stripchat·直播·中国', 'Stripchat·直播·亚洲', 'YouPorn·泰国', 'RedTube·中国', 'RedTube·泰国', 'Tube8·中国', 'Tube8·泰国', 'Thumbzilla·中国', 'Thumbzilla·泰国', 'Eporner·中国', 'Eporner·泰国', 'Eporner·菲律宾', 'PornOne·中国', 'PornOne·泰国', 'xHamster·中国', 'SunPorno·中国', 'SunPorno·泰国', 'EmpFlix·中国', 'EmpFlix·泰国', 'PornZog·中国', 'PornZog·泰国', 'TXXX·中国', 'TXXX·泰国', 'HClips·中国', 'HClips·泰国', 'Upornia·中国', 'Upornia·泰国', 'HDZog·中国', 'HDZog·泰国']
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
            elif _pre == "best18":
                sites[_pre].sort(key=lambda c: _cat_order.get(c[0], 999))
            elif _pre == "pornyteen":
                _pt_order = ["pornyteen|"+_p for _p in ("categories/asian","search/japanese","search/korean","search/thai","search/petite","categories/teen","most-recent","most-viewed","top-rated","categories/amateur","categories/blonde","categories/brunette","categories/redhead","categories/small-tits","categories/big-tits","categories/lesbian","categories/masturbation","categories/casting","categories/milf","categories/anal","categories/blowjob","search/creampie","categories/squirt","categories/threesome","categories/group-sex","categories/public","categories/interracial","categories/ebony")]
                sites[_pre].sort(key=lambda c: _pt_order.index(c[0]) if c[0] in _pt_order else 99)
            elif _pre in ("aijiao", "lesbian8", "wp", "hw", "ok", "xg", "hq", "nv", "sk", "kbj", "bjav", "her", "epm", "ypm"):  # 165s28:左边小窗按官网分类顺序
                sites[_pre].sort(key=lambda c: _cat_order.get(c[0], 999))
            else:
                _pink = ("asian", "japanese", "korean", "thai", "chinese", "filipina",
                         "vietnamese", "indonesian", "malaysian", "taiwan", "hong kong",
                         "pink", "puffy", "shaved", "petite", "beautiful", "glamour")
                sites[_pre].sort(key=lambda c: (1, 0 if any(k in c[1].lower() for k in _pink) else 1, c[1])
                                 if c[0] in self.OFFICIAL_NEW else (0, _type_rank(c), c[1]))
        site_order = ["aijiao", "teenxy", "lesbian8", "beeg", "porntrex", "xv", "ph",
                      "xnxx", "youporn", "xhamster", "txxx", "hclips", "upornia",
                      "hdzog", "pornzog", "redtube", "tube8", "thumbzilla",
                      "eporner", "pornone", "empflix", "sunporno", "hw",
                      "cb", "sc", "javtiful", "av123", "sexvid", "zbporn", "korean", "porndig",
                      "wp", "youjizz", "pornyteen", "best18", "ok", "xg", "hq", "nv", "sk", "kbj", "bjav", "her", "epm", "ypm"]  # 165s28:KBJ排最后
        order.sort(key=lambda pre: site_order.index(pre) if pre in site_order else 99)
        groups = [("nikia|recommend", "Nikia·推荐", None),
                  ("group|site:teenxy", sites["teenxy"][0][1].split("·")[0], sites["teenxy"]),
                  ("group|asian", "亚洲·分类", asian),
                  ("group|beauty", "颜值高·粉嫩身材好", beauty),
                  ("group|site:aijiao", sites["aijiao"][0][1].split("·")[0], sites["aijiao"])]
        _group_labels = {"pg": "固定18·PerfectGirls", "hw": "动漫·HentaiWorld", "wp": "WatchPorn"}
        for pre in order:
            if pre in ("teenxy", "aijiao"):
                continue
            label = _group_labels.get(pre) or sites[pre][0][1].split("·")[0]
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
        return  # 165s36:停后台预热12组,实测拖累全站海报滑动,进组现抓+预置首屏够用
        if Spider._bg_warm_on:
            return
        Spider._bg_warm_on = True
        def run():
            try:
                import threading as _t
                _t.Event().wait(6.0)
                tids = []
                for gid, _gname, cats in self._groups():
                    if gid in ("group|site:wp", "group|site:hw", "group|site:youjizz", "group|site:lesbian8", "group|site:pornyteen", "group|site:best18", "group|site:ok", "group|site:xg", "group|site:hq", "group|site:nv", "group|site:sk", "group|site:kbj", "group|site:bjav", "group|site:her", "group|site:epm", "group|site:ypm"):  # 165s35:Eporner按摩懒加载不进后台预热别抢前面海报 165s28:KBJ懒加载不进后台预热别拖累前面
                        continue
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
                        while time.time() < getattr(Spider, "_bg_pause_until", 0) or Spider._pic_running.get(0, 0) > 0:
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
                                self._pic_wait(_jobs, 5, direct=False)
                        except Exception:
                            pass
                        _t.Event().wait(0.15)
                tids = tids[:12]
                _ths = [_t.Thread(target=_warm_chunk, args=(tids[i::2],), daemon=True)
                        for i in range(2)]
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
                if getattr(Spider, "_home_later_on", False):
                    return {"list": self._preset_items(_items, limit=10, wait=1.8)}
                Spider._home_later_on = True
                def _later():
                    _t.Event().wait(2.5)
                    if time.time() < getattr(Spider, "_play_pause_until", 0):
                        _t.Event().wait(5)
                    try:
                        self._home_list()
                    except Exception:
                        pass
                    self._prefetch_top()
                self._preparse_first([{"vod_id": i[0]} for i in _items[:10]], delay=1.2)  # 165s38:首页海报等齐后预解析
                _t.Thread(target=_later, daemon=True).start()
            except Exception:
                pass
            return {"list": self._preset_items(_items, limit=10, wait=1.8)}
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
            return self._shrink_list(hit[1], prio=0, wait=2.6)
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
            if tid == "nikia|recommend" and len(r["list"]) < 40:
                Spider._cache[key] = (now - ttl + 60, r)
        else:
            Spider._cache[key] = (now - ttl + 8, r)
        return r
    def categoryContent(self, tid, pg, filter, extend):
        Spider._cur_tid = tid
        if str(pg) in ("1", "0", ""):
            Spider._fg_gen = getattr(Spider, "_fg_gen", 0) + 1  # 165s37:切站旧后台全作废,不堆积堵新站
            Spider._preparse_gen = getattr(Spider, "_preparse_gen", 0) + 1
            import threading as _awt
            _awt.Timer(0.6, self._ahead_warm, args=(tid,)).start()  # 165s37:当前页先行,0.6秒后提前热下2组
        if str(pg) in ("1", "0", ""):
            Spider._bg_pause_until = time.time() + 8  # 165s15:切换让路8秒,后台预取早恢复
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
                _try = cats[:2] if tid in ("group|site:cb", "group|site:sc", "group|site:wp", "group|site:hw", "group|site:nv", "group|site:sk", "group|site:kbj", "group|site:bjav", "group|site:her", "group|site:epm", "group|site:ypm") else cats[:4]  # 165s28:KBJ只试2类不叠超时
                if tid == "group|asian":
                    _try = [c for c in cats if c[0] == "teenxy|asian-porn"] + _try
                _pick = Spider._group_pick.get(tid)
                if _pick:
                    _try = [c for c in _try if c[0] == _pick] + [c for c in _try if c[0] != _pick]
                try:
                    _page = max(1, int(pg))
                except Exception:
                    _page = 1
                _deadline = time.time() + (4 if _page > 1 else 5)  # 165s9:切换骨架屏封顶5秒
                if tid == "group|site:nv" and _page == 1:  # 165s22:NuVid冷进预置首屏秒出,治真机没有影片
                    _nv_r = self._nv_preset_page()
                    if _nv_r:
                        return _nv_r
                if tid == "group|site:sk" and _page == 1:  # 165s24:SexKBJ冷进预置首屏秒出不空组
                    _sk_r = self._sk_preset_page()
                    if _sk_r:
                        return _sk_r
                if tid == "group|site:kbj" and _page == 1:  # 165s28:KBJ冷进预置首屏秒出不空组
                    _kbj_r = self._kbj_preset_page()
                    if _kbj_r:
                        return _kbj_r
                if tid == "group|site:bjav" and _page == 1:  # 165s33:TheBJAV冷进预置首屏秒出不空组
                    _bjav_r = self._bjav_preset_page()
                    if _bjav_r:
                        return _bjav_r
                if tid == "group|site:her" and _page == 1:  # 165s34:HereXXX冷进预置首屏秒出不空组懒加载不拖前面海报
                    _her_r = self._her_preset_page()
                    if _her_r:
                        return _her_r
                if tid == "group|site:epm" and _page == 1:  # 165s35:Eporner按摩冷进预置首屏秒出不空组懒加载不拖前面海报
                    _epm_r = self._epm_preset_page()
                    if _epm_r:
                        return _epm_r
                if tid == "group|site:ypm" and _page == 1:  # 165s35:Youporn按摩冷进预置首屏秒出不空组懒加载不拖前面海报
                    _ypm_r = self._ypm_preset_page()
                    if _ypm_r:
                        return _ypm_r
                if _page == 1:  # 165s37:CB/SC也用预置首屏秒出,直播现抓太慢骨架屏久等
                    _pitems = ((self._preset().get("groups") or {}).get(tid) or [])
                    if _pitems and not self._preset_dead(_pitems):  # 165s10:签名海报真死跳过预置走实时,治Tube8/Thumbzilla/RedTube黑框
                        _rtid = _pitems[0][4] if len(_pitems[0]) > 4 else (cats[0][0] if cats else tid)
                        Spider._group_pick[tid] = _rtid
                        _lst = self._preset_fill_porndig(self._preset_items(_pitems), _rtid)
                        if _lst:
                            self._seed_pool(_rtid, _pitems); self._align_pool(_rtid, _lst); self._warm_next(_rtid, 2); self._preparse_first(_lst, delay=1.2)  # 165s38:海报等齐后1.2秒预解析前4条,点开秒起播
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
                    if _page > 1 and time.time() - _try_t0 > 3:
                        break
                if _page == 1:  # 165s8:实时抓空回退预置,不空组(CB/SC/WP/HW)
                    _pitems = ((self._preset().get("groups") or {}).get(tid) or [])
                    if _pitems:
                        _lst = self._preset_items(_pitems)
                        if _lst:
                            return {"list": _lst, "page": 1, "pagecount": 999, "limit": 8, "total": 999999}
                return {"list": [], "page": _page,
                        "pagecount": max(1, _page - 1) if _page > 1 else 1,
                        "limit": 8, "total": 0}
        if tid == "nv|all" and str(pg) in ("1", "0", ""):  # 165s22:全部ALL冷进预置首屏
            _nv_r = self._nv_preset_page()
            if _nv_r:
                return _nv_r
        if tid == "sk|all" and str(pg) in ("1", "0", ""):  # 165s24:SexKBJ全部ALL冷进预置首屏
            _sk_r = self._sk_preset_page()
            if _sk_r:
                return _sk_r
        if tid == "kbj|all" and str(pg) in ("1", "0", ""):  # 165s28:KBJ全部ALL冷进预置首屏
            _kbj_r = self._kbj_preset_page()
            if _kbj_r:
                return _kbj_r
        if tid == "bjav|all" and str(pg) in ("1", "0", ""):  # 165s33:TheBJAV全部ALL冷进预置首屏
            _bjav_r = self._bjav_preset_page()
            if _bjav_r:
                return _bjav_r
        if tid == "her|all" and str(pg) in ("1", "0", ""):  # 165s34:HereXXX全部ALL冷进预置首屏
            _her_r = self._her_preset_page()
            if _her_r:
                return _her_r
        if tid == "epm|tag:asian-massage" and str(pg) in ("1", "0", ""):  # 165s35:亚洲按摩冷进预置首屏
            _epm_r = self._epm_preset_page()
            if _epm_r:
                return _epm_r
        if tid == "ypm|search:asian massage" and str(pg) in ("1", "0", ""):  # 165s35:Youporn亚洲按摩冷进预置首屏
            _ypm_r = self._ypm_preset_page()
            if _ypm_r:
                return _ypm_r
        try:
            if int(pg) == 1:
                for _gid, _items in (self._preset().get("groups") or {}).items():
                    if _items and len(_items[0]) > 4 and _items[0][4] == tid and not self._preset_dead(_items):  # 165s10
                        _lst = self._preset_fill_porndig(self._preset_items(_items), tid)
                        self._seed_pool(tid, _items); self._align_pool(tid, _lst); self._warm_next(tid, 2); self._preparse_first(_lst, delay=1.2)  # 165s38:海报等齐后1.2秒预解析前4条,点开秒起播
                        return {"list": _lst, "page": 1,
                                "pagecount": 999, "limit": 8, "total": 999999}
        except Exception:
            pass
        return self._category_page(tid, pg, filter, extend)
    def _category_page(self, tid, pg, filter, extend, _bg_warm=False):
        import threading as _th
        _tid = self._resolve_tid(tid, extend)
        _lock = Spider._pool_locks.get(_tid)
        if _lock is None:
            _lock = Spider._pool_locks[_tid] = _th.Lock()
        if _bg_warm and not _lock.acquire(blocking=False):
            return {"list": [], "page": pg, "pagecount": 999, "limit": 8, "total": 0}  # 165s9:后台预热不堵前台切换
        try:
            if not _bg_warm:
                _lock.acquire()
            return self._category_page_locked(_tid, pg, filter, extend, _bg_warm=_bg_warm)
        finally:
            _lock.release()
    def _category_page_locked(self, tid, pg, filter, extend, _bg_warm=False):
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
        _st = _pc.get(tid)
        if _st and _st[1] and time.time() - _st[0] < (120 if _live else 600):
            pool, seen, upstream, exhausted = _st[1], _st[2], _st[3], _st[4]
        else:
            pool, seen, upstream, exhausted = [], set(), 1, False
        def _short(v):
            return self._is_short(v, tid)
        _t_start = time.time()
        _empty_streak = 0
        _did_force = False
        while not exhausted and len(pool) <= start + PAGE and upstream <= (100000 if tid.startswith(("xg|", "bjav|", "her|", "epm|", "ypm|")) else 200 if tid.startswith("kbj|") else 80):  # 165s28:KBJ全部90页翻页到尾全抓,旧上限80会截尾丢资源
            r = self._cat_upstream(tid, upstream)
            lst = r.get("list") or []
            if not lst and not _did_force and time.time() - _t_start < 5\
                    and (not r.get("_end") or len(pool) <= start):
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
            if lst:
                upstream += 1
            if (r.get("_end") and (lst or len(pool) > start)) or (lst and pc < 999 and upstream - 1 >= pc):
                exhausted = True
                break
            if not lst:
                _empty_streak += 1
                if _empty_streak >= 3 or time.time() - _t_start > 6:
                    break
            elif _added == 0:
                _empty_streak += 1
                if _empty_streak >= 4:
                    break
            else:
                _empty_streak = 0
            if len(pool) > start + PAGE:
                break
            if time.time() - _t_start > 2.8 and len(pool) > start:
                break  # 165s36:有货先出页,上游慢站不串行抓满页堵滑动(实测单页10秒)
            if time.time() - _t_start > 5 and len(pool) > start:
                break
        if pool:
            if len(_pc) > 90:
                for _k in list(_pc)[:30]:
                    _pc.pop(_k, None)
            _pc[tid] = [time.time(), pool, seen, upstream, exhausted]
        pool = list(pool)
        if tid != "nikia|recommend" and any("preview_360p" in (v.get("vod_pic") or "") for v in pool):
            kept, deferred, big = [], [], 0
            for v in pool:
                if "preview_360p" in (v.get("vod_pic") or ""):
                    if big >= 1 and len(kept) % PAGE < PAGE - 1:
                        deferred.append(v)
                        continue
                    big += 1
                    if len(kept) % PAGE == PAGE - 1:
                        big = 0
                kept.append(v)
            pool = kept + deferred
        _is_l8 = tid.startswith("lesbian8|")
        _is_fast = tid.startswith(("hw|", "wp|", "pornyteen|", "ok|", "xg|", "hq|", "nv|", "sk|", "kbj|", "bjav|", "her|", "epm|", "ypm|"))  # 165s28:KBJ候选8张整页海报
        _cand_n = PAGE + 4  # 165s38:候选12张一波并行,先齐的8张整页出,慢图挪下页不丢
        _cand = pool[start:start + _cand_n]
        _cand_sub = self._shrink_list(_cand, prio=(1 if _bg_warm else 0), wait=(0 if _bg_warm else 1.8), target=PAGE)  # 165s37:等8张海报真齐再出页(齐了提前出,提前热命中0等待)
        _ready = [v for v in _cand_sub if self._pic_ready(v.get("vod_pic"))]
        _unready = [v for v in _cand_sub if not self._pic_ready(v.get("vod_pic"))]
        sub = (_ready + _unready)[:PAGE]
        _sel_ids = {v.get("vod_id") for v in sub}
        _deferred = [v for v in _cand if v.get("vod_id") not in _sel_ids]
        _deferred.sort(key=lambda v: 0 if v.get("vod_id") in {x.get("vod_id") for x in _unready} else 1)
        if _deferred or len(_ready) > PAGE:
            _by_id = {v.get("vod_id"): v for v in _cand}
            pool = pool[:start] + [_by_id[v.get("vod_id")] for v in sub if v.get("vod_id") in _by_id] + _deferred + pool[start + len(_cand):]
            if _pc.get(tid):
                _pc[tid][1] = pool
        if len(pool) > start + PAGE and len(Spider._pic_queue or []) < 6:
            self._shrink_list(pool[start + PAGE:start + PAGE * 2], prio=1)  # 165s36:下页海报只备8张且队列空才备,旧版备24张抢当前页
        if not exhausted and len(pool) - (start + PAGE) < PAGE * 8:
            self._bg_refresh("cat|%s|%s" % (tid, upstream), tid, upstream)
        pagecount = max(1, (len(pool) + PAGE - 1) // PAGE) if exhausted else (99999 if tid.startswith(("xg|", "bjav|", "her|", "epm|", "ypm|")) else 999)  # 165s16:XG超大分类尾部能翻到
        if not _bg_warm:
            self._preparse_first(sub, delay=1.2)  # 165s38:海报等齐后1.2秒预解析前4条,点开秒起播不抢海报
        if not _bg_warm and not exhausted:
            self._warm_next(tid, page + 1)
        if tid.startswith("bjav|") and page == 1:  # 165s33:TheBJAV真条目留底,官网偶发抓空回退不空组(不编造)
            _lg = getattr(Spider, "_bjav_last_good", None)
            if _lg is None:
                _lg = Spider._bjav_last_good = {}
            if sub:
                _lg[tid] = list(sub)
            elif _lg.get(tid):
                sub = list(_lg[tid])
        if tid.startswith("her|") and page == 1:  # 165s34:HereXXX真条目留底,官网偶发断连回退不空组
            _lg = getattr(Spider, "_her_last_good", None)
            if _lg is None:
                _lg = Spider._her_last_good = {}
            if sub:
                _lg[tid] = list(sub)
            elif _lg.get(tid):
                sub = list(_lg[tid])
        if tid.startswith("epm|") and page == 1:  # 165s35:Eporner按摩真条目留底,官网偶发抓空回退不空组
            _lg = getattr(Spider, "_epm_last_good", None)
            if _lg is None:
                _lg = Spider._epm_last_good = {}
            if sub:
                _lg[tid] = list(sub)
            elif _lg.get(tid):
                sub = list(_lg[tid])
        if tid.startswith("ypm|") and page == 1:  # 165s35:Youporn按摩真条目留底
            _lg = getattr(Spider, "_ypm_last_good", None)
            if _lg is None:
                _lg = Spider._ypm_last_good = {}
            if sub:
                _lg[tid] = list(sub)
            elif _lg.get(tid):
                sub = list(_lg[tid])
        if tid.startswith("kbj|") and page == 1:  # 165s28:KBJ真条目留底,官网偶发抓空回退不空组(不编造)
            _lg = getattr(Spider, "_kbj_last_good", None)
            if _lg is None:
                _lg = Spider._kbj_last_good = {}
            if sub:
                _lg[tid] = list(sub)
            elif _lg.get(tid):
                sub = list(_lg[tid])
        if tid.startswith("xg|") and page == 1:  # 165s16:真条目留底,网络抖/CF时回退不空组(不编造)
            _lg = getattr(Spider, "_xg_last_good", None)
            if _lg is None:
                _lg = Spider._xg_last_good = {}
            if sub:
                _lg[tid] = list(sub)
            elif _lg.get(tid):
                sub = list(_lg[tid])
        return {"list": sub, "page": page, "pagecount": pagecount,
                "limit": PAGE, "total": len(pool) if exhausted else (999999 if pool else 0)}
    _preparsed = set()
    _preparsed_at = {}
    _preparse_gen = 0
    _preparse_sem = None
    def _preparse_first(self, vids, delay=6.0):  # 165s37:预解析等6秒空闲,切站中不抢海报/起播
        targets = []
        now = time.time()
        for v in (vids or [])[:4]:  # 165s37:海报整页齐后预解析前4条,起播命中率高,单路不抢播放
            vid = v.get("vod_id") or ""
            if not vid or vid.startswith(("cb|", "sc|")):
                continue
            age = now - Spider._preparsed_at.get(vid, 0)
            if age < 300:
                continue
            targets.append((vid, False))  # 165s15:不在排队时标记,被新页取消不误判已预解析300秒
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
                    return
                _waited = 0.0
                while _waited < 2.0 and time.time() < getattr(Spider, "_play_pause_until", 0):  # 165s37:只避播放,海报队列不再误杀预解析
                    _t.Event().wait(0.25); _waited += 0.25
                if gen != Spider._preparse_gen or _waited >= 2.0:
                    return  # 165s36:前台忙/播放中直接放弃本轮预解析,不排队抢带宽
                from concurrent.futures import ThreadPoolExecutor as _TPE
                def _claim(vf):
                    if gen != Spider._preparse_gen:
                        return
                    if time.time() - Spider._preparsed_at.get(vf[0], 0) < 300:
                        return
                    Spider._preparsed_at[vf[0]] = time.time(); Spider._preparsed.add(vf[0])
                    self.detailContent([vf[0]], _force_play=vf[1], _bg=True)
                _l8 = [vf for vf in targets if "lesbian8.com" in vf[0]]
                _oth = [vf for vf in targets if "lesbian8.com" not in vf[0]]
                if _oth:
                    _ex = _TPE(max_workers=2)  # 165s38:预解析2路竞速抽链,海报已等齐不抢海报
                    list(_ex.map(_claim, _oth))
                    _ex.shutdown(wait=False)
                for vf in _l8:
                    if gen != Spider._preparse_gen:
                        break
                    _claim(vf)
            except Exception:
                pass
        try:
            import threading
            threading.Thread(target=run, daemon=True).start()
        except Exception:
            pass
    def _preparse_lines(self, res, force=False, only_first=False):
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
                        _t2.Event().wait(2.0 + 0.5 * i)
                        if time.time() < getattr(Spider, "_play_pause_until", 0):
                            return  # 165s9:点播后非首线预解析让路
                    with Spider._preparse_sem:
                        _f, _r = part.split("$", 1)
                        self.playerContent(flags[i] if i < len(flags) else flags[0], _r, [],
                                           _force=force, _bg=True)
                except Exception:
                    pass
            for i, part in enumerate(parts[:1] if only_first else parts):
                threading.Thread(target=_one, args=(i, part), daemon=True).start()
        except Exception:
            pass
    def _bg_refresh(self, key, tid, upstream):
        _gen = getattr(Spider, '_fg_gen', 0)  # 165s37:切站作废旧刷新
        if getattr(Spider, "_refreshing", None) is None:
            Spider._refreshing = set()
        if key in Spider._refreshing or len(Spider._refreshing) >= 1:  # 165s36:后台刷新只跑1个
            return
        Spider._refreshing.add(key)
        def run():
            try:
                import threading as _t
                _t.Event().wait(8)  # 165s37:后台刷新等8秒空闲
                if getattr(Spider, "_fg_gen", 0) != _gen:
                    return
                while time.time() < getattr(Spider, "_play_pause_until", 0):
                    _t.Event().wait(0.5)
                r = self._category_once(tid, upstream)
                if r.get("list"):
                    self._cache_put(key, r)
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
        if (("masturbation" in tid and site != "pornyteen"
             and "categories/" not in tid and "categories/" not in (path or "")
             and not tid.startswith(("porntrex|", "sexvid|", "porndig|", "zbporn|", "lesbian8|", "best18|", "mama|", "7mm|")))
            or tid == "teenxy|fingering"):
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
        _hit = Spider._cache.get("aijiao_id|" + slug)  # 165s37:slug->id缓存,embed慢抓只一次
        _vid = _hit[1] if _hit else ""
        mm = None
        if not _vid:
            text = self._fetch("https://aijiaox.com/embed/%s/" % slug,
                               "https://aijiaox.com/", timeout=3.5, minlen=500)
            mm = re.search(r'data-video_id="(\d+)"', text or "")
            if not mm:
                text = self._fetch(page, "https://aijiaox.com/", timeout=3.5, minlen=5000)
                mm = re.search(r'data-video_id="(\d+)"', text or "")
            if not mm:
                return ""
            _vid = mm.group(1)
            self._cache_put("aijiao_id|" + slug, _vid)
        def _post():
            sess = self._session(new=True)
            r = sess.post("https://aijiaox.com/videos/%s/playback" % _vid,
                          headers={"User-Agent": self.UA, "Referer": page,
                                   "Content-Type": "application/json",
                                   "Accept": "application/json",
                                   "Origin": "https://aijiaox.com"},
                          data="{}", timeout=(1.5, 3))
            data = (r.json() or {}).get("data") or {}
            return (data.get("streams") or {}).get("main") or ""
        try:
            from concurrent.futures import ThreadPoolExecutor, as_completed
            ex = ThreadPoolExecutor(max_workers=3)
            futs = [ex.submit(_post) for _ in range(3)]
            try:
                for f in as_completed(futs, timeout=2.8):  # 165s15:竞速不等满,兜底早开始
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
                ] + [(lambda st=st: _light_tube(st, 1, "Nikia"))
                     for st in ("eporner", "pornone", "xhamster", "empflix", "hdzog")] + [
                    lambda: _light_tube("xhamster", 2, "Nikia"),
                ] + [(lambda h=h, l=l: self._txxx_list(1, key="Nikia", host=h, label=l))
                     for h, l in (("txxx.com", "TXXX"), ("hclips.com", "HClips"),
                                  ("upornia.com", "Upornia"), ("hdzog.com", "HDZog"))] + [
                    lambda: self._txxx_list(2, key="Nikia", host="upornia.com", label="Upornia"),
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
                _parts = {}
                for _pass in range(2):
                    _todo = [(i, j) for i, j in enumerate(jobs) if not _parts.get(i)]
                    if not _todo:
                        break
                    try:
                        from concurrent.futures import ThreadPoolExecutor, as_completed
                        ex = ThreadPoolExecutor(max_workers=6)  # 165s36:Nikia聚合6路封顶
                        fut_map = {ex.submit(j): i for i, j in _todo}
                        try:
                            for f in as_completed(fut_map, timeout=3.5):  # 165s36:旧版等满10秒x2轮翻页必卡,货够早出
                                try:
                                    _parts[fut_map[f]] = f.result() or []
                                except Exception:
                                    pass
                                if sum(len(x) for x in _parts.values()) >= 80:
                                    break
                        except Exception:
                            pass
                        ex.shutdown(wait=False, cancel_futures=True)
                    except Exception:
                        pass
                    if sum(len(x) for x in _parts.values()) >= 40:  # 165s36:够翻5页不再第二轮全抓
                        break
                pool = [v for i in range(len(jobs)) for v in _parts.get(i, [])]
                pool = getattr(Spider, "_nikia_last_good", []) + pool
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
                if len(vids) >= 50:
                    Spider._nikia_last_good = vids
                _end = True
            elif site == "xv":
                if path.startswith("c/"):
                    url = "https://www.xvideos.com/" + path + ("/%d" % (page - 1) if page > 1 else "")
                    vids = self._parse_xv(self._fetch_race(url, "https://www.xvideos.com/", marker="thumb-block"),
                                          "https://www.xvideos.com", "XVideos")
                elif path == "home":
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
                elif path.startswith("cat:"):
                    url = "https://www.pornhub.com/video?c=%s&page=%d" % (path[4:], page)
                else:
                    url = "https://www.pornhub.com/video?o=mv&page=%d" % page
                vids = self._parse_ph(self._fetch_race(url, "https://www.pornhub.com/", marker="pcVideoListItem", ua=self.DUA))
            elif site in ("txxx", "hclips", "upornia", "hdzog"):
                hosts = {"txxx": ("txxx.com", "TXXX"), "hclips": ("hclips.com", "HClips"),
                         "upornia": ("upornia.com", "Upornia"), "hdzog": ("hdzog.com", "HDZog")}
                h, label = hosts[site]
                if path.startswith("cat:"):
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
                    _have = {v["vod_id"] for v in vids}
                    _txt = self._fetch_race("https://www.eporner.com/search/modelmedia/1/",
                                            "https://www.eporner.com/", marker='mbimg', minlen=3000)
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
                    _have = {v["vod_id"] for v in vids}
                    for _sp in ("videos/s=javhd", "videos/s=japanese"):
                        for v in self._porndig_list(1, _sp):
                            if v["vod_id"] not in _have:
                                _have.add(v["vod_id"]); vids.append(v)
                if tid == "porndig|studios/42/javhd.html" and page > 1:
                    _end = True
            elif site == "wp":
                vids = self._wp_list(page, path)
            elif site == "hw":
                vids = self._hw_list(page, path)
            elif site == "youjizz":
                vids = self._youjizz_list(page, path)
            elif site == "lesbian8":
                vids = self._lesbian8_list(page, path)
            elif site == "pornyteen":
                vids = self._pornyteen_list(page, path)
            elif site == "best18":
                vids = self._best18_list(page, path)
            elif site == "ok":
                vids = self._ok_list(page, path)
            elif site == "xg":
                vids = self._xg_list(page, path)
            elif site == "hq":
                vids = self._hq_list(page, path)
            elif site == "nv":
                vids = self._nv_list(page, path)
            elif site == "sk":
                vids = self._sk_list(page, path)
            elif site == "kbj":
                vids = self._kbj_list(page, path)
            elif site == "bjav":
                vids = self._bjav_list(page, path)
            elif site == "her":
                vids = self._her_list(page, path)
            elif site == "epm":
                vids = self._epm_list(page, path)
            elif site == "ypm":
                vids = self._ypm_list(page, path)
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
        if site in ("korean", "pornyteen", "best18", "hw", "wp", "xg", "kbj", "bjav", "her") and page > 1 and not vids:  # 165s28:KBJ翻到尾干净结束不空转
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
        if p.startswith("cb|"):
            return [("720P有才真", "720"), ("1080P有才真", "1080"), ("540P省流", "540")]
        if p.startswith("sc|"):
            return [("720P有才真", "720"), ("1080P有才真", "1080"), ("480P", "480")]
        if "sunporno.com" in p:
            return [("480P有才真", "480")]
        if any(h in p for h in ("xvideos.com", "xnxx.com")):
            return [("480P", "480"), ("360P省流", "360")]
        if any(h in p for h in ("txxx.com", "hclips.com", "upornia.com", "hdzog.com", "pornzog.com")):
            return [("正片单档", "720")]
        if "aijiaox.com" in p:
            return [("正片单档", "720")]
        if "teenxy.com" in p:
            return [("正片单档", "720")]
        if "lesbian8.com" in p:
            return [("正片单档", "720")]
        if "javtiful.com" in p or "123av.com" in p:
            return [("720P", "720")]
        if "sexvid.xxx" in p:
            return [("720P", "720"), ("480P", "480")]
        if "zbporn.com" in p:
            return [("原画单档", "720")]
        if "koreanpornmovie.com" in p:
            return [("正片单档", "720")]
        if "watchporn.to" in p:
            return [("720P", "720"), ("1080P有才真", "1080")]
        if "pornyteen.com" in p:
            return [("正片单档", "720")]
        if "ok.xxx" in p:
            return [("720P", "720"), ("480P", "480")]
        if "xgroovy.com" in p:
            return [("720P", "720"), ("1080P有才真", "1080"), ("480P", "480")]
        if "hqporner.com" in p:  # 165s19:官网1080/720/360三档无480,默认720
            return [("720P", "720"), ("1080P有才真", "1080"), ("360P省流", "360")]
        if "nuvid.com" in p:  # 165s37:首条官网只有lq档,1080/4K有才真不虚标,默认480省流能播
            return [("480P省流", "480"), ("1080P有才真", "1080"), ("4K有才真", "2160")]
        if "kissjav.li" in p:  # 165s34:探流实锤单档mp4(KoreanBJ1280x720/KoreanPorn720x1280竖屏,br码率参数),无多档不虚标,流畅线默认同链Range拖动
            return [("流畅线单档", "720"), ("原画线单档", "1080")]
        if "thebjav.com" in p:  # 165s33:新片探流实锤单档1920x1080x60约9.2Mbps无低档,老片Streamtape单档,流畅线默认本地代理并行预取+原画线直连,同画质不虚标
            return [("流畅线单档", "720"), ("原画线单档", "1080")]
        if "kbj.mobi" in p:  # 165s28:探流实锤单档1920x1080x60约8.3Mbps无720低档,流畅线默认本地代理并行预取+原画线直连,同画质不虚标
            return [("流畅线1080P60单档", "720"), ("原画线1080P60", "1080")]
        if "sexkbj.com" in p:  # 165s25:实测官网两路均单档原画(VidHide单variant 0.4-21Mbps/Streamtape单mp4)无真720档,旧720线假档改流畅线默认(竞速直达分片列表)+原画线,同画质不虚标
            return [("流畅线", "720"), ("原画线", "1080")]
        if "best18porn.com" in p:
            return [("高清单档", "720")]
        if "youjizz.com" in p:
            return [("720P", "720"), ("360P省流", "360")]
        if "porndig.com" in p:
            return [("720P", "720"), ("1080P有才真", "1080"), ("540P省流", "540")]
        if "eporner.com" in p:  # 165s35:画质和官方对齐,官网sources真档240/360/480/720/1080有哪档给哪档探流验真(1080=1920x1080约4Mbps/720=1280x720),默认1080有才真无则自动降到官网最高真档不虚标不降档
            return [("1080P有才真", "1080"), ("720P", "720"), ("480P", "480"), ("360P省流", "360")]
        if "porntrex.com" in p:
            return [("720P", "720"), ("1080P有才真", "1080")]
        if "pornone.com" in p:
            return [("官网高清档", "720"), ("官网超清档有才真", "1080")]
        if "empflix.com" in p:
            return [("720P有才真", "720"), ("1080P有才真", "1080"), ("480P有才真", "480")]
        if "xhamster.com" in p:
            return [("720P有才真", "720"), ("1080P有才真", "1080"), ("480P", "480")]
        if "youporn.com" in p:  # 165s35:画质和官方对齐,官网HLS真档480/720/1080有哪档给哪档探流1920x1080实锤,无1080自动降官网最高真档不虚标,默认1080起播快
            return [("1080P有才真", "1080"), ("720P", "720"), ("480P", "480")]
        if any(h in p for h in ("pornhub.com", "redtube.com", "tube8.com",
                                "thumbzilla.com")):
            return [("720P", "720"), ("1080P有才真", "1080"), ("480P", "480")]
        if p.startswith("beeg|"):
            return [("720P", "720"), ("1080P有才真", "1080"), ("480P", "480")]
        if "hentaiworld.tv" in p:
            return [("720P", "720"), ("1080P有才真", "1080"), ("480P", "480")]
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
        if isinstance(page, str) and any(ord(c) > 127 for c in page):
            page = quote(page, safe=":/?&=%|")  # 165s37:韩文URL编码,Referer头不炸
        if "hentaimama.io/tvshows/" in page:
            return self._mama_detail(page, _force_play, _bg)
        if not _bg:
            self._fg_priority(pause=6)  # 165s15:详情只让路6秒,回列表下页海报不被冻15秒
        _dk = "detail|" + str(page)
        _hit = Spider._cache.get(_dk)
        if _hit and time.time() - _hit[0] < 1200:
            if not str(page).startswith(("cb|", "sc|")):
                self._preparse_lines(_hit[1], force=_force_play, only_first=True)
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
                       ("hentaiworld.tv", "HentaiWorld"), ("txxx.com", "TXXX"),
                       ("hclips.com", "HClips"), ("upornia.com", "Upornia"),
                       ("hdzog.com", "HDZog"), ("javtiful.com", "Javtiful"),
                       ("123av.com", "123AV"), ("sexvid.xxx", "Sexvid"),
                       ("zbporn.com", "ZBPorn"), ("koreanpornmovie.com", "韩国粉嫩"),
                       ("porndig.com", "PornDig"), ("watchporn.to", "WatchPorn"),
                       ("youjizz.com", "YouJizz"), ("pornyteen.com", "PornyTeen"),
                       ("best18porn.com", "Best18Porn"), ("ok.xxx", "OK.xxx"),
                       ("xgroovy.com", "XGroovy"), ("hqporner.com", "HQPorner"), ("nuvid.com", "NuVid"), ("sexkbj.com", "SexKBJ"), ("kbj.mobi", "KBJ"), ("thebjav.com", "TheBJAV"), ("kissjav.li", "HereXXX")):  # 165s28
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
            "vod_content": "画质线路：" + _line_names + "（默认第一条，点上方线路切换画质；官网有哪档给哪档，不虚标）",
            "vod_play_from": "$$$".join(n for n, _q in lines),
            "vod_play_url": "$$$".join("%s$%s|%s" % (n, page, q) for n, q in lines),
        }]}
        self._cache_put(_dk, _res)
        if not str(page).startswith(("cb|", "sc|")):
            self._preparse_lines(_res, force=_force_play, only_first=True)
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
        if ekey == key:  # 165s18:中文长词含关键词也映射(按摩院里->massage),不拿中文搜英文站等满超时0条
            for _cn, _en in (("按摩", "massage"), ("麻豆", "madou"), ("国产", "chinese"), ("中文", "chinese"),
                             ("熟女", "milf"), ("巨乳", "big tits"), ("女同", "lesbian"), ("自慰", "masturbation"),
                             ("丝袜", "stockings"), ("孕妇", "pregnant"), ("亚洲", "asian"), ("日本", "japanese"),
                             ("韩国", "korean"), ("泰国", "thai"), ("中国", "chinese"), ("俄罗斯", "russian")):
                if _cn in key:
                    ekey = _en; break
        _hit1 = Spider._cache.get("search|%s" % key.lower())  # 165s18:同词再搜秒回缓存不重等
        if _hit1 and time.time() - _hit1[0] < 300 and _hit1[1]:
            _all = _hit1[1]
            return {"list": _all[:10], "page": 1, "pagecount": max(1, (len(_all) + 9) // 10),
                    "limit": 10, "total": len(_all)}
        _aijiao_map = {"麻豆": "madouchuanmei", "麻豆传媒": "madouchuanmei",
                       "天美": "tianmeichuanmei", "糖心": "tangxin", "糖心Vlog": "tangxin",
                       "饼干姐姐": "bingganjiejie", "玩偶姐姐": "hongkongdoll",
                       "中国": "tag:中国", "亚洲": "tag:亚洲"}
        _aijiao_map.update({"asian": "tag:亚洲", "japanese": "tag:日本", "korean": "tag:韩国",
                            "chinese": "tag:中国", "thai": "tag:泰国", "milf": "tag:熟女",
                            "lesbian": "tag:女同", "masturbation": "tag:自慰", "massage": "tag:按摩",
                            "pregnant": "tag:孕妇", "stockings": "tag:丝袜", "shemale": "tag:人妖",
                            "couple": "tag:双人", "ebony": "tag:黑人", "russian": "tag:俄罗斯"})
        aijiao_path = _aijiao_map.get(key) or _aijiao_map.get(ekey, "tag:" + key)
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
            lambda: self._aijiao_list(1, aijiao_path) or self._aijiao_list(1, "tag:" + key),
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
            lambda: self._xg_search(ekey),  # 165s16:XG补进全局搜索,排前排进首波并发
            lambda: self._ok_list(1, "search/" + re.sub(r"\s+", "-", ekey.lower())),  # 165s18:OK.xxx补进全局搜索
            lambda: self._hq_search(ekey),  # 165s19:HQPorner进全局搜索
            lambda: self._nv_search(ekey),  # 165s21:NuVid进全局搜索
            lambda: self._sk_search(ekey),  # 165s24:SexKBJ进全局搜索
            lambda: self._zbporn_list(1, "search/" + quote(ekey)),
            lambda: self._korean_search(ekey),
            lambda: self._porndig_list(1, "videos/s=" + quote(ekey)),
            lambda: self._youjizz_list(1, "search/" + quote(ekey)),
            lambda: self._wp_search(ekey),
            lambda: self._lesbian8_search(ekey),
            lambda: self._pornyteen_search(ekey),
            lambda: self._best18_search(ekey),
            lambda: self._hw_search(ekey),
            lambda: job_tube("eporner"),
        ] + [(lambda s=site: job_tube(s)) for site in self.TUBE if site != "eporner"]\
            + [(lambda h=h, l=l: job_txxx(h, l))
               for h, l in (("txxx.com", "TXXX"), ("hclips.com", "HClips"),
                            ("upornia.com", "Upornia"), ("hdzog.com", "HDZog"))]
        _kbj_res, _bjav_res, _her_res, _epm_res, _ypm_res = [], [], [], [], []  # 165s35:Eporner/Youporn按摩进全局搜索
        try:  # 165s33:KBJ/TheBJAV两站并行单路抓进全局搜索,并发池里被挤超时搜不到,两站串行又拖慢全局
            import threading as _st
            def _s_kbj():
                try:
                    _kbj_res.extend(self._kbj_search(ekey) or [])
                except Exception:
                    pass
            def _s_bjav():
                try:
                    _bjav_res.extend(self._bjav_search(ekey) or [])
                except Exception:
                    pass
            def _s_her():
                try:
                    _her_res.extend(self._her_search(ekey) or [])
                except Exception:
                    pass
            def _s_epm():
                try:
                    _epm_res.extend(self._epm_search(ekey) or [])
                except Exception:
                    pass
            def _s_ypm():
                try:
                    _ypm_res.extend(self._ypm_search(ekey) or [])
                except Exception:
                    pass
            _ths = [_st.Thread(target=_s_kbj, daemon=True), _st.Thread(target=_s_bjav, daemon=True), _st.Thread(target=_s_her, daemon=True), _st.Thread(target=_s_epm, daemon=True), _st.Thread(target=_s_ypm, daemon=True)]
            for _t in _ths:
                _t.start()
            for _t in _ths:
                _t.join(4)
        except Exception:
            pass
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
            ex = ThreadPoolExecutor(max_workers=8)  # 165s36:全局搜索8路封顶不打爆手机连接
            fut_map = {ex.submit(j): i for i, j in enumerate(jobs)}
            _done, _t0 = 0, time.time()
            try:
                for f in as_completed(fut_map, timeout=5):  # 165s18:搜索硬等6->5秒
                    try:
                        results[fut_map[f]] = (f.result() or [])[:12]
                    except Exception:
                        results[fut_map[f]] = []
                    _done += 1
                    _el = time.time() - _t0
                    if _done >= 30 and _el >= 3.5:
                        break
                    if _done >= 18 and _el >= 2.8 and sum(len(x) for x in results) >= 24:  # 165s18:货够早出不陪慢站等满
                        break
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
                        for i in _retry_idx[:8]:  # 165s18:后台重试封顶8站不抢播放/海报带宽
                            if time.time() < getattr(Spider, "_play_pause_until", 0):
                                break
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
        vids = _merge_search(results + [_kbj_res, _bjav_res, _her_res, _epm_res, _ypm_res])
        _cand = self._shrink_list(vids[:14], prio=0, wait=1.6, target=10)  # 165s18:等齐10张就出,旧等20张必等满2.2秒
        _rdy = [v for v in _cand if self._pic_ready(v.get("vod_pic"))]
        _unr = [v for v in _cand if not self._pic_ready(v.get("vod_pic"))]
        vids = (_rdy + _unr)[:10] + [v for v in self._shrink_list(vids[14:], prio=1)]  # 165s18
        self._cache_put("search|%s" % key.lower(), vids)
        self._preparse_first(vids[:8], delay=0.6)  # 165s15
        return {"list": vids[:10], "page": 1,
                "pagecount": max(1, (len(vids) + 9) // 10),
                "limit": 10, "total": len(vids)}
    def _direct_url(self, page_url, quality="720"):
        if self.isVideoFormat(page_url):
            return page_url
        _cached_page = Spider._cache.get("fetch|" + page_url)
        if _cached_page and _cached_page[1] and len(_cached_page[1]) >= 2000:
            text = _cached_page[1]
        else:
            text = self._fetch_race(page_url, page_url, minlen=2000, n=2, timeout=3)  # 165s18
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
                            u = re.sub(r"(?:\.\d+b)?\.av1\.", ".h264.", u, flags=re.I)
                            variants.append((height, urljoin(master_url, u)))
                        break
        if not variants:
            return master_url
        try:
            want = int(quality)
        except Exception:
            want = 720
        exact = [u for h, u in variants if abs(h - want) <= 16]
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
    _play_lock_at = {}
    _play_cache = {}
    def playerContent(self, flag, id, vipFlags, _force=False, _bg=False):
        _pt0 = time.time()
        import threading as _pth
        if getattr(Spider, "_tls", None) is None:
            Spider._tls = _pth.local()
        Spider._tls.bg_resolve = bool(_bg)  # 165s36:后台预解析只拿链不预取分片,真播放才预取
        if not _bg:
            Spider._preparse_gen = getattr(Spider, "_preparse_gen", 0) + 1  # 165s36:点播取消全部预解析让带宽给起播
            try:
                _cond = self._pic_dispatcher()
                with _cond:
                    _stale = [q[2] for q in Spider._pic_queue if q[0] > 0]
                    Spider._pic_queue = [q for q in Spider._pic_queue if q[0] == 0]
                    import heapq as _hq2; _hq2.heapify(Spider._pic_queue)
                    for _d in _stale:
                        Spider._pic_queued.pop(_d, None)
                    _cond.notify_all()
            except Exception:
                pass
        _pk = "play|%s|%s" % (flag, id)
        live = str(id).startswith(("cb|", "sc|"))
        if not _bg:
            self._fg_priority(pause=40 if ("sexkbj.com" in str(id) or "kbj.mobi" in str(id) or "thebjav.com" in str(id) or "kissjav.li" in str(id) or "eporner.com" in str(id) or "youporn.com" in str(id)) else 10)  # 165s28:KBJ高码率起播让路40秒保首缓冲不抢带宽
        _own_lock = None
        if not live:
            _hit = Spider._play_cache.get(_pk)
            _pttl = 180 if ("porndoe.com" in str(id) or "sexkbj.com" in str(id)) else 600  # 165s25:SexKBJ镜像/令牌3分钟过期换新节点防卡死旧节点
            if _hit and time.time() - _hit[0] < _pttl and not _force:
                return _hit[1]
            _ev = Spider._play_locks.get(_pk)
            if _ev is not None and not _force:
                _age = time.time() - Spider._play_lock_at.get(_pk, _pt0)
                _ev.wait(max(0.2, 3.0 - _age))  # 165s15:预解析超3秒不等死,自己解析抢起播
                _hit = Spider._play_cache.get(_pk)
                if _hit and time.time() - _hit[0] < _pttl:
                    return _hit[1]
            if Spider._play_locks.get(_pk) is None:
                import threading
                _own_lock = threading.Event()
                Spider._play_locks[_pk] = _own_lock; Spider._play_lock_at[_pk] = time.time()
        try:
            if _bg:
                _res = self._player_once(flag, id, vipFlags)  # 165s37:直播也走11秒封顶
            else:  # 165s8:起播总封顶12秒,超时交parse=1原页给壳子嗅探,不转圈9-26秒
                from concurrent.futures import ThreadPoolExecutor as _TPE, TimeoutError as _TE
                _ex = _TPE(max_workers=1); _fut = _ex.submit(self._player_once, flag, id, vipFlags)
                try:
                    _res = _fut.result(timeout=max(2.0, (42 if "thebjav.com" in str(id) else 11) - (time.time() - _pt0)))  # 165s33:TheBJAV抽链beat站方延迟6-12秒,冷点播封顶放宽22秒真链优先,预解析命中则秒开  # 165s18:8秒封顶交嗅探=播放不了,放宽11秒真链优先
                except Exception:
                    _pg = str(id or "").rsplit("|", 1)[0]
                    _res = {"parse": 1, "jx": 0, "playUrl": "", "url": _pg if _pg.startswith("http") else "",
                            "header": {"User-Agent": self.UA, "Referer": _pg if _pg.startswith("http") else self.HOST + "/"}}
                _ex.shutdown(wait=False, cancel_futures=True)
        finally:
            if _own_lock is not None:
                Spider._play_locks.pop(_pk, None); Spider._play_lock_at.pop(_pk, None)
                _own_lock.set()
        if _res.get("url") and not live and _res.get("parse") != 1:
            if len(Spider._play_cache) > 300:
                for _k in list(Spider._play_cache)[:80]:
                    Spider._play_cache.pop(_k, None)
            Spider._play_cache[_pk] = (time.time(), _res)
        return _res
    def _player_once(self, flag, id, vipFlags):
        page = id or self.HOST
        if isinstance(page, str) and any(ord(c) > 127 for c in page):
            page = quote(page, safe=":/?&=%|")  # 165s37:韩文URL编码
        quality = "720"
        if "|" in page and not page.startswith(("beeg|", "cb|", "sc|")):
            page, quality = page.rsplit("|", 1)
        elif page.startswith(("beeg|", "cb|", "sc|")) and page.count("|") >= 2:
            page, quality = page.rsplit("|", 1)
        if quality not in ("2160", "1080", "720", "540", "480", "360"):
            quality = "720"
        headers = {"User-Agent": self.UA, "Referer": page if page.startswith("http") else self.HOST + "/"}
        def ok(url, hdr=None, fmt=None, _variant=False):
            if url and not _variant and (".m3u8" in url or "master.txt" in url or "_TPL_" in url or "media=hls" in url) and not page.startswith(("cb|", "sc|")):  # 165s15:已选真档variant不再多抓一跳
                try:
                    _mk = "master|" + url
                    _hit = Spider._cache.get(_mk)
                    if _hit and time.time() - _hit[0] < 600:
                        _mt = _hit[1]
                    else:
                        _ref = (hdr or {}).get("Referer") or (page if page.startswith("http") else ("https://beeg.com/" if page.startswith("beeg|") else self.HOST + "/"))
                        _mt = self._fetch(url, _ref, ua=(hdr or {}).get("User-Agent") or self.DUA, tries=1, timeout=1.0) or ""  # 165s15
                        if "#EXTM3U" in _mt:
                            self._cache_put(_mk, _mt)
                    if "#EXT-X-STREAM-INF" in _mt:
                        url = self._pick_variant(url, _mt, quality)
                except Exception:
                    pass
            _r = {"parse": 0, "jx": 0, "playUrl": "", "url": url, "header": hdr or headers}
            if fmt:
                _r["format"] = fmt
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
            elif "hentaiworld.tv" in page:
                u = self._hw_play(page, quality)
                if u:
                    return ok(u, {"User-Agent": self.DUA, "Referer": "https://hentaiworld.tv/"},
                              fmt="video/mp4" if quality == "1080" else None)
            elif "lesbian8.com" in page:
                u = self._lesbian8_play(page, quality)
                if u:
                    return ok(u, {"User-Agent": self.UA, "Referer": page}, fmt="video/mp4")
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
                    return ok(u, {"User-Agent": self.DUA, "Referer": "https://javtiful.com/"}, fmt="video/mp4")  # 165s11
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
            elif "watchporn.to" in page:
                u = self._wp_play(page, quality)
                if u:
                    return ok(u, {"User-Agent": self.DUA, "Referer": page}, fmt="video/mp4")
            elif "youjizz.com" in page:
                u = self._youjizz_play(page, quality)
                if u:
                    return ok(u, {"User-Agent": self.UA})
            elif "pornyteen.com" in page:
                u = self._pornyteen_play(page, quality)
                if u:
                    _ref = "https://www.eporner.com/" if "eporner" in u else page
                    return ok(u, {"User-Agent": self.DUA, "Referer": _ref}, fmt="video/mp4")
            elif "best18porn.com" in page:
                u = self._best18_play(page, quality)
                if u:
                    return ok(u, {"User-Agent": self.DUA, "Referer": page}, fmt="video/mp4")
            elif "teenxy.com" in page:
                u = self._teenxy_play(page, quality)
                if u:
                    return ok(u)
            elif "ok.xxx" in page:
                u = self._ok_play(page, quality)
                if u:
                    return ok(u, {"User-Agent": self.DUA, "Referer": page}, fmt="application/x-mpegURL", _variant=True)  # 165s15:OK已按RESOLUTION选真档
            elif "xgroovy.com" in page:
                u = self._xg_play(page, quality)
                if u:
                    return ok(u, {"User-Agent": self.XG_UA, "Referer": page}, fmt="video/mp4")
            elif "hqporner.com" in page:
                u = self._hq_play(page, quality)
                if u:
                    return ok(u, {"User-Agent": self.DUA, "Referer": "https://hqporner.com/"}, fmt="video/mp4")
            elif "nuvid.com" in page:
                u = self._nv_play(page, quality)
                if u:
                    return ok(u, {"User-Agent": self.DUA, "Referer": page}, fmt="video/mp4")
            elif "sexkbj.com" in page:  # 165s24:必须能播放,VidHide HLS/Streamtape真token同机抽放,抽不到交嗅探
                u = self._sk_play(page, quality)
                if u:
                    return ok(u, {"User-Agent": self.DUA, "Referer": "https://streamtape.com/" if any(k in u for k in ("streamtape", "strtape", "tapecontent", "get_video")) else "https://sexkbj.top/"},  # 165s25:VidHide镜像域名轮换,旧代码多数镜像错给streamtape Referer
                              fmt="application/x-mpegURL" if (".m3u8" in u or ".txt" in u or "type=sk" in u) else "video/mp4",
                              _variant=("sexkbj.top/stream/" in u or "index-v1" in u))  # 165s25:hls4 master原样交壳子不转死variant,流畅线已直达分片列表
            elif "kbj.mobi" in page:  # 165s28:必须能播放,stream1s/stream2s双服竞速抽m3u8,抽不到交嗅探
                u = self._kbj_play(page, quality)
                if u:
                    return ok(u, {"User-Agent": self.DUA, "Referer": "https://stream1s.xyz/"},
                              fmt="application/x-mpegURL", _variant=True)
            elif "thebjav.com" in page:  # 165s33:必须能播放,新片embedorigin beat+签名抽HLS/老片Streamtape,抽不到交嗅探,广告iframe全绕开
                u = self._bjav_play(page, quality)
                if u:
                    return ok(u, {"User-Agent": self.DUA, "Referer": "https://embedorigin.cc/"},
                              fmt="application/x-mpegURL" if (".m3u8" in u or "type=bjav" in u) else "video/mp4",
                              _variant=True)  # 165s33:master音视频分轨原样交壳子/代理,不转variant丢音频
            elif "youporn.com" in page:  # 165s35:必须能播放,watch+embed竞速抽HLS真档起播快
                u = self._yp_play(page, quality)
                if u:
                    return ok(u, {"User-Agent": self.UA, "Referer": "https://www.youporn.com/"}, fmt="application/x-mpegURL", _variant=True)
            elif "kissjav.li" in page:  # 165s34:必须能播放,flashvars base64解get_file跟302拿CDN终址Range拖动,抽不到交嗅探
                u = self._her_play(page, quality)
                if u:
                    return ok(u, {"User-Agent": self.DUA, "Referer": "https://kissjav.li/"},
                              fmt="video/mp4")
            elif "aijiaox.com" in page:
                u = self._aijiao_play(page)
                if u:
                    return ok(u, {"User-Agent": self.UA, "Referer": "https://aijiaox.com/"})
        except Exception:
            pass
        if any(h in page for h in ("best18porn.com", "watchporn.to", "hentaiworld.tv", "youjizz.com", "xgroovy.com", "hqporner.com", "nuvid.com", "sexkbj.com", "kbj.mobi", "thebjav.com", "kissjav.li", "youporn.com", "eporner.com")):
            # 165s9:绝不返空地址(壳子报没有返回单一播放地址),交原页嗅探
            return {"parse": 1, "jx": 0, "playUrl": "", "url": page, "header": headers}
        if page.startswith(("beeg|", "cb|", "sc|")):
            return {"parse": 1, "jx": 0, "playUrl": "", "url": page if page.startswith("http") else "https://beeg.com/", "header": headers}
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
            master = m.group(1)
        return master
    def _ph_play(self, page, quality):
        text = self._fetch_race(page, page, marker=".m3u8", ua=self.DUA, timeout=3.5)  # 165s37:详情375KB,2秒常超时parse=1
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
                return master
            except Exception:
                return ""
        try:
            from concurrent.futures import ThreadPoolExecutor, as_completed
            ex = ThreadPoolExecutor(max_workers=3)
            futs = [ex.submit(_one) for _ in range(3)]
            try:
                for f in as_completed(futs, timeout=2.8):  # 165s15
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
        text = self._fetch_race(page, page, marker="mediaDefinition", timeout=1.8)  # 165s15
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
        raw = self._fetch(hop, page, tries=1, timeout=1.8)  # 165s15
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
        text = self._fetch_race(page, page, marker=".m3u8", ua=self.DUA, timeout=2)
        text = (text or "").replace("\\/", "/")
        masters = re.findall(r"https://video-nss[a-z-]*\.xhcdn\.com/[^\"']+\.m3u8[^\"']*", text)
        masters = [u.split(" ")[0].strip("\"'") for u in masters]
        if masters:
            _m = masters[0]
            if "_TPL_" in _m:  # 165s37:模板直替档位免再抓master选档少一跳
                _hs = [int(x) for x in re.findall(r":(\d+)p(?:,|/)", _m)]
                _want = int(quality) if str(quality).isdigit() else 720
                _pick = max([h for h in _hs if h <= _want], default=min(_hs) if _hs else _want)
                return _m.replace("_TPL_", "%dp" % _pick)
            return _m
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
                    text = self._fetch_race(page, page, marker="get_file", timeout=2.5)
                else:
                    r = sess.get(page, headers={"User-Agent": self.UA, "Referer": page}, timeout=(2, 3))  # 165s15
                    text = r.text or ""
                text = (text or "").replace("\\/", "/").replace("&amp;", "&")
                url = extract(text)
                if not url:
                    continue
                rr = sess.get(url, headers={"User-Agent": self.UA, "Referer": page},
                              timeout=(1.5, 2.5), stream=True, allow_redirects=False)  # 165s15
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
        for _try in range(3):
            try:
                sess = self._session(new=True)
                kw = {"verify": False} if _try == 2 else {}
                _origin = "https://www.hentai4k.com/" if "hentai4k.com" in page else "https://rule34video.com/"
                r = sess.get(page, headers={"User-Agent": self.DUA, "Referer": _origin},
                             timeout=(2, 4), **kw)
                text = (r.text or "").replace("\\/", "/").replace("&amp;", "&")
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
        items, seen = [], set()
        for block in (page_html or "").split('class="item')[1:]:
            block = block[:4000]
            m = re.search(r'href="(https://www\.lesbian8\.com/videos/\d+/[^"]+/)" title="([^"]+)"', block)
            if not m or m.group(1) in seen:
                continue
            seen.add(m.group(1))
            title = self._clean(m.group(2))
            low = title.lower()
            if not title or any(w in low for w in self.BLOCK_WORDS)\
                    or any(w in low for w in self._LESBIAN8_MALE):
                continue
            pic_m = re.search(r'(?:src|data-original)="(https://www\.lesbian8\.com/contents/videos_screenshots/[^"]+\.jpg)"', block)
            dur_m = re.search(r'class="duration">([\d:]+)</div>', block)
            items.append({"vod_id": m.group(1) if m.group(1).startswith("http") else "https://xgroovy.com" + m.group(1), "vod_name": title,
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
        text = self._fetch(url, "https://www.lesbian8.com/", marker="/videos/",
                           ua=self.DUA, timeout=3.5, tries=2)
        return self._parse_lesbian8(text)
    def _lesbian8_search(self, key):
        text = self._fetch("https://www.lesbian8.com/search/%s/" % quote(key),
                           "https://www.lesbian8.com/", marker="/videos/",
                           ua=self.DUA, timeout=3, tries=2)
        return self._parse_lesbian8(text)
    def _lesbian8_play(self, page, quality):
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
        _idm = re.search(r"(?:video-|hd-porn/)([A-Za-z0-9]+)", page or "")  # 165s35:hd-porn链接id同样embed抽链
        text = ""
        if _idm:
            _dead = Spider._cache.get("epdead|" + _idm.group(1))
            if _dead and time.time() - _dead[0] < 3600:
                return ""
            _et, _ef, _es = self._fetch_full("https://www.eporner.com/embed/" + _idm.group(1),
                                             "https://pornyteen.com/", ua=self.DUA, timeout=2.5)
            if "embed404" in (_ef or "") or (0 < len(_et or "") < 3000):
                self._cache_put("epdead|" + _idm.group(1), "1")
                return ""
            if "EP.video.player" in (_et or ""):
                text = _et
        if "EP.video.player" not in (text or ""):
            text = self._fetch_race(page, page, marker="EP.video.player", minlen=50000, n=3, timeout=3.5)
        if "EP.video.player" not in (text or ""):
            text = self._fetch(page, page, marker="EP.video.player", minlen=50000, timeout=4, tries=1) or text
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
        raw = self._fetch(api, page, headers={"X-Requested-With": "XMLHttpRequest"}, tries=2, timeout=3)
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
        if "uk-unavailable" in (text or ""):
            return ""  # 165s11:UK封锁页快判不转圈
        if ".mp4" not in (text or ""):
            text = self._fetch(page, page, ua=self.DUA, marker=".mp4", timeout=4, tries=2) or text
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
                    text = self._fetch_race(page, "https://www.porntrex.com/", marker="get_file", minlen=2000, n=2, timeout=2)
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
        for _try in range(3):
            sess = self._session()
            try:
                if _try:
                    time.sleep(0.4 * _try)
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
                    self._cache_put("master|" + master_url, master_text)
                    return self._pick_variant(master_url, master_text, quality) or master_url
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
                               "https://beeg.com/", marker=".m3u8", n=2, timeout=2)
        path = (raw or "").strip().strip("\"'")
        if not path or (".m3u8" not in path and "media=hls" not in path):
            raw = self._fetch("https://store.externulls.com/video/play_url/%s" % fid,
                              "https://beeg.com/", tries=1, timeout=1.5)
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
        _cbp = {"all": "", "asia": "&regions=AS", "asia_female": "&regions=AS&genders=f",
                "chinese": "&countries=cn,tw,hk", "chinese_female": "&countries=cn,tw,hk&genders=f",
                "female": "&genders=f", "couple": "&genders=c", "trans": "&genders=t",
                "male-cams": "&genders=m", "euro-russian-cams": "&regions=ER",
                "euro-russian_female": "&regions=ER&genders=f", "north-american-cams": "&regions=NA",
                "north-american_female": "&regions=NA&genders=f", "south-american-cams": "&regions=SA",
                "south-american_female": "&regions=SA&genders=f", "other-region-cams": "&regions=O",
                "other-region_female": "&regions=O&genders=f", "new-cams": "&new_cams=true",
                "new_female": "&new_cams=true&genders=f", "gaming-cams": "&gaming=true",
                "exhibitionist-cams": "&exhib=true", "20to30-cams": "&from_age=20&to_age=31",
                "30to50-cams": "&from_age=30&to_age=51", "mature-cams": "&from_age=50&to_age=100",
                "30to50_female": "&from_age=30&to_age=51&genders=f",
                "mature_female": "&from_age=50&to_age=100&genders=f",
                "trans_asia": "&regions=AS&genders=t", "couple_asia": "&regions=AS&genders=c",
                "asia_new_female": "&regions=AS&genders=f&new_cams=true"}
        params = "limit=90&offset=%d" % ((max(1, page) - 1) * 90)
        if kind in _cbp:
            params += _cbp[kind]
        elif kind.startswith("country-"):
            params += "&countries=%s&genders=f" % kind[8:]
        elif kind.startswith("tag-"):
            params += "&hashtags=%s&genders=f" % kind[4:]
        elif kind.startswith("search:"):
            params += "&keywords=" + quote(kind[7:])
        elif kind.endswith("-cams"):
            params += "&keywords=" + quote(kind[:-5].replace("-", " "))
        room_list = _rooms(params)
        items = []
        for room in room_list:
            if room.get("current_show") != "public" or room.get("has_password"):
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
            proxy = self._proxy_base()
            sep = "&" if "?" in proxy else "?"
            return "%s%surl=%s&type=cb&quality=%s" % (
                proxy, sep, quote(base64.b64encode(master.encode()).decode()),
                quality if quality in ("1080", "720", "540", "480") else "720")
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
    def _sc_models(self, offset, primary="girls", tag=None):
        uniq = "".join(random.choices(string.ascii_lowercase + string.digits, k=16))
        def one(mirror):
            url = ("%s/api/front/models?uniq=%s&limit=60&offset=%d&primaryTag=%s"
                   "&sortBy=trending&parentTag=%s" % (mirror, uniq, offset, primary, primary))
            if tag:
                url += "&filterGroupTags=" + quote(json.dumps([[tag]]))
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
        _scm = {"girls-new": ("girls", "autoTagNew"), "couples-new": ("couples", "autoTagNew"),
                "men-new": ("men", "autoTagNew"), "trans-new": ("trans", "autoTagNew"),
                "girls-vr": ("girls", "autoTagVr"), "girls-mobile": ("girls", "mobile"),
                "asia": ("girls", "ethnicityAsian"), "chinese": ("girls", "tagLanguageChinese"),
                "japanese": ("girls", "tagLanguageJapanese"), "thai": ("girls", "tagLanguageThai"),
                "vietnamese": ("girls", "tagLanguageVietnamese"), "filipino": ("girls", "tagLanguageFilipino"),
                "russian": ("girls", "tagLanguageRussian"), "ukrainian": ("girls", "tagLanguageUkrainian"),
                "colombian": ("girls", "tagLanguageColombian"), "american": ("girls", "tagLanguageAmerican"),
                "venezuelan": ("girls", "tagLanguageVenezuelan"), "romanian": ("girls", "tagLanguageRomanian"),
                "spanish": ("girls", "tagLanguageSpanish"), "african": ("girls", "ethnicityAfrican"),
                "white": ("girls", "ethnicityWhite"), "latina": ("girls", "ethnicityLatin"),
                "ebony": ("girls", "ethnicityEbony"), "indian": ("girls", "ethnicityIndian"),
                "arab": ("girls", "ethnicityMiddleEastern"), "multiracial": ("girls", "ethnicityMultiracial"),
                "young22": ("girls", "ageYoung"), "milf": ("girls", "ageMilf"),
                "mature": ("girls", "ageMature"), "old": ("girls", "ageOld"),
                "blonde": ("girls", "hairColorBlonde"), "brown": ("girls", "hairColorBrown"),
                "black": ("girls", "hairColorBlack"), "red": ("girls", "hairColorRed"),
                "athletic": ("girls", "bodyTypeAthletic"), "curvy": ("girls", "bodyTypeCurvy"),
                "bbw": ("girls", "bodyTypeBBW"), "squirt": ("girls", "doSquirt"),
                "anal": ("girls", "doAnal"), "masturbation": ("girls", "doMasturbation"),
                "blowjob": ("girls", "doBlowjob"), "deepthroat": ("girls", "doDeepThroat"),
                "footfetish": ("girls", "doFootFetish"), "cosplay": ("girls", "doCosplay"),
                "roleplay": ("girls", "doRolePlay"), "interactive-toy": ("girls", "autoTagInteractiveToy"),
                "fuckmachine": ("girls", "doFuckMachine"), "couples-asia": ("couples", "ethnicityAsian"),
                "couples-chinese": ("couples", "tagLanguageChinese"), "men-asia": ("men", "ethnicityAsian"),
                "men-straight": ("men", "orientationStraight"), "men-gay": ("men", "orientationGay"),
                "men-gay-couples": ("men", "orientationGayCouples"), "trans-asia": ("trans", "ethnicityAsian")}
        if kind in _scm:
            _pri, _tag = _scm[kind]
            models = self._sc_models((page - 1) * 60, _pri, _tag)
            return [x for x in (self._sc_item(m) for m in models) if x][:60]
        if kind in ("all", "female"):
            models = self._sc_models((page - 1) * 60, "girls")
            return [self._sc_item(m) for m in models if self._sc_item(m)][:60]
        if kind == "couple":
            models = self._sc_models((page - 1) * 60, "couples")
            return [self._sc_item(m) for m in models if self._sc_item(m)][:60]
        if kind == "trans":
            models = self._sc_models((page - 1) * 60, "trans")
            return [self._sc_item(m) for m in models if self._sc_item(m)][:60]
        if kind == "men":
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
        pic = (m.get("previewUrlThumbBig") or m.get("previewUrlThumbSmall") or "").replace("thumb-small", "thumb-big")
        return {"vod_id": "sc|%s" % uid, "vod_name": user,
                "vod_pic": pic,
                "vod_remarks": "Stripchat直播 %s %s人" % (m.get("country") or "", m.get("viewersCount") or 0)}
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
                        pick = max(_below)[1] if _below else min(_hs)[1]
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
                _r = self._pic_fetch(url)
                if _r[0] != 200:  # 165s38:壳子真来要图=前台需求,清负缓存同URL强重试+换路,不返黑图
                    getattr(Spider, "_pic_fail", {}).pop(url, None)
                    Spider._pic_force = True
                    try:
                        for _alt in (url,
                                     url.replace("new2.bnghgs.cn", "new2.efzstic.cn"),
                                     url.replace(".jpg.webp", ".jpeg.webp"),
                                     url.replace("http://", "https://", 1) if url.startswith("http://") else url):
                            _r = self._pic_fetch_now(_alt)
                            if _r[0] == 200:
                                break
                    finally:
                        Spider._pic_force = False
                return _r
            if param.get("type") == "img":
                url = url.replace("new2.bnghgs.cn", "new2.efzstic.cn")  # 165s37:历史爱交海报旧域名当场换新
                if url in getattr(Spider, "_img_cache", {}):
                    return Spider._img_cache[url]
                self._pic_enqueue(["img:" + url], prio=0)
                self._pic_wait(["img:" + url], 2.0)
                return getattr(Spider, "_img_cache", {}).get(url) or self._img_fetch(url)
            if param.get("type") == "sk":
                masters = [m for m in url.split("|") if m.startswith("http")]
                pl = self._sk_playlist(masters) if masters else ""
                if not pl:
                    return [502, "text/plain", "sk playlist fail"]
                return [200, "application/vnd.apple.mpegurl", pl]
            if param.get("type") == "kbj":  # 165s28:KBJ流畅线本地代理播放列表,分片并行预取
                pl = self._kbj_playlist(url) if url.startswith("http") else ""
                if not pl:
                    return [502, "text/plain", "kbj playlist fail"]
                return [200, "application/vnd.apple.mpegurl", pl]
            if param.get("type") == "bjav":  # 165s33:TheBJAV流畅线本地代理master,音视频分轨分片并行预取
                pl = self._bjav_master(url) if url.startswith("http") else ""
                if not pl:
                    return [502, "text/plain", "bjav playlist fail"]
                return [200, "application/vnd.apple.mpegurl", pl]
            if param.get("type") == "bjavpl":
                st = self._bjav_state(url) if url.startswith("http") else None
                pl = self._bjav_track_playlist(st, param.get("t") or "v") if st else ""
                if not pl:
                    return [502, "text/plain", "bjav track fail"]
                return [200, "application/vnd.apple.mpegurl", pl]
            if param.get("type") == "bjavseg":
                st = self._bjav_state(url) if url.startswith("http") else None
                idx = int(param.get("i") or 0); track = param.get("t") or "v"
                if not st or not st.get("segs", {}).get(track) or idx >= len(st["segs"][track]):
                    return [502, "text/plain", "bjav seg no state"]
                self._bjav_prefetch(st, track, idx, 8)  # 165s33:快进目标设播放头直接取+预取后8片,不排旧预取队
                data = st["cache"].get((track, idx)) or b""
                if not data:
                    data = self._bjav_seg_fetch(st, track, idx, urgent=True)
                if not data:
                    return [502, "text/plain", "bjav seg fail"]
                return [200, "video/MP2T", data]
            if param.get("type") == "kbjseg":
                st = Spider._kbj_states.get(param.get("k") or "")
                idx = int(param.get("i") or 0)
                if not st or not st.get("segs") or idx >= len(st["segs"]):
                    return [502, "text/plain", "kbj seg no state"]
                self._kbj_prefetch(st, idx, 8)  # 165s32:快进目标设播放头直接取+预取后8片,不排旧预取队
                data = st["cache"].get(idx) or b""
                if not data:
                    data = self._kbj_seg_fetch(st, idx, urgent=True)
                if not data:
                    return [502, "text/plain", "kbj seg fail"]
                return [200, "video/MP2T", data]
            if param.get("type") == "skseg":
                st = Spider._sk_states.get(param.get("k") or "")
                idx = int(param.get("i") or 0)
                if not st or not st.get("segs") or idx >= len(st["segs"]):
                    return [502, "text/plain", "sk seg no state"]
                self._sk_prefetch(st, idx, 8)  # 165s27:快进目标设播放头,旧预取作废
                data = st["cache"].get(idx) or b""
                if not data:
                    # 165s27:不等预取队列(旧等30秒),目标分片直接三镜像竞速插队
                    data = self._sk_seg_fetch(st, idx, urgent=True)
                if not data:
                    return [502, "text/plain", "sk seg fail"]
                return [200, "video/MP2T", data]
            if param.get("type") in ("pd", "pdseg"):
                _ref = base64.b64decode(param.get("ref") or "").decode() or "https://porndoe.com/"
                if param.get("type") == "pd":
                    text = self._fetch(url, _ref, timeout=4)
                    if "#EXTM3U" not in (text or ""):
                        return [502, "text/plain", "pd playlist fail"]
                    _proxy = self._proxy_base()
                    _sep = "&" if "?" in _proxy else "?"
                    def _seg(u):
                        _t = "pd" if ".m3u8" in u.split("?")[0] else "pdseg"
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
    }
    def _tube_url(self, site, page, key):
        q = quote(key or "")
        if key and (key.startswith(("category/", "categories/", "cat/", "redtube/"))
                    or (site in ("pornone", "empflix") and key.startswith("cat/"))):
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
        if key and key.startswith("cat:"):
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
            text = self._fetch_race(url, host + "/", ua=self.UA, marker='mbimg', minlen=3000)
            items = self._parse_tube(text, site)
            if not items:
                kw = (key or "new").split(":", 1)[-1]
                text = self._fetch_race("https://www.eporner.com/search/%s/%d/" % (quote(kw), page),
                                        host + "/", ua=self.UA, marker='mbimg', minlen=3000)
                items = self._parse_tube(text, site)
            return items
        marker = {"xhamster": "pageURL", "sunporno": 'class="item',
                  "youporn": 'data-testid="video-box', "tube8": 'data-testid="video-box',
                  "thumbzilla": 'data-testid="video-box', "redtube": 'data-testid="video-box',
                  "empflix": "data-vid=", "pornzog": "thumb-video",
                  "rule34": "item thumb video_", "pornone": "videocard",
                  }.get(site)
        _tt0 = time.time()
        text = self._fetch_race(url, host + "/", ua=ua, minlen=5000, marker=marker, n=2, timeout=6)  # 165s10:竞速2路6秒防饱和空组
        items = self._parse_tube(text, site)
        if not items and time.time() - _tt0 < 4:
            text = self._fetch_race(url, host + "/", ua=ua, minlen=5000, marker=marker, timeout=2)
            items = self._parse_tube(text, site)
        if site == "rule34" and not items:
            items = self._hentai4k_list(page, key)
        return items
    def _hentai4k_list(self, page, key):
        if key is None:
            url = "https://www.hentai4k.com/latest-updates/%d/" % page
        elif key.startswith("model/"):
            if page > 1:
                return []
            url = "https://www.hentai4k.com/search/%s/" % quote(key[6:])
        elif key.startswith("categories/"):
            url = "https://www.hentai4k.com/%s/%d/" % (key.strip("/"), page)
        else:
            url = "https://www.hentai4k.com/tags/%s/%d/" % (quote(key), page)
        text, _fin, _st = self._fetch_full(url, "https://www.hentai4k.com/", timeout=6)
        items = self._parse_hentai4k(text)
        if len(items) < 8 and key and not key.startswith(("model/", "categories/")) and page <= 1:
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
            items.append({"vod_id": m.group(1) if m.group(1).startswith("http") else "https://xgroovy.com" + m.group(1), "vod_name": title,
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
                    r'"title"\s*:\s*"([^"]+)"[^}]{0,900}?"pageURL"\s*:\s*"(https://xhamster\.com/videos/[A-Za-z0-9-]+)"[^}]{0,900}?"thumbURL"\s*:\s*"([^"]+)"',
                    text):
                add(m.group(2), m.group(1), m.group(3))
                if len(items) >= 60:
                    break
            if items:
                return items
            for m in re.finditer(
                    r'"title"\s*:\s*"([^"]+)"[^}]{0,600}?"pageURL"\s*:\s*"(https://xhamster\.com/videos/[A-Za-z0-9-]+)"[^}]{0,900}?"imageURL"\s*:\s*"([^"]+)"',
                    text):
                add(m.group(2), m.group(1), m.group(3))
            if items:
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
        return src if src.startswith("http") else "https://javtiful.com" + src  # 165s11:跳转链现签,HEAD R2必403
    def _av123_list(self, page, path):
        path = (path or "all").strip("/")
        url = "https://123av.com/en/" + path
        if page > 1:
            url += ("&" if "?" in url else "?") + "page=%d" % page
        text = self._fetch_race(url, "https://123av.com/en", ua=self.DUA, timeout=3,
                                marker="card__", n=2)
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
            pic = re.sub(r"/img2/s\d+/", "/img2/s420/", pic)
            dur = re.search(r'card__dur">\s*([\d:]+)', block)
            items.append({"vod_id": "https://123av.com" + m.group(1),
                          "vod_name": title, "vod_pic": pic,
                          "vod_remarks": ("123AV " + (dur.group(1) if dur else "")).strip()})
            if len(items) >= 60:
                break
        if not items:
            for m in re.finditer(r'href="(/en/v/[^"]+)"', page_html or ""):
                if m.group(1) in seen:
                    continue
                seen.add(m.group(1))
                block = (page_html or "")[max(0, m.start() - 2000):m.start() + 2000]
                pic_m = re.search(r'(https://icdn\.123av\.me/img2/s\d+/[^"]+\.jpg[^"]*)', block)
                pic = pic_m.group(1).replace("&amp;", "&") if pic_m else ""
                pic = re.sub(r"/img2/s\d+/", "/img2/s420/", pic)
                dur = re.search(r'card__dur">\s*([\d:]+)', block)
                items.append({"vod_id": "https://123av.com" + m.group(1),
                              "vod_name": m.group(1).rstrip("/").split("/")[-1].upper(),
                              "vod_pic": pic,
                              "vod_remarks": ("123AV " + (dur.group(1) if dur else "")).strip()})
                if len(items) >= 60:
                    break
        return items
    def _av123_play(self, page):
        for _try in range(2):
            text = self._fetch_race(page, "https://123av.com/en", ua=self.DUA, timeout=2.5,
                                    marker="episodes", n=2)
            text = (text or "").replace("\\\\/", "/").replace("\\/", "/").replace("\\u0022", '"')
            m = re.search(r'"url":"(https://[^"]+/e/[A-Za-z0-9_]+)[^"]*"', text) or\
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
                return stream, embed
        return "", "https://123av.com/"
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
        if "zbporn.com" in (home or "") and quality == "360":
            quality = "720"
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
                    pick = cand[0] if cand else ""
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
    def _parse_korean(self, page_html):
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
            pic_m = re.search(r'data-main-thumb="([^"]+)"', block) or\
                re.search(r'<img[^>]+src="(https://koreanpornmovie\.com/wp-content/uploads/[^"]+)"', block)
            pic = (pic_m.group(1).strip() if pic_m else "").replace("&amp;", "&")
            dur = re.search(r'class="duration">.*?</i>\s*([\d:]+)', block, re.S)
            items.append({"vod_id": m.group(1) if m.group(1).startswith("http") else "https://xgroovy.com" + m.group(1), "vod_name": title, "vod_pic": pic,
                          "vod_remarks": ("韩国粉嫩 " + (dur.group(1) if dur else "")).strip()})
            if len(items) >= 80:
                break
        return items
    def _korean_list(self, page, path):
        path = (path or "home").strip("/")
        if path == "home":
            url = "https://koreanpornmovie.com/" if page <= 1 else\
                "https://koreanpornmovie.com/tag/korean-adult-movies/page/%d/" % page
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
    def _parse_porndoe(self, page_html):
        items, seen = [], set()
        for block in re.split(r'<div class="video-item"', page_html or "")[1:]:
            block = block[:4000]
            m = re.search(r'href="(/watch/[a-z0-9]+)"', block)
            if not m or m.group(1) in seen:
                continue
            seen.add(m.group(1))
            title_m = re.search(r'aria-label="([^"]+)"', block) or\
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
                                n=2, timeout=3.5)
        return self._parse_porndoe(text)
    def _porndoe_search(self, key):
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
        want_path = "/" + page.split("porndoe.com/", 1)[-1].strip("/") if "porndoe.com/" in page else ""
        for _try in range(2):
            raw = self._fetch("https://porndoe.com/service/index.json?device=mobile&height=844&width=390&page=channel&id=0",
                              page, timeout=3, marker="sources")
            try:
                player = (json.loads(raw).get("payload") or {}).get("player") or {}
            except Exception:
                continue
            if want_path and player.get("link") and player["link"].rstrip("/") != want_path.rstrip("/"):
                continue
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
                _pl = self._fetch(hls, page, timeout=2.5)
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
            title_m = re.search(r'class="video-title">\s*<a[^>]*>([^<]+)</a>', block, re.S) or\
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
        text = self._fetch_race(page, "https://www.youjizz.com/", marker="dataEncodings",
                                ua=self.DUA, n=2, timeout=5)
        m = re.search(r'var dataEncodings = (\[.*?\]);', text or "", re.S)
        if not m:
            text = self._fetch(page, "https://www.youjizz.com/", marker="dataEncodings",
                               ua=self.DUA, timeout=5, tries=2)
            m = re.search(r'var dataEncodings = (\[.*?\]);', text or "", re.S)
        if not m:
            return ""
        try:
            encs = json.loads(m.group(1))
        except Exception:
            return ""
        cand, hls = {}, {}
        for e in encs:
            fn = (e.get("filename") or "").replace("\\/", "/")
            if "master.m3u8" in fn:
                hls.setdefault(str(e.get("quality") or ""), "https:" + fn if fn.startswith("//") else fn)
            elif ".mp4" in fn:
                cand.setdefault(str(e.get("quality") or ""), "https:" + fn if fn.startswith("//") else fn)
        for want in self._want_order(quality):
            if want in hls:
                return hls[want]
        for want in self._want_order(quality):
            if want in cand:
                return cand[want]
        return cand.get("720") or (list(cand.values())[0] if cand else "")
    def _parse_pornyteen(self, page_html):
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
            items.append({"vod_id": m.group(1) if m.group(1).startswith("http") else "https://xgroovy.com" + m.group(1), "vod_name": title,
                          "vod_pic": pic_m.group(1) if pic_m else "",
                          "vod_remarks": ("PornyTeen " + (dur_m.group(1) if dur_m else "")).strip()})
            if len(items) >= 60:
                break
        return items
    def _pornyteen_list(self, page, path):
        path = (path or "categories/teen").strip("/")
        url = "https://pornyteen.com/%s/" % path
        if page > 1:
            url += "page%d.html" % page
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
        text = self._fetch(page, "https://pornyteen.com/", ua=self.DUA, timeout=3, tries=1)
        if not text:
            text = self._fetch_race(page, "https://pornyteen.com/", marker="fluidplayer",
                                    ua=self.DUA, n=2, timeout=2.5)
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
        items, seen = [], set()
        for m in re.finditer(r'<div class="item"><a href="(https://www\.best18porn\.com/videos/\d+/[^"]+)"[^>]*><img class="thumb" src="([^"]+)" alt="([^"]*)"[^>]*><u class="b18-dur">([\d:]+)</u>', page_html or ""):
            if m.group(1) in seen:
                continue
            seen.add(m.group(1))
            title = self._clean(m.group(3))
            if any(w in title.lower() for w in self.BLOCK_WORDS):
                continue
            items.append({"vod_id": m.group(1) if m.group(1).startswith("http") else "https://xgroovy.com" + m.group(1), "vod_name": title,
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
                url += "%d/" % page
        text = self._fetch(url, "https://www.best18porn.com/", marker='class="item"',
                           ua=self.DUA, timeout=8, tries=1)
        items = self._parse_best18(text)
        if not items:
            text = self._fetch_race(url, "https://www.best18porn.com/", marker='class="item"',
                                    ua=self.DUA, n=2, timeout=6)
            items = self._parse_best18(text)
        return items
    def _best18_search(self, key):
        return self._best18_list(1, "search/" + key)
    def _best18_play(self, page, quality):
        for _try in range(2):
            try:
                sess = self._session(new=True)
                r = sess.get(page, headers={"User-Agent": self.DUA,
                                            "Referer": "https://www.best18porn.com/"},
                             timeout=(2, 3))
                m = (re.search(r"video_url:\s*'([^']+get_file[^']+)'", r.text or "")
                     or re.search(r'video_url:\s*"([^"]+get_file[^"]+)"', r.text or "")
                     or re.search(r"(https://www\.best18porn\.com/get_file/[^\"'<> ]+)", r.text or ""))
                if not m:
                    continue
                _gf = m.group(1).replace("&amp;", "&")
                g = sess.get(_gf, headers={"User-Agent": self.DUA, "Referer": page},
                             timeout=(2, 3), allow_redirects=False)
                loc = g.headers.get("location") or ""
                if loc.startswith("//"):
                    loc = "https:" + loc
                elif loc.startswith("/"):
                    loc = urljoin(page, loc)
                if loc.startswith("http"):
                    return loc + ("&x=.mp4" if "?" in loc else "?x=.mp4")
                if g.status_code == 200 and "video" in (g.headers.get("content-type") or ""):
                    return _gf + ("&x=.mp4" if "?" in _gf else "?x=.mp4")
            except Exception:
                continue
        return ""
    _PG_BLOCK = ("teen", "school", "college", "young girl", "little girl")
    def _parse_pg(self, page_html):
        items, seen = [], set()
        for block in (page_html or "").split('class="  item thumb-bl')[1:]:
            block = block[:3500]
            m = re.search(r'href="/video/(\d+)/" title="([^"]+)"', block)
            if not m or m.group(1) in seen:
                continue
            title = self._clean(m.group(2))
            if not title or any(w in title.lower() for w in self._PG_BLOCK):
                continue
            seen.add(m.group(1))
            _id = int(m.group(1))
            pic = ("https://static.perfectgirls.xxx/contents/videos_screenshots/%d/%d/960x540/1.jpg"
                   % (_id // 1000 * 1000, _id))
            dur = re.search(r'fa-clock-o"></i>\s*<span>([\d:]+)</span>', block)
            items.append({"vod_id": "https://www.perfectgirls.xxx/video/%d/" % _id,
                          "vod_name": title, "vod_pic": pic,
                          "vod_remarks": ("PerfectGirls " + (dur.group(1) if dur else "")).strip()})
            if len(items) >= 60:
                break
        return items
    def _pg_list(self, page, path):
        slug = (path or "18-year-old").strip("/")
        url = "https://www.perfectgirls.xxx/tags/%s/" % slug
        if page > 1:
            url += "%d/" % page
        text = self._fetch_race(url, "https://www.perfectgirls.xxx/",
                                marker="/video/", ua=self.DUA, n=2, timeout=3.5)
        return self._parse_pg(text)
    def _pg_search(self, key):
        text = self._fetch("https://www.perfectgirls.xxx/search/?q=" + quote(key),
                           "https://www.perfectgirls.xxx/", marker="/video/",
                           ua=self.DUA, timeout=5, tries=2)
        return self._parse_pg(text)
    def _pg_play(self, page, quality):
        # get_file(非preview) 302 -> master m3u8；按 master RESOLUTION 真档选 variant，
        # 文件名 _720p 可能只有480，720线有才真、没有取最接近真实档，不虚标。
        _vidm = re.search(r"/video/(\d+)/", page or "")
        _vid = _vidm.group(1) if _vidm else ""
        for _try in range(2):
            try:
                sess = self._session() if _try == 0 else self._session(new=True)
                if _try == 0:
                    text = self._fetch_race(page, "https://www.perfectgirls.xxx/",
                                            marker="get_file", ua=self.DUA, n=2, timeout=4)
                else:
                    r = sess.get(page, headers={"User-Agent": self.DUA,
                                 "Referer": "https://www.perfectgirls.xxx/"}, timeout=(3, 6))
                    text = r.text or ""
                text = (text or "").replace("\\/", "/").replace("&amp;", "&")
                files = sorted(set(re.findall(
                    r"https://www\.perfectgirls\.xxx/get_file/[^\s\"']+\.mp4/", text)))
                files = [u for u in files if "preview" not in u
                         and (not _vid or ("/" + _vid + "/") in u)]
                if not files:
                    continue
                pick = ""
                for _suf in ("_%sp.mp4/" % quality, ".mp4/", "_720p.mp4/", "_360p.mp4/"):
                    _cand = [u for u in files if u.endswith(_suf)
                             and (_suf != ".mp4/" or not re.search(r"_\d+p\.mp4/$", u))]
                    if _cand:
                        pick = _cand[0]
                        break
                pick = pick or files[0]
                rr = sess.get(pick, headers={"User-Agent": self.DUA, "Referer": page},
                              timeout=(3, 6), stream=True, allow_redirects=False)
                loc, status = rr.headers.get("Location") or "", rr.status_code
                rr.close()
                if not loc.startswith("http"):
                    if status in (200, 206):
                        return pick
                    continue
                master = self._fetch(loc, page, ua=self.DUA, timeout=4, tries=1)
                if master and "#EXT-X-STREAM-INF" in master:
                    return self._pick_variant(loc, master, quality)
                return loc
            except Exception:
                continue
        return ""
    def _parse_wp(self, page_html):
        items, seen = [], set()
        for block in (page_html or "").split('class="thumb item wp-card')[1:]:
            block = block[:3000]
            m = re.search(r'href="(https://watchporn\.to/video/(\d+)/[^"]+)" title="([^"]+)"', block)
            if not m or m.group(2) in seen:
                continue
            title = self._clean(m.group(3))
            if not title or any(w in title.lower() for w in self.BLOCK_WORDS):
                continue
            pm = re.search(r'data-webp="(https://watchporn\.to/contents/videos_screenshots/[^"]+)"', block) or\
                re.search(r'data-original="(https://watchporn\.to/contents/videos_screenshots/[^"]+)"', block) or\
                re.search(r'<img class="thumb[^"]*" src="(https://watchporn\.to/[^"]+)"', block)
            dur = re.search(r'class="wp-dur">([\d:]+)</span>', block)
            seen.add(m.group(2))
            items.append({"vod_id": m.group(1) if m.group(1).startswith("http") else "https://xgroovy.com" + m.group(1), "vod_name": title,
                          "vod_pic": (pm.group(1) if pm else "").replace("&amp;", "&"),
                          "vod_remarks": ("WatchPorn " + (dur.group(1) if dur else "")).strip()})
            if len(items) >= 60:
                break
        return items
    def _parse_ok(self, page_html):
        items, seen = [], set()
        for block in (page_html or "").split('item thumb-bl')[1:]:
            block = block[:4000]
            m = re.search(r'href="(/video/\d+/)" title="([^"]+)"', block)
            if not m or m.group(1) in seen: continue
            seen.add(m.group(1))
            title = self._clean(m.group(2))
            if not title or any(w in title.lower() for w in self.BLOCK_WORDS): continue
            pic = re.search(r'data-original="(https://static\.ok\.xxx/contents/videos_screenshots/[^"]+\.jpg)"', block)
            dur = re.search(r'fa-clock-o"></i>\s*<span>([\d:]+)</span>', block)
            items.append({"vod_id": "https://ok.xxx" + m.group(1), "vod_name": title,
                          "vod_pic": pic.group(1) if pic else "",
                          "vod_remarks": ("OK.xxx " + (dur.group(1) if dur else "")).strip()})
        return items[:56]
    def _ok_list(self, page, path):
        url = "https://ok.xxx/%s/" % (path or "tags/asian").strip("/")
        if page > 1: url += "%d/" % page
        text = self._fetch_race(url, "https://ok.xxx/", marker="thumb-bl", ua=self.DUA, n=2, timeout=5)
        return self._parse_ok(text)
    def _ok_play(self, page, quality):
        text = self._fetch(page, "https://ok.xxx/", marker="<source", ua=self.DUA, timeout=4, tries=2)
        srcs = dict((l, u) for u, l in re.findall(r'<source src="([^"]+)"[^>]*label="([^"]+)"', text or ""))
        pick = next((srcs[q] for q in self._want_order(quality) if q in srcs), srcs.get("720p") or "")
        if not pick: return ""
        try:
            _mk = "master|" + pick; _hit = Spider._cache.get(_mk)
            if _hit and time.time() - _hit[0] < 600 and "#EXTM3U" in _hit[1]:
                _mt = _hit[1]; _final = pick
            else:
                r = self._session().get(pick, headers={"User-Agent": self.DUA, "Referer": page}, timeout=(2, 3.5))  # 165s15
                _mt = r.text or ""; _final = r.url
                if "#EXTM3U" in _mt:
                    self._cache_put(_mk, _mt)
            variants = re.findall(r'RESOLUTION=(\d+)x(\d+)[^\n]*\n(https?://[^\s]+)', _mt)
            want_h = {"1080":1080,"720":720,"480":480}.get(str(quality),720)
            cand = [u for w,h,u in variants if int(h) <= want_h] or [u for w,h,u in variants]
            return cand[-1] if cand else _final
        except Exception:
            return pick
    def _parse_xg(self, page_html):
        items, seen = [], set()
        for block in (page_html or "").split('data-video-id="')[1:]:
            block = block[:4000]
            m = re.search(r'href="((?:https://(?:cn\.|www\.)?xgroovy\.com)?/videos/\d+/[^"]+)"', block)  # 165s15:cn中文标题
            if not m or m.group(1) in seen: continue
            seen.add(m.group(1))
            tm = re.search(r'<strong class="title">([^<]+)</strong>', block) or re.search(r'alt="([^"]+)"', block)
            title = self._clean(tm.group(1)) if tm else ""
            if not title or any(w in title.lower() for w in self.BLOCK_WORDS): continue
            pic = re.search(r'data-(?:jpg|src|original)="(https://[^"]*xgroovy\.com/[^"]+\.jpg)"', block) or re.search(r'<img[^>]+src="(https://[^"]*xgroovy\.com/[^"]+\.jpg)"', block)  # 165s18:海报域名放宽不漏图黑框
            dur = re.search(r'class="duration">\s*(\d+)\s*(min|sec|分钟|秒)', block)  # 165s15:cn时长
            _rem = ""
            if dur:
                _sec = int(dur.group(1)) * (60 if dur.group(2) in ("min", "分钟") else 1)
                _rem = "%d:%02d" % (_sec // 60, _sec % 60)
            _path = re.sub(r"^https://(?:cn\.|www\.)?xgroovy\.com", "", m.group(1))
            items.append({"vod_id": "https://cn.xgroovy.com" + _path, "vod_name": title,  # 165s15:详情播放也走cn中文
                          "vod_pic": pic.group(1) if pic else "",
                          "vod_remarks": ("XGroovy " + _rem).strip()})
        return items[:56]
    _xg_sess = None
    _xg_warm_at = 0
    _xg_host_ok = "cn.xgroovy.com"  # 165s15:默认cn中文标题,英文主站只兜底
    XG_UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:132.0) Gecko/20100101 Firefox/132.0"
    def _xg_headers(self, referer="https://cn.xgroovy.com/"):
        return {"User-Agent": self.XG_UA, "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8",
                "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8", "Accept-Encoding": "gzip, deflate",  # 165s15:中文标题
                "Referer": referer, "Upgrade-Insecure-Requests": "1",
                "Sec-Fetch-Dest": "document", "Sec-Fetch-Mode": "navigate", "Sec-Fetch-Site": "same-origin"}
    def _xg_fetch(self, url, referer="https://cn.xgroovy.com/", timeout=5, tries=2, warm=True):  # 165s16:搜索可跳暖站省时
        # 165s14:专用持久session保cookie,先暖首页再抓分类,顺序单路不竞速(竞速2路触发CF限流),
        # Firefox头与官网实测一致;本机机房IP仍被CF挑战,真机住宅IP走此路
        if Spider._xg_sess is None:
            Spider._xg_sess = self._session(new=True)
        sess = Spider._xg_sess
        if warm and time.time() - Spider._xg_warm_at > 600:  # 165s16
            Spider._xg_warm_at = time.time()
            try:
                sess.get("https://cn.xgroovy.com/", headers=self._xg_headers("https://cn.xgroovy.com/"), timeout=(1.5, 2))  # 165s20:暖站收紧不拖首屏
            except Exception:
                pass
        for _try in range(max(1, tries)):
            try:
                r = sess.get(url, headers=self._xg_headers(referer), timeout=(2.5, timeout))
                text = r.text or ""
                if "data-video-id" in text or "get_file" in text:
                    _hm = re.match(r"https://([^/]+)/", url)
                    if _hm: Spider._xg_host_ok = _hm.group(1)
                    return text
                if _try == 0 and tries > 1:
                    Spider._xg_warm_at = 0
                    try:
                        sess.get("https://cn.xgroovy.com/", headers=self._xg_headers("https://cn.xgroovy.com/"), timeout=(1.5, 2))  # 165s20:暖站收紧不拖首屏
                    except Exception:
                        pass
                    Spider._xg_warm_at = time.time()
            except Exception:
                if _try == 0:
                    Spider._xg_sess = self._session(new=True); sess = Spider._xg_sess; Spider._xg_warm_at = 0
        return ""
    def _xg_list(self, page, path):
        if (path or "") == "latest":  # 165s18:官网首页最新,翻页走/<page>/
            rel = "" if page <= 1 else "%d/" % page
        else:
            rel = (path or "categories/asian").strip("/") + "/"
            if page > 1: rel += "%d/" % page
        _hosts = ["cn.xgroovy.com", "www.xgroovy.com"]  # 165s37:CF拦时少试一域名止血,cn中文优先
        _ok_h = getattr(Spider, "_xg_host_ok", "cn.xgroovy.com")
        if _ok_h in _hosts and page > 1:  # 165s17:翻页直达上次通的域名,不每页先撞CF叠超时
            _hosts = [_ok_h] + [h for h in _hosts if h != _ok_h]
        for _hi, host in enumerate(_hosts):
            text = self._xg_fetch("https://%s/%s" % (host, rel), "https://%s/" % host, tries=1)  # 165s37:XG每域名只试1次,空组不拖14秒
            items = self._parse_xg(text)
            if items:
                return items
        return []
    def _xg_search(self, key, page=1):  # 165s18:搜索可翻页补资源
        slug = re.sub(r"\s+", "-", (key or "").strip().lower()).strip("-")
        if not slug:
            return []
        for host in dict.fromkeys([getattr(Spider, "_xg_host_ok", "cn.xgroovy.com"), "cn.xgroovy.com", "xgroovy.com"]):  # 165s20:搜索直达上次通域名
            text = self._xg_fetch("https://%s/search/%s/%s" % (host, quote(slug, safe="-"), ("%d/" % page) if page > 1 else ""),
                                  "https://%s/" % host, timeout=3, tries=1, warm=False)  # 165s16:不暖站不重试,不拖全局搜索
            items = self._parse_xg(text)
            if items:
                return items
        return []
    def _xg_play(self, page, quality):
        # 165s18:embed页小先抓,顺序单路共用session(165s17并行两路抢同一session cookie致播放不了);
        # cn失败试www主站;跳链拿不到终址也返get_file带头给播放器,不返空交嗅探
        vid_m = re.search(r"/videos/(\d+)/", page or "")
        urls = []
        if vid_m:
            _eh = getattr(Spider, "_xg_host_ok", "cn.xgroovy.com")  # 165s20:embed直达上次通域名不先撞CF
            urls += ["https://%s/embed/%s" % (h, vid_m.group(1)) for h in dict.fromkeys([_eh, "cn.xgroovy.com", "www.xgroovy.com"])]
        urls.append(page)
        _last_pick = ""
        for url in urls:
            text = (self._xg_fetch(url, "https://cn.xgroovy.com/", timeout=3, tries=1, warm=False) or "")\
                .replace("\\/", "/").replace("&amp;", "&")
            files = sorted(set(re.findall(r'https?://[^"\']+/get_file/[^"\']+\.mp4/[^"\']*', text)))
            files = [u for u in files if "_preview" not in u]
            if not files:
                continue
            pick = ""
            for want in self._want_order(quality):
                cand = [u for u in files if "_%sp.mp4" % want in u]
                if cand:
                    pick = cand[0]; break
            if not pick:
                cand = [u for u in files if not re.search(r'_\d+p\.mp4', u)]
                pick = cand[0] if cand else files[0]
            _last_pick = pick
            try:
                sess = Spider._xg_sess or self._session()
                rr = sess.get(pick, headers={"User-Agent": self.XG_UA, "Referer": page},
                              timeout=(1.5, 2), stream=True, allow_redirects=False)  # 165s20:跳链收紧
                loc, status = rr.headers.get("Location") or "", rr.status_code
                rr.close()
                if loc.startswith("http"):
                    return loc
                if status in (200, 206):
                    return pick
            except Exception:
                return pick
        return _last_pick
    _hq_sess = None
    _hq_warm_at = 0
    HQ_BASE = "https://fastporndelivery.hqporner.com"  # 165s20:官网CDN子域整站可达,主站CF403真机也拦
    def _hq_headers(self, referer=None):
        return {"User-Agent": self.XG_UA, "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8",
                "Accept-Language": "en-US,en;q=0.9", "Accept-Encoding": "gzip, deflate",
                "Referer": referer or (self.HQ_BASE + "/"), "Upgrade-Insecure-Requests": "1"}
    def _hq_fetch(self, url, referer=None, timeout=5, tries=2, warm=True):
        # 165s20:列表/详情/搜索全走官网CDN子域fastporndelivery(实测200出货),主站只兜底
        if Spider._hq_sess is None:
            Spider._hq_sess = self._session(new=True)
        sess = Spider._hq_sess
        urls = [url]  # 165s37:主站恒403兜底只拖时间,删
        for u in urls:
            for _try in range(max(1, tries)):
                try:
                    r = sess.get(u, headers=self._hq_headers(referer), timeout=(2.5, timeout))
                    text = r.text or ""
                    if r.status_code == 200 and ("/hdporn/" in text or "mydaddy" in text or "hqwo" in text or "flyflv" in text or "nativeplayer" in text):
                        return text
                except Exception:
                    if _try == 0:
                        Spider._hq_sess = self._session(new=True); sess = Spider._hq_sess
        return ""
    def _parse_hq(self, page_html):
        text = (page_html or "").replace("&amp;", "&")
        items, seen = [], set()
        _anchors = list(re.finditer(r'href="((?:https?://(?:www\.|m\.|fastporndelivery\.)?hqporner\.com)?/hdporn/(\d+)-([^"/]+)\.html)"', text))
        for _ai, m in enumerate(_anchors):
            vid = m.group(2)
            if vid in seen:
                continue
            _next = _anchors[_ai + 1].start() if _ai + 1 < len(_anchors) else len(text)
            win = text[m.start():min(_next, m.end() + 2500)]
            if "_main.jpg" not in win and ".jpg" not in win:
                win = text[max(0, m.start() - 800):m.start()] + win
            pic_m = re.search(r"""['"]((?:https?:)?//[^'"]*hqporner[^'"]*/imgs/[^'"]+_main\.jpg)['"]""", win, re.I) or \
                re.search(r"""(?:src|data-src|data-original)=["']((?:https?:)?//[^"']+\.(?:jpg|webp))["']""", win, re.I)
            pic = pic_m.group(1) if pic_m else ""
            if pic.startswith("//"):
                pic = "https:" + pic
            tm = re.search(r'title="([^"]{4,})"', win) or re.search(r'alt="([^"]{4,})"', win)
            title = self._clean(tm.group(1)) if tm else self._clean(m.group(3).replace("_", " ").replace("-", " "))
            if not title or any(w in title.lower() for w in self.BLOCK_WORDS):
                continue
            dur = re.search(r'(\d{1,2}:\d{2}(?::\d{2})?)', win)
            seen.add(vid)
            items.append({"vod_id": self.HQ_BASE + "/hdporn/%s-%s.html" % (vid, m.group(3)),
                          "vod_name": title, "vod_pic": pic,
                          "vod_remarks": ("HQPorner " + (dur.group(1) if dur else "")).strip()})
            if len(items) >= 56:
                break
        return items
    def _hq_list(self, page, path):
        # 165s20:官网翻页/category/asian/2(?p=2重复第1页),首页?p=2
        if (path or "") == "latest":
            url = self.HQ_BASE + "/" + (("?p=%d" % page) if page > 1 else "")
        else:
            url = self.HQ_BASE + "/%s" % (path or "category/asian").strip("/")
            if page > 1:
                url += "/%d" % page
        text = self._hq_fetch(url, tries=(2 if page <= 1 else 1))
        return self._parse_hq(text)
    def _hq_search(self, key, page=1):
        if not (key or "").strip():
            return []
        url = self.HQ_BASE + "/?q=%s&p=%d" % (quote(key), page)
        text = self._hq_fetch(url, timeout=4, tries=1, warm=False)
        return self._parse_hq(text)
    def _hq_play(self, page, quality):
        # 165s20:详情走CDN子域,embed三代mydaddy/hqwo/flyflv全认;
        # embed内source是转义引号+title="720p HD"+协议相对//s33.bigcdn.cc/pubs/.../720.mp4,
        # 旧正则只认src="+label/res+https://必抽空=不能看;令牌绑IP同机抽同机放
        if "hqporner.com" in page and "fastporndelivery" not in page:
            page = re.sub(r"https?://(?:www\.|m\.)?hqporner\.com", self.HQ_BASE, page)
        text = ""
        try:  # 165s37:详情229KB流式读到embed哈希即断,1.4-1.9秒抽链不等全页
            if Spider._hq_sess is None:
                Spider._hq_sess = self._session(new=True)
            _r = Spider._hq_sess.get(page, headers=self._hq_headers(), timeout=(3, 8), stream=True)
            _buf = b""
            for _chunk in _r.iter_content(16384):
                _buf += _chunk
                if re.search(rb"//(?:mydaddy\.cc|hqwo\.cc|flyflv\.[a-z]+)/[a-z]+/[a-z0-9]+/", _buf) or len(_buf) > 262144:
                    break
            _r.close()
            text = _buf.decode("utf-8", "ignore")
        except Exception:
            text = ""
        if "mydaddy" not in text and "hqwo" not in text and "flyflv" not in text:
            text = self._hq_fetch(page, timeout=4, tries=1) or text
        text = text.replace("\\/", "/").replace("&amp;", "&").replace('\\"', '"')
        def _pick(html):
            html = (html or "").replace("\\/", "/").replace('\\"', '"')
            srcs = {}
            for u, lab in re.findall(r'<source[^>]+src="([^"]+)"[^>]*(?:title|label|res|data-res)="([^"]+)"', html):
                m = re.search(r"(2160|1080|720|480|360)", lab)
                if m:
                    srcs[m.group(1)] = u
            for lab, u in re.findall(r'(?:title|label|res|data-res)="([^"]+)"[^>]*src="([^"]+)"', html):
                m = re.search(r"(2160|1080|720|480|360)", lab)
                if m:
                    srcs[m.group(1)] = u
            mp4s = sorted(set(re.findall(r'(?:https?:)?//[^"\'<> ]+\.mp4[^"\'<> ]*', html)))
            mp4s = [u for u in mp4s if "preview" not in u.lower() and any(h in u for h in ("bigcdn", "hqwo", "flyflv", "mydaddy"))]
            def _abs(u):
                return "https:" + u if u.startswith("//") else u
            for want in self._want_order(quality):
                if want in srcs:
                    return _abs(srcs[want])
                cand = [u for u in mp4s if re.search(r"/%s\.mp4" % want, u) or want + "p" in u.lower()]
                if cand:
                    return _abs(cand[0])
            if srcs:
                return _abs(srcs[sorted(srcs, key=int)[-1]])
            return _abs(mp4s[0]) if mp4s else ""
        u = _pick(text)
        if u:
            return u
        embeds = sorted(set(re.findall(r'(?:https?:)?//(?:[a-z0-9-]+\.)?(?:mydaddy\.cc|hqwo\.cc|flyflv\.com)/[^"\'<> ]+', text)))
        # nativeplayer.php?i=//mydaddy.cc/video/hash/ 代理形式也认
        embeds += sorted(set(re.findall(r'nativeplayer\.php\?i=((?:https?:)?//[^"\'&<> ]+)', text)))
        for emb in (embeds[:2] * 2):  # 165s20:embed偶发超时重试一次
            if emb.startswith("//"):
                emb = "https:" + emb
            try:
                sess = Spider._hq_sess or self._session()
                r = sess.get(emb, headers={"User-Agent": self.DUA, "Referer": page}, timeout=(2.5, 4))
                u = _pick(r.text or "")
                if u:
                    return u
            except Exception:
                continue
        return ""

    NV_PRESET = [('https://www.nuvid.com/video/8832582/redhead-slut-with-big-boobs-goes-down', 'Redhead Slut With Big Boobs Goes Down', 'https://g1.nvdst.com/media/videos/tmb/8832582/240_180/10.jpg', 'NuVid 03:03'), ('https://www.nuvid.com/video/5883822/amateur-masturbation-outdoor', 'Amateur Masturbation Outdoor', 'https://g2.nvdst.com/media/videos/tmb/5883822/240_180/13.jpg', 'NuVid 05:56'), ('https://www.nuvid.com/video/4854752/wife-black-cock-in-her-tight-wet-pussy-on-wifesharing666com', 'Wife Black Cock In Her Tight Wet Pussy On Wifesharing666com', 'https://g3.nvdst.com/media/videos/tmb/4854752/240_180/5.jpg', 'NuVid 18:31'), ('https://www.nuvid.com/video/8912286/bbwlovr69-cuck-husband-jerking-and-fucking', 'Bbwlovr69 Cuck Husband Jerking And Fucking', 'https://g4.nvdst.com/media/videos/tmb/8912286/240_180/7.jpg', 'NuVid 03:48'), ('https://www.nuvid.com/video/8942572/busty-milf-gives-sensual-blowjob-and-swallows', 'Busty Milf Gives Sensual Blowjob And Swallows', 'https://g5.nvdst.com/media/videos/tmb/8942572/240_180/12.jpg', 'NuVid 07:10'), ('https://www.nuvid.com/video/7467234/mompov-lexi', 'Mompov Lexi', 'https://g6.nvdst.com/media/videos/tmb/7467234/240_180/13.jpg', 'NuVid 24:13'), ('https://www.nuvid.com/video/8982248/excogigirls-a-natural-born-to-eat-pussy', 'Excogigirls-a Natural, Born To Eat Pussy', 'https://g7.nvdst.com/media/videos/tmb/8982248/240_180/2.jpg', 'NuVid 21:30'), ('https://www.nuvid.com/video/4597386/granny-licks-ebony-pussy', 'Granny Licks Ebony Pussy', 'https://g8.nvdst.com/media/videos/tmb/4597386/240_180/11.jpg', 'NuVid 12:00'), ('https://www.nuvid.com/video/8347342/gorgeous-milf-masturbates-her-pussy-with-toys', 'Gorgeous Milf Masturbates Her Pussy With Toys', 'https://g9.nvdst.com/media/videos/tmb/8347342/240_180/20.jpg', 'NuVid 23:32'), ('https://www.nuvid.com/video/9289855/hot-hairy-pussy-redhead-get-creampie-after-hard-pounding-liv', 'Hot Hairy Pussy Redhead Get Creampie After Hard Pounding Liv', 'https://g0.nvdst.com/media/videos/tmb/9289855/240_180/5.jpg', 'NuVid 10:31'), ('https://www.nuvid.com/video/8789472/interracial-mature-amateurs-good-fuck-and-cumshot', 'Interracial Mature Amateurs Good Fuck And Cumshot', 'https://g1.nvdst.com/media/videos/tmb/8789472/240_180/2.jpg', 'NuVid 13:36'), ('https://www.nuvid.com/video/8448759/don-t-cum-inside-i-m-married-milf-wife-creampied-after', "Don't Cum Inside I'm Married! Milf Wife Creampied After", 'https://g2.nvdst.com/media/videos/tmb/8448759/240_180/15.jpg', 'NuVid 10:47'), ('https://www.nuvid.com/video/9367011/ebony-babe-plays-with-herself', 'Ebony Babe Plays With Herself', 'https://g3.nvdst.com/media/videos/tmb/9367011/240_180/5.jpg', 'NuVid 10:54'), ('https://www.nuvid.com/video/9311455/hooked-on-mistress-t', 'Hooked On Mistress T', 'https://g4.nvdst.com/media/videos/tmb/9311455/240_180/16.jpg', 'NuVid 10:31'), ('https://www.nuvid.com/video/9215993/blonde-and-brunette-lesbians-licking-and-sucking-pussy', 'Blonde And Brunette Lesbians Licking And Sucking Pussy', 'https://g5.nvdst.com/media/videos/tmb/9215993/240_180/12.jpg', 'NuVid 29:47'), ('https://www.nuvid.com/video/8907244/stroking-her-huge-clit-up-close', 'Stroking Her Huge Clit Up Close', 'https://g6.nvdst.com/media/videos/tmb/8907244/240_180/12.jpg', 'NuVid 01:42')]  # 165s22:NuVid预置首屏真条目(官网全部ALL实抓),冷进分组秒出不空组
    def _nv_preset_page(self):
        # 165s22:冷进分组/全部ALL先出预置首屏8条,后台再抓官网刷新池子,不等大首页不空组
        _items = [list(i) + ["nv|all"] for i in self.NV_PRESET]
        _lst = self._preset_items(_items, limit=8, wait=1.8)  # 165s37:新站首屏海报等齐不整页黑
        if _lst:
            Spider._group_pick["group|site:nv"] = "nv|all"
            self._seed_pool("nv|all", _items); self._align_pool("nv|all", _lst)
            # 165s22:不后台预热/预解析抢NuVid带宽(实测跟前台分类抢到空),点分类/翻页时现抓
            return {"list": _lst, "page": 1, "pagecount": 999, "limit": 8, "total": 999999}
        return None
    _nv_sess = None
    NV_BASE = "https://www.nuvid.com"  # 165s21:NuVid官网直达无CF,分类/<slug>-porn翻页/<slug>-porn/2
    def _nv_fetch(self, url, timeout=6, latest=False):
        # 165s22:旧版www串行重试2次最坏15秒+海报等齐,手机冷进超时空组;改单次封顶,
        # 全部/搜索再与m域名竞速(m的全部/搜索是真货,分类页m忽略分类是假货绝不用)
        def _www():
            sess = self._session(new=True)
            hdrs = {"User-Agent": self.DUA, "Accept-Language": "en-US,en;q=0.9",
                    "Referer": self.NV_BASE + "/"}
            if latest:  # 最新靠官网cookie sort=mr,专用会话防被站方cookie覆盖
                try:
                    sess.cookies.set("search_filter_new", "ch%3D196%26hq%3D0%26sort%3Dmr%26added%3D%26dur%3D%26rate%3D", domain="www.nuvid.com")
                except Exception:
                    pass
            try:
                r = sess.get(url, headers=hdrs, timeout=(3, timeout))
                if r.status_code == 200 and "/video/" in (r.text or ""):
                    return r.text
            except Exception:
                pass
            return ""
        _m_ok = (not latest) and ("/videos/" in url or "/search/" in url)
        if not _m_ok:
            return _www()
        def _mob():
            try:
                sess = self._session(new=True)
                r = sess.get(url.replace("://www.nuvid.com", "://m.nuvid.com"),
                             headers={"User-Agent": self.UA, "Referer": "https://m.nuvid.com/"},
                             timeout=(3, timeout))
                if r.status_code == 200 and 'class="vthumb"' in (r.text or ""):
                    return r.text
            except Exception:
                pass
            return ""
        try:
            from concurrent.futures import ThreadPoolExecutor, as_completed
            _ex = ThreadPoolExecutor(max_workers=2)
            _futs = [_ex.submit(_www), _ex.submit(_mob)]
            try:
                for _f in as_completed(_futs, timeout=timeout + 3):
                    _txt = _f.result() or ""
                    if _txt:
                        _ex.shutdown(wait=False, cancel_futures=True)
                        return _txt
            except Exception:
                pass
            _ex.shutdown(wait=False, cancel_futures=True)
        except Exception:
            pass
        return ""
    def _parse_nv(self, page_html):
        text = (page_html or "").replace("&amp;", "&")
        items, seen = [], set()
        for m in re.finditer(r'<a href="/video/(\d+)/([^"]+)" title="([^"]+)"[^>]*>(.*?)</a>', text, re.S):
            vid, slug, title, win = m.group(1), m.group(2), self._clean(m.group(3)), m.group(4)
            if vid in seen or not title or any(w in title.lower() for w in self.BLOCK_WORDS):
                continue
            pic_m = re.search(r'<img src="(https://[^"]+/tmb/\d+/240_147/\d+\.jpg)"', win)
            pic = pic_m.group(1).replace("/240_147/", "/240_180/") if pic_m else ""  # 165s21:240_180约18KB比147档清,preview266KB太重不用
            dur = re.search(r'<i class="time">(\d{1,2}:\d{2}(?::\d{2})?)</i>', win)
            seen.add(vid)
            items.append({"vod_id": "%s/video/%s/%s" % (self.NV_BASE, vid, slug),
                          "vod_name": title, "vod_pic": pic,
                          "vod_remarks": ("NuVid " + (dur.group(1) if dur else "")).strip()})
            if len(items) >= 56:
                break
        if not items:  # 165s22:m域名结构不同(div.vthumb+320_240图),全部/搜索竞速兜底解析
            for m in re.finditer(r'class="vthumb" title="([^"]+)">\s*<a href="/video/(\d+)/([^"]+)"[^>]*>(.*?)</a>', text, re.S):
                title, vid, slug, win = self._clean(m.group(1)), m.group(2), m.group(3), m.group(4)
                if vid in seen or not title or any(w in title.lower() for w in self.BLOCK_WORDS):
                    continue
                pic_m = re.search(r'<img src="(https://[^"]+/tmb/\d+/)320_240/(\d+\.jpg)"', win)
                pic = (pic_m.group(1) + "240_180/" + pic_m.group(2)) if pic_m else ""
                dur = re.search(r'class="view_time">(\d{1,2}:\d{2}(?::\d{2})?)<', win)
                seen.add(vid)
                items.append({"vod_id": "%s/video/%s/%s" % (self.NV_BASE, vid, slug),
                              "vod_name": title, "vod_pic": pic,
                              "vod_remarks": ("NuVid " + (dur.group(1) if dur else "")).strip()})
                if len(items) >= 56:
                    break
        return items
    def _nv_list(self, page, path):
        path = (path or "all").strip("/")
        if path in ("all", "latest"):
            url = "%s/videos/%d" % (self.NV_BASE, page)
            return self._parse_nv(self._nv_fetch(url, latest=(path == "latest")))
        url = "%s/%s" % (self.NV_BASE, path)
        if page > 1:
            url += "/%d" % page
        return self._parse_nv(self._nv_fetch(url))
    def _nv_search(self, key, page=1):
        if not (key or "").strip():
            return []
        url = "%s/search/videos/%s" % (self.NV_BASE, quote(key))
        if page > 1:
            url += "/%d" % page
        return self._parse_nv(self._nv_fetch(url, timeout=6))
    def _nv_play(self, page, quality):
        # 165s21:官网player_config_json/?vid=&aid=0&domain_id=0&embed=0&check_speed=0
        # files lq/hq/4k;探流真档lq=854x480/hq=1922x1080/4k=3844x2160(官网标720/320不实,按探流标)
        # 令牌绑IP+限速speed参数,同机抽同机放;先暖详情页拿cookie再抽,空重试一次
        m = re.search(r"/video/(\d+)", page or "")
        if not m:
            return ""
        vid = m.group(1)
        want = {"2160": ("4k", "hq", "lq"), "1080": ("hq", "4k", "lq"),
                "720": ("hq", "lq", "4k"), "480": ("lq", "hq", "4k"),
                "360": ("lq", "hq", "4k")}.get(quality, ("hq", "lq", "4k"))
        for _try in range(2):
            try:
                sess = self._session(new=True)
                hdrs = {"User-Agent": self.DUA, "Accept": "application/json, text/javascript, */*; q=0.01",
                        "Content-Type": "application/x-www-form-urlencoded; charset=utf-8",
                        "X-Requested-With": "XMLHttpRequest", "Referer": page}
                sess.get(page, headers={"User-Agent": self.DUA, "Referer": self.NV_BASE + "/"},
                         timeout=(2.5, 4))
                cfg = "%s/player_config_json/?vid=%s&aid=0&domain_id=0&embed=0&check_speed=0" % (self.NV_BASE, vid)
                r = sess.get(cfg, headers=hdrs, timeout=(2.5, 4))
                data = r.json()
                if isinstance(data, list):
                    data = data[0] if data else {}
                files = data.get("files") or {}
                for q in want:
                    if files.get(q):
                        return files[q]
            except Exception:
                continue
        return ""

    SK_PRESET = [['https://sexkbj.com/2026/12/29/kbj26122451_sksmsdop2bj%ec%9c%a0%ed%95%98%ec%96%80_sexkbj/', 'KBJ26122451_sksmsdop2(BJ유하얀)_sexkbj', 'https://sexkbj.com/wp-content/uploads/2026/12/51sksmsdop2_12242321_sexkbj.mp4.jpg', 'SexKBJ 52:15'], ['https://sexkbj.com/2026/12/29/kbj26122452_sm5252bj%ec%86%90%eb%b0%8d_sexkbj/', 'KBJ26122452_sm5252(BJ손밍)_sexkbj', 'https://sexkbj.com/wp-content/uploads/2026/12/52sm5252_12250118_sexkbj.mp4.jpg', 'SexKBJ 01:29:26'], ['https://sexkbj.com/2026/12/29/kbj26122453_yuriyuri413bj%ed%95%98%ec%9c%a8_sexkbj/', 'KBJ26122453_yuriyuri413(BJ하율)_sexkbj', 'https://sexkbj.com/wp-content/uploads/2026/12/53yuriyuri413_12230912_sexkbj.mp4.jpg', 'SexKBJ 01:50:00'], ['https://sexkbj.com/2026/12/29/kbj26122454_yuriyuri413bj%ed%95%98%ec%9c%a8_sexkbj/', 'KBJ26122454_yuriyuri413(BJ하율)_sexkbj', 'https://sexkbj.com/wp-content/uploads/2026/12/54yuriyuri413_12231101_sexkbj.mp4.jpg', 'SexKBJ 01:50:00'], ['https://sexkbj.com/2026/12/29/kbj26122455_yuriyuri413bj%ed%95%98%ec%9c%a8_sexkbj/', 'KBJ26122455_yuriyuri413(BJ하율)_sexkbj', 'https://sexkbj.com/wp-content/uploads/2026/12/55yuriyuri413_12231251_sexkbj.mp4.jpg', 'SexKBJ 01:14:50'], ['https://sexkbj.com/2026/12/29/kbj26122456_znvely00bj%ed%95%9c%ec%98%88%ec%a3%bc_sexkbj/', 'KBJ26122456_znvely00(BJ한예주)_sexkbj', 'https://sexkbj.com/wp-content/uploads/2026/12/56znvely00_12242310_sexkbj.mp4.jpg', 'SexKBJ 01:29:17'], ['https://sexkbj.com/2026/12/29/kbj26122457_znvely00bj%ed%95%9c%ec%98%88%ec%a3%bc_sexkbj/', 'KBJ26122457_znvely00(BJ한예주)_sexkbj', 'https://sexkbj.com/wp-content/uploads/2026/12/57znvely00_12250118_sexkbj.mp4.jpg', 'SexKBJ 01:29:30'], ['https://sexkbj.com/2026/12/29/kbj26122448_qkeksms3bj%ea%b3%a0%ec%9d%b4%eb%82%98na_sexkbj/', 'KBJ26122448_qkeksms3(BJ고이나NA)_sexkbj', 'https://sexkbj.com/wp-content/uploads/2026/12/48qkeksms3_12250118_sexkbj.mp4.jpg', 'SexKBJ 01:14:20'], ['https://sexkbj.com/2026/12/29/kbj26122449_shappyhappysbj%ec%9d%b4%ec%84%9c%eb%9e%98_sexkbj/', 'KBJ26122449_shappyhappys(BJ이서래)_sexkbj', 'https://sexkbj.com/wp-content/uploads/2026/12/49shappyhappys_12242310_sexkbj.mp4.jpg', 'SexKBJ 42:03'], ['https://sexkbj.com/2026/12/29/kbj26122450_sksmsdop2bj%ec%9c%a0%ed%95%98%ec%96%80_sexkbj/', 'KBJ26122450_sksmsdop2(BJ유하얀)_sexkbj', 'https://sexkbj.com/wp-content/uploads/2026/12/50sksmsdop2_12242050_sexkbj.mp4.jpg', 'SexKBJ 02:02:59'], ['https://sexkbj.com/2026/12/29/kbj26122441_ojmz0426bj%ec%98%a4%ec%b0%8c_sexkbj/', 'KBJ26122441_ojmz0426(BJ오찌)_sexkbj', 'https://sexkbj.com/wp-content/uploads/2026/12/41ojmz0426_12231750_sexkbj.mp4.jpg', 'SexKBJ 10:24'], ['https://sexkbj.com/2026/12/29/kbj26122442_onemainbj%ec%9b%90%eb%a9%94%ec%9d%b8_sexkbj/', 'KBJ26122442_onemain(BJ원메인)_sexkbj', 'https://sexkbj.com/wp-content/uploads/2026/12/42onemain_12242050_sexkbj.mp4.jpg', 'SexKBJ 01:15:54'], ['https://sexkbj.com/2026/12/29/kbj26122443_onemainbj%ec%9b%90%eb%a9%94%ec%9d%b8_sexkbj/', 'KBJ26122443_onemain(BJ원메인)_sexkbj', 'https://sexkbj.com/wp-content/uploads/2026/12/43onemain_12250118_sexkbj.mp4.jpg', 'SexKBJ 28:10'], ['https://sexkbj.com/2026/12/29/kbj26122444_podo0311bj%ec%a3%bc%ec%97%ac%eb%8b%9d_sexkbj/', 'KBJ26122444_podo0311(BJ주여닝)_sexkbj', 'https://sexkbj.com/wp-content/uploads/2026/12/44podo0311_12242050_sexkbj.mp4.jpg', 'SexKBJ 02:03:01'], ['https://sexkbj.com/2026/12/29/kbj26122445_podo0311bj%ec%a3%bc%ec%97%ac%eb%8b%9d_sexkbj/', 'KBJ26122445_podo0311(BJ주여닝)_sexkbj', 'https://sexkbj.com/wp-content/uploads/2026/12/45podo0311_12242321_sexkbj.mp4.jpg', 'SexKBJ 01:28:43'], ['https://sexkbj.com/2026/12/29/kbj26122446_podo0311bj%ec%a3%bc%ec%97%ac%eb%8b%9d_sexkbj/', 'KBJ26122446_podo0311(BJ주여닝)_sexkbj', 'https://sexkbj.com/wp-content/uploads/2026/12/46podo0311_12250118_sexkbj.mp4.jpg', 'SexKBJ 21:31']]  # 165s24:SexKBJ预置首屏韩国BJ真条目(官网详情+海报实测200),冷进分组秒出不空组
    def _sk_preset_page(self):
        _items = [list(i) + ["sk|all"] for i in self.SK_PRESET]
        _lst = self._preset_items(_items, limit=8, wait=1.8)  # 165s37:新站首屏海报等齐不整页黑
        if _lst:
            Spider._group_pick["group|site:sk"] = "sk|all"
            self._seed_pool("sk|all", _items); self._align_pool("sk|all", _lst)
            return {"list": _lst, "page": 1, "pagecount": 999, "limit": 8, "total": 999999}
        return None
    def _sk_fetch(self, url, timeout=5):
        # 165s27:分类/搜索双路竞速先出真页者胜,旧串行重试偶发慢站叠2倍等待滑动卡
        text = self._fetch(url, "https://sexkbj.com/", ua=self.DUA, timeout=timeout, tries=1, minlen=2000)
        if not text or "<article" not in text:
            text = self._fetch_race(url, "https://sexkbj.com/", marker="<article", minlen=2000, ua=self.DUA, n=2, timeout=timeout)
        return text or ""
    def _parse_sk(self, page_html):
        items, seen = [], set()
        for m in re.finditer(r'<article[^>]*>(.*?)</article>', page_html or "", re.S):
            b = m.group(1)
            href = re.search(r'href="(https://sexkbj\.com/\d{4}/[^"]+)"', b)
            if not href or href.group(1) in seen:
                continue
            tm = re.search(r'title="([^"]+)"', b)
            title = self._clean(tm.group(1)) if tm else ""
            if not title or "premium" in title.lower() or "_premium" in href.group(1).lower():
                continue  # 165s24:付费Premium不收,只收免费全片
            if any(w in title.lower() for w in self.BLOCK_WORDS):
                continue
            img = re.search(r'<img[^>]+src="([^"]+)"', b)
            pic = img.group(1).replace("&amp;", "&") if img else ""
            dur = re.search(r'(\d{1,2}:\d{2}(?::\d{2})?)', b)
            seen.add(href.group(1))
            items.append({"vod_id": href.group(1), "vod_name": title, "vod_pic": pic,
                          "vod_remarks": ("SexKBJ " + (dur.group(1) if dur else "")).strip()})
            if len(items) >= 56:
                break
        return items
    def _sk_list(self, page, path):
        path = (path or "all").strip("/")
        if path == "all":
            url = "https://sexkbj.com/" if page <= 1 else "https://sexkbj.com/page/%d/" % page
        elif path == "latest":
            url = "https://sexkbj.com/?filter=latest" if page <= 1 else "https://sexkbj.com/page/%d/?filter=latest" % page
        elif path == "popular":
            url = "https://sexkbj.com/?filter=most-viewed" if page <= 1 else "https://sexkbj.com/page/%d/?filter=most-viewed" % page
        else:
            url = "https://sexkbj.com/category/%s/" % path
            if page > 1:
                url += "page/%d/" % page
        return self._parse_sk(self._sk_fetch(url, timeout=4))
    def _sk_search(self, key, page=1):
        if not (key or "").strip():
            return []
        url = "https://sexkbj.com/?s=" + quote(key.strip())
        if page > 1:
            url = "https://sexkbj.com/page/%d/?s=%s" % (page, quote(key.strip()))
        return self._parse_sk(self._sk_fetch(url, timeout=4))

    KBJ_PRESET = [["https://kbj.mobi/video/watch/26121206-korean-bj-hot-dance-cam-highlight-2026-10-28-kbj", "26121206 Korean BJ Hot Dance & Cam Highlight - 2026-10-28 | kbj", "https://kbj.mobi/uploads/2026/12/30/3956-kbj-26121206-dlswldus107-20261028.webp", "KBJ 22:38"], ["https://kbj.mobi/video/watch/26121205-korean-bj-kbj-live-replay-2026-10-28", "26121205 Korean BJ kbj Live Replay (2026-10-28)", "https://kbj.mobi/uploads/2026/12/30/3955-kbj-26121205-eukkzzang-20261028.webp", "KBJ 10:55"], ["https://kbj.mobi/video/watch/kbj-26121204-korean-bj-hd-cam-show-2026-10-28", "kbj 26121204 Korean BJ HD Cam Show 2026-10-28", "https://kbj.mobi/uploads/2026/12/30/3954-kbj-26121204-joahe2-20261028.webp", "KBJ 20:36"], ["https://kbj.mobi/video/watch/26121203-2026-10-28-korean-bj-stream-archive-kbj", "26121203 2026-10-28 Korean BJ Stream Archive - kbj", "https://kbj.mobi/uploads/2026/12/30/3953-kbj-26121203-kojuliya99-20261028.webp", "KBJ 29:01"], ["https://kbj.mobi/video/watch/kbj-77-pandatv-full-vod-2026-10-28-kbj-26121202-auddk", "kbj 77 PandaTV Full VOD 2026-10-28 (kbj 26121202 auddk)", "https://kbj.mobi/uploads/2026/12/30/3952-kbj-26121202-auddk-77-20261028.webp", "KBJ 10:19"], ["https://kbj.mobi/video/watch/26121201-korean-bj-hot-dance-cam-highlight-2026-10-28-kbj", "26121201 Korean BJ Hot Dance & Cam Highlight - 2026-10-28 | kbj", "https://kbj.mobi/uploads/2026/12/30/3951-kbj-26121201-sooflower-20261028.webp", "KBJ 11:45"], ["https://kbj.mobi/video/watch/26121171-korean-bj-kbj-live-replay-2026-12-02", "26121171 Korean BJ kbj Live Replay (2026-12-02)", "https://kbj.mobi/uploads/2026/12/25/3950-kbj-26121171-pandaclass-20261202.webp", "KBJ 1:10:57"], ["https://kbj.mobi/video/watch/kbj-26121170-korean-bj-hd-cam-show-2026-12-02", "kbj 26121170 Korean BJ HD Cam Show 2026-12-02", "https://kbj.mobi/uploads/2026/12/25/3949-kbj-26121170-pandaclass-20261202.webp", "KBJ 1:00:00"], ["https://kbj.mobi/video/watch/26121169-2026-12-02-korean-bj-stream-archive-kbj", "26121169 2026-12-02 Korean BJ Stream Archive - kbj", "https://kbj.mobi/uploads/2026/12/25/3948-kbj-26121169-pandaclass-20261202.webp", "KBJ 59:59"], ["https://kbj.mobi/video/watch/kbj-26121168-korean-bj-full-vod-2026-12-02", "kbj 26121168 Korean BJ Full VOD 2026-12-02", "https://kbj.mobi/uploads/2026/12/25/3947-kbj-26121168-pandaclass-20261202.webp", "KBJ 1:00:00"], ["https://kbj.mobi/video/watch/26121167-korean-bj-hot-dance-cam-highlight-2026-12-02-kbj", "26121167 Korean BJ Hot Dance & Cam Highlight - 2026-12-02 | kbj", "https://kbj.mobi/uploads/2026/12/25/3946-kbj-26121167-pandaclass-20261202.webp", "KBJ 1:00:00"], ["https://kbj.mobi/video/watch/26121166-korean-bj-kbj-live-replay-2026-12-02", "26121166 Korean BJ kbj Live Replay (2026-12-02)", "https://kbj.mobi/uploads/2026/12/25/3945-kbj-26121166-pandaclass-20261202.webp", "KBJ 1:00:00"], ["https://kbj.mobi/video/watch/kbj-26121165-korean-bj-hd-cam-show-2026-12-02", "kbj 26121165 Korean BJ HD Cam Show 2026-12-02", "https://kbj.mobi/uploads/2026/12/25/3944-kbj-26121165-pandaclass-20261202.webp", "KBJ 1:00:00"], ["https://kbj.mobi/video/watch/26121164-2026-12-02-korean-bj-stream-archive-kbj", "26121164 2026-12-02 Korean BJ Stream Archive - kbj", "https://kbj.mobi/uploads/2026/12/25/3943-kbj-26121164-pandaclass-20261202.webp", "KBJ 1:00:00"], ["https://kbj.mobi/video/watch/kbj-26121163-korean-bj-full-vod-2026-12-02", "kbj 26121163 Korean BJ Full VOD 2026-12-02", "https://kbj.mobi/uploads/2026/12/25/3942-kbj-26121163-pandaclass-20261202.webp", "KBJ 1:00:00"], ["https://kbj.mobi/video/watch/26121162-korean-bj-hot-dance-cam-highlight-2026-12-02-kbj", "26121162 Korean BJ Hot Dance & Cam Highlight - 2026-12-02 | kbj", "https://kbj.mobi/uploads/2026/12/25/3941-kbj-26121162-pandaclass-20261202.webp", "KBJ 59:59"]]  # 165s28:KBJ预置首屏官网真条目(详情+海报实测200),冷进分组秒出不空组
    def _kbj_preset_page(self):
        _items = [list(i) + ["kbj|all"] for i in self.KBJ_PRESET]
        _lst = self._preset_items(_items, limit=8, wait=1.8)  # 165s37:新站首屏海报等齐不整页黑
        if _lst:
            Spider._group_pick["group|site:kbj"] = "kbj|all"
            self._seed_pool("kbj|all", _items); self._align_pool("kbj|all", _lst)
            return {"list": _lst, "page": 1, "pagecount": 999, "limit": 8, "total": 999999}
        return None
    def _kbj_fetch(self, url, timeout=4):
        # 165s28:单路先抓控制频率别招人机验证,失败才双路竞速兜底
        text = self._fetch(url, "https://kbj.mobi/", ua=self.DUA, timeout=timeout, tries=1, minlen=2000)
        if not text or "movie-item" not in text:
            text = self._fetch_race(url, "https://kbj.mobi/", marker="movie-item", minlen=2000, ua=self.DUA, n=2, timeout=min(timeout, 3))  # 165s32:竞速兜底封顶3秒不叠等8秒空组
        return text or ""
    def _parse_kbj(self, page_html):
        items, seen = [], set()
        for m in re.finditer(r'<article class="movie-item">\s*<a href="([^"]+)" title="([^"]+)">(.*?)</article>', page_html or "", re.S):
            href, title, b = m.group(1), self._clean(m.group(2)), m.group(3)
            if "/video/watch/" not in href:
                continue
            url = href if href.startswith("http") else "https://kbj.mobi" + href
            if url in seen or not title:
                continue
            if any(w in title.lower() for w in self.BLOCK_WORDS):
                continue
            img = re.search(r'<img[^>]+src="([^"]+)"', b)
            pic = (img.group(1).replace("&amp;", "&") if img else "")
            if pic.startswith("/"):
                pic = "https://kbj.mobi" + pic
            dur = re.search(r'class="duration">([^<]+)<', b)
            seen.add(url)
            items.append({"vod_id": url, "vod_name": title, "vod_pic": pic,
                          "vod_remarks": ("KBJ " + (dur.group(1).strip() if dur else "")).strip()})
            if len(items) >= 60:
                break
        return items
    def _kbj_list(self, page, path):
        # 165s28:官网分类全部+翻页到尾:全部90页/韩国BJ78页/中国女孩13页(?page=N实测尾页+越尾空)
        path = (path or "all").strip("/")
        if path == "all":
            url = "https://kbj.mobi/" if page <= 1 else "https://kbj.mobi/?page=%d" % page
        else:
            url = "https://kbj.mobi/category/video/%s" % path
            if page > 1:
                url += "?page=%d" % page
        return self._parse_kbj(self._kbj_fetch(url, timeout=3))  # 165s32:抓页3秒封顶,官网实测1.7-2.5秒
    def _kbj_search(self, key, page=1):
        # 165s28:搜索抓全(?search=&page=N分页实测),进全局搜索
        if not (key or "").strip():
            return []
        url = "https://kbj.mobi/?search=" + quote(key.strip())
        if page > 1:
            url += "&page=%d" % page
        # 165s28:全局搜索5秒预算内单路抓不竞速叠超时,旧竞速在并发下11秒被早出截掉
        text, _f, _st = self._fetch_full(url, "https://kbj.mobi/", ua=self.DUA, timeout=3.5, session_idx=7)  # 165s28:独立session不跟搜索池抢连接
        return self._parse_kbj(text or "")
    _kbj_states = {}
    _kbj_exec = None
    def _kbj_state(self, m3u8):
        key = hashlib.md5((m3u8 or "").encode()).hexdigest()[:16]
        st = Spider._kbj_states.get(key)
        if st is None:
            import threading
            st = {"key": key, "m3u8": m3u8, "segs": None, "cache": {}, "inflight": {},
                  "lock": threading.Lock(), "pl_lock": threading.Lock(), "bytes": 0,
                  "at": time.time(), "head": 0}
            if len(Spider._kbj_states) >= 4:
                for k in list(Spider._kbj_states)[:2]:
                    Spider._kbj_states.pop(k, None)
            Spider._kbj_states[key] = st
        return st
    def _kbj_playlist(self, m3u8):
        st = self._kbj_state(m3u8)
        with st["pl_lock"]:
            if not st.get("segs"):
                text = self._fetch(m3u8, "https://%s/" % (m3u8.split("/")[2] if "://" in m3u8 else "stream1s.xyz"), ua=self.DUA, timeout=4, tries=1, minlen=200)  # 165s32:Referer按分片服域名给(stream2s旧代码错给stream1s)
                if "#EXTM3U" not in (text or ""):
                    return ""
                segs, out = [], []
                proxy = self._proxy_base(); sep = "&" if "?" in proxy else "?"
                for line in text.splitlines():
                    ls = line.strip()
                    if ls and not ls.startswith("#"):
                        idx = len(segs); segs.append(urljoin(m3u8, ls))
                        out.append("%s%surl=%s&type=kbjseg&k=%s&i=%d" % (
                            proxy, sep, quote(base64.b64encode(m3u8.encode()).decode()), st["key"], idx))
                    else:
                        out.append(line)
                if not segs:
                    return ""
                st["segs"] = segs; st["playlist"] = "\n".join(out)
                if not getattr(getattr(Spider, '_tls', None), 'bg_resolve', False):
                    self._kbj_prefetch(st, 0, 8)  # 165s36:后台预解析不预取分片,真播放本地代理请求首片时再预取
            return st.get("playlist") or ""
    def _kbj_seg_download(self, st, idx, hedge=False):
        # 165s32:流式下载盯进度,慢滴水早发现;urgent片3.5秒进度差就双连接竞速先到者胜(部分片卡专修)
        import threading
        url = st["segs"][idx]
        ref = "https://%s/" % (url.split("/")[2] if "://" in url else "stream1s.xyz")
        result = {}
        def _one(tag):
            try:
                r = self._session().get(url, headers={"User-Agent": self.DUA, "Referer": ref},
                                        timeout=(2.5, 8), stream=True)
                if r.status_code != 200:
                    r.close(); return
                clen = int(r.headers.get("content-length") or 0)
                chunks, total, t0 = [], 0, time.time()
                for chunk in r.iter_content(262144):
                    if result.get("data"):
                        r.close(); return
                    if not hedge and st.get("urgent_idx") is not None and st.get("urgent_idx") != idx and (not clen or total < clen * 0.7):
                        r.close(); return  # 165s32:预取让路给播放器正等的片
                    if chunk:
                        chunks.append(chunk); total += len(chunk)
                        result[tag] = (total, clen, time.time() - t0)
                data = b"".join(chunks)
                if len(data) > 1000 and (not clen or len(data) >= clen):
                    result.setdefault("data", data)
            except Exception:
                pass
        th = threading.Thread(target=_one, args=("a",), daemon=True); th.start()
        hedged = False
        deadline = time.time() + (20 if hedge else 30)
        while time.time() < deadline:
            if result.get("data"):
                return result["data"]
            if not th.is_alive() and not hedged:
                break
            if hedge and not hedged:
                prog = result.get("a") or (0, 0, 0)
                # 3.5秒还没下到35%或均速<0.5MB/s:这片卡,开第二连接竞速换路
                if prog[2] > 4 and (not prog[1] or prog[0] < prog[1] * 0.15):  # 165s32:真卡住才双连,正常慢双连反分带宽
                    hedged = True
                    threading.Thread(target=_one, args=("b",), daemon=True).start()
            time.sleep(0.15)
        if result.get("data"):
            return result["data"]
        # 慢片重试一次新连接,不等死
        if not hedge:
            return self._kbj_seg_download(st, idx, hedge=True) if not result.get("retried") else b""
        return b""
    def _kbj_seg_fetch(self, st, idx, urgent=False):
        if idx < 0 or idx >= len(st.get("segs") or []):
            return b""
        data = st["cache"].get(idx) or b""
        if data:
            return data
        if urgent:
            st["urgent_idx"] = idx  # 165s32:播放器等片优先,预取下载让路不抢带宽
        # 165s32:快进后离播放头远的旧预取作废,不占6路带宽堵新目标
        if not urgent and (idx < st.get("head", 0) - 2 or idx > st.get("head", 0) + 14):
            return b""
        with st["lock"]:
            ev = st["inflight"].get(idx)
            if ev is None:
                import threading
                ev = threading.Event(); st["inflight"][idx] = ev; owner = True
            else:
                owner = False
        if not owner:
            if urgent:
                # 165s32:播放器正等这片而预取owner慢:等3秒没到就自己双连接竞速,不干等12秒
                if not ev.wait(3):
                    data = self._kbj_seg_download(st, idx, hedge=True)
                    if data:
                        with st["lock"]:
                            if idx not in st["cache"]:
                                st["cache"][idx] = data; st["bytes"] += len(data)
                        return data
                data = st["cache"].get(idx) or b""
                if not data:  # 165s32:预取owner让路/失败时播放器等片自己下,不返空卡死
                    data = self._kbj_seg_download(st, idx, hedge=True)
                    if data:
                        with st["lock"]:
                            if idx not in st["cache"]:
                                st["cache"][idx] = data; st["bytes"] += len(data)
                return data
            ev.wait(20)
            return st["cache"].get(idx) or b""
        try:
            data = self._kbj_seg_download(st, idx, hedge=urgent)
        except Exception:
            data = b""
        if data:
            with st["lock"]:
                if idx not in st["cache"]:
                    st["cache"][idx] = data; st["bytes"] += len(data)
                while st["bytes"] > 180 * 1024 * 1024 and len(st["cache"]) > 10:  # 165s32:缓存180MB约28片淘汰离播放头远的
                    far = max(st["cache"], key=lambda i: abs(i - st.get("head", 0)))
                    if far == idx:
                        break
                    st["bytes"] -= len(st["cache"].pop(far))
        with st["lock"]:
            st["inflight"].pop(idx, None)
        if st.get("urgent_idx") == idx:
            st["urgent_idx"] = None
        ev.set()
        return data
    def _kbj_prefetch(self, st, head, n=8):
        st["head"] = head
        if not st.get("segs"):
            return
        try:
            from concurrent.futures import ThreadPoolExecutor
            if Spider._kbj_exec is None:
                Spider._kbj_exec = ThreadPoolExecutor(max_workers=4)  # 165s32:3路->4路并行预取,6路实测抢带宽拖首片
            for i in range(head, min(len(st["segs"]), head + n)):
                if i not in st["cache"] and i not in st["inflight"]:
                    Spider._kbj_exec.submit(self._kbj_seg_fetch, st, i)
        except Exception:
            pass
    def _kbj_play(self, page, quality):
        # 165s28:详情embed缓存30分钟起播少一跳;stream1s/stream2s双服竞速抽m3u8先到者胜;
        # 单档1080p60:流畅线走本地代理并行预取分片(快进目标插队),原画线直连m3u8
        _mk = "kbjm3u8|" + page
        _mhit = Spider._cache.get(_mk)
        if _mhit and time.time() - _mhit[0] < 1200 and str(quality) != "1080":
            # 165s32:m3u8缓存20分钟起播少两跳(详情+embed串行实测约4.3秒)
            try:
                import threading
                threading.Thread(target=self._kbj_playlist, args=(_mhit[1],), daemon=True).start()
            except Exception:
                pass
            proxy = self._proxy_base(); sep = "&" if "?" in proxy else "?"
            return "%s%surl=%s&type=kbj" % (proxy, sep, quote(base64.b64encode(_mhit[1].encode()).decode()))
        _ek = "kbjemb|" + page
        _ehit = Spider._cache.get(_ek)
        embeds = _ehit[1] if _ehit and time.time() - _ehit[0] < 1800 else []
        if not embeds:
            text = self._fetch(page, "https://kbj.mobi/", ua=self.DUA, timeout=3, tries=1, minlen=2000)
            if not text or "stream" not in text:
                text = self._fetch_race(page, "https://kbj.mobi/", marker="stream", minlen=2000, ua=self.DUA, n=2, timeout=3)  # 165s32:详情慢双路兜底不起播干等
            embeds = []
            for m in re.finditer(r'https://stream[12]s\.xyz/video/[^"\'\\<> ]+', text or ""):
                u = m.group(0).replace("\\/", "/")
                if u not in embeds:
                    embeds.append(u)
            if not embeds:
                return ""
            self._cache_put(_ek, embeds)
        def _m3u8(embed):
            etext = self._fetch(embed, page, ua=self.DUA, timeout=3.5, tries=1, minlen=500)
            mm = re.search(r"file:\s*['\"](https://[^'\"]+\.m3u8[^'\"]*)['\"]", etext or "")
            return mm.group(1) if mm else ""
        m3u8 = ""
        try:
            from concurrent.futures import ThreadPoolExecutor, as_completed
            ex = ThreadPoolExecutor(max_workers=2)
            futs = [ex.submit(_m3u8, e) for e in embeds[:2]]
            try:
                for f in as_completed(futs, timeout=4):
                    m3u8 = f.result() or ""
                    if m3u8:
                        break
            except Exception:
                pass
            ex.shutdown(wait=False, cancel_futures=True)
        except Exception:
            pass
        if not m3u8:
            m3u8 = _m3u8(embeds[0])
        if not m3u8:
            return ""
        self._cache_put(_mk, m3u8)  # 165s32:缓存m3u8下次起播少两跳
        if str(quality) == "1080":
            return m3u8
        try:
            import threading
            threading.Thread(target=self._kbj_playlist, args=(m3u8,), daemon=True).start()  # 165s28:预热播放列表+首分片
        except Exception:
            pass
        proxy = self._proxy_base(); sep = "&" if "?" in proxy else "?"
        return "%s%surl=%s&type=kbj" % (proxy, sep, quote(base64.b64encode(m3u8.encode()).decode()))


    HER_PRESET = [["https://kissjav.li/video/946156/섹시댄스-korean-bj-몸매갑-레전드-슴부먼트-아프리카-bj손밍-비제이-hd-60fps-korean-porn-vip/", "섹시댄스  Korean BJ  몸매갑 레전드 슴부먼트. 아프리카 BJ손밍 비제이_HD_60fps Korean Porn Vip", "https://assets6.cdnhop.com/contents/videos_screenshots/946000/946156/320x180/1.jpg", "HereXXX 3:13"], ["https://kissjav.li/video/943063/츠미잇-261201-디코-korean-porn-vip-korean-bj/", "츠미잇 261201 디코 korean porn vip korean bj", "https://assets6.cdnhop.com/contents/videos_screenshots/943000/943063/320x180/1.jpg", "HereXXX 32:37"], ["https://kissjav.li/video/942706/20살-틱톡녀-여울-첫-밴드-261119-korean-porn-vip-korean-bj-003/", "20살 틱톡녀 여울 첫 밴드 261119 korean porn vip korean bj 003", "https://assets6.cdnhop.com/contents/videos_screenshots/942000/942706/320x180/1.jpg", "HereXXX 1:27:05"], ["https://kissjav.li/video/942705/20살-틱톡녀-여울-첫-밴드-261119-korean-porn-vip-korean-bj-002/", "20살 틱톡녀 여울 첫 밴드 261119 korean porn vip korean bj 002", "https://assets6.cdnhop.com/contents/videos_screenshots/942000/942705/320x180/1.jpg", "HereXXX 2:57"], ["https://kissjav.li/video/942704/20살-틱톡녀-여울-첫-밴드-261119-korean-porn-vip-korean-bj-001/", "20살 틱톡녀 여울 첫 밴드 261119 korean porn vip korean bj 001", "https://assets6.cdnhop.com/contents/videos_screenshots/942000/942704/320x180/1.jpg", "HereXXX 3:34"], ["https://kissjav.li/video/941680/에디린-ad1yn2-korean-bj-best-of-addielyn-korean-porn-vip/", "에디린 ad1yn2 Korean BJ Best of addielyn Korean Porn Vip", "https://assets6.cdnhop.com/contents/videos_screenshots/941000/941680/320x180/1.jpg", "HereXXX 38:28"], ["https://kissjav.li/video/940305/몸매는-좋지만-피부-안좋은-밴드녀-korean-porn-vip-korean-bj/", "몸매는 좋지만 피부 안좋은 밴드녀 korean porn vip korean bj", "https://assets6.cdnhop.com/contents/videos_screenshots/940000/940305/320x180/1.jpg", "HereXXX 29:57"], ["https://kissjav.li/video/933632/섹시댄스-korean-bj-검은색-오피스룩-비서룩-아프리카-bj손밍-비제이-hd-60fps/", "섹시댄스  Korean BJ  검은색 오피스룩 비서룩. 아프리카 BJ손밍 비제이_HD_60fps", "https://assets6.cdnhop.com/contents/videos_screenshots/933000/933632/320x180/1.jpg", "HereXXX 10:15"], ["https://kissjav.li/video/911391/아프리카-숲-아민-밴드-korean-porn-vip-korean-bj/", "아프리카 숲 아민 밴드 korean porn vip korean bj", "https://assets6.cdnhop.com/contents/videos_screenshots/911000/911391/320x180/1.jpg", "HereXXX 32:48"], ["https://kissjav.li/video/887386/korean-bjo-nhs960212-230624-hyuj7uk44j-1/", "Korean BJO nhs960212 230624-hyuj7uk44j (1)", "https://assets6.cdnhop.com/contents/videos_screenshots/887000/887386/320x180/1.jpg", "HereXXX 26:47"], ["https://kissjav.li/video/886853/한국인-티켓-떡방-korean-porn-vip-korean-bj/", "한국인 티켓 떡방 korean porn vip korean bj", "https://assets6.cdnhop.com/contents/videos_screenshots/886000/886853/320x180/1.jpg", "HereXXX 17:16"], ["https://kissjav.li/video/886312/광희-엄청이쁜여자-korean-porn-vip-korean-bj/", "광희 엄청이쁜여자 korean porn vip korean bj", "https://assets6.cdnhop.com/contents/videos_screenshots/886000/886312/320x180/1.jpg", "HereXXX 18:44"], ["https://kissjav.li/video/879779/꽃니밍-노모-자료모음-korean-bj-002-korean-porn-vip/", "꽃니밍 노모 자료모음 korean bj 002 korean porn vip", "https://assets6.cdnhop.com/contents/videos_screenshots/879000/879779/320x180/1.jpg", "HereXXX 7:02"], ["https://kissjav.li/video/867626/유백설-362540-korean-porn-vip-korean-bj/", "유백설 362540 korean porn vip korean bj", "https://assets6.cdnhop.com/contents/videos_screenshots/867000/867626/320x180/1.jpg", "HereXXX 30:17"], ["https://kissjav.li/video/866375/bj바다-종방-korean-porn-vip-korean-bj/", "BJ바다 종방 korean porn vip korean bj", "https://assets6.cdnhop.com/contents/videos_screenshots/866000/866375/320x180/1.jpg", "HereXXX 5:36"], ["https://kissjav.li/video/859633/장주영상-신작-korean-porn-vip-korean-bj/", "장주영상 신작 korean porn vip korean bj", "https://assets6.cdnhop.com/contents/videos_screenshots/859000/859633/320x180/1.jpg", "HereXXX 3:40"]]  # 165s34:HereXXX预置首屏韩国BJ真条目(详情+海报实测200),冷进秒出不空组
    def _her_preset_page(self):
        _items = [list(i) + ["her|all"] for i in self.HER_PRESET]
        _lst = self._preset_items(_items, limit=8, wait=1.8)  # 165s37:新站首屏海报等齐不整页黑
        if _lst:
            Spider._group_pick["group|site:her"] = "her|all"
            self._seed_pool("her|all", _items); self._align_pool("her|all", _lst)
            return {"list": _lst, "page": 1, "pagecount": 99999, "limit": 8, "total": 999999}
        return None
    def _her_fetch(self, url, timeout=4):
        # 165s34:单路先抓控制频率,官网偶发断连才双路竞速兜底,不抢前面站海报带宽(懒加载)
        text = self._fetch(url, "https://kissjav.li/", ua=self.DUA, timeout=timeout, tries=1, minlen=2000)
        if not text or "/video/" not in text:
            text = self._fetch_race(url, "https://kissjav.li/", marker="/video/", minlen=2000, ua=self.DUA, n=2, timeout=min(timeout, 3))
        return text or ""
    def _parse_her(self, page_html):
        items, seen = [], set()
        for m in re.finditer(r'<a href="(https://kissjav\.li/video/[^"]+)" title="([^"]*)"\s*>(.*?)</a>', page_html or "", re.S):
            href, title, b = m.group(1), self._clean(m.group(2)), m.group(3)
            if href in seen or not title:
                continue
            _tl = title.lower()
            if any(w in _tl for w in self.BLOCK_WORDS) or any(w in _tl for w in ("underage", "minor", "child", "kid", "loli", "shota", "未成年", "幼女", "小学生", "中学生", "jk ", "j.k")):
                continue  # 165s34:未成年/擦边标题剔掉只成年
            img = re.search(r'data-original="([^"]+)"', b)
            pic = img.group(1).replace("&amp;", "&") if img else ""
            if pic.startswith("//"):
                pic = "https:" + pic
            dur = re.search(r'class="time">([^<]+)<', b)
            seen.add(href)
            items.append({"vod_id": href, "vod_name": title, "vod_pic": pic,
                          "vod_remarks": ("HereXXX " + (dur.group(1).strip() if dur else "")).strip()})
            if len(items) >= 60:
                break
        return items
    def _her_list(self, page, path):
        # 165s34:官网11分类全+翻页到尾(/categories/<slug>/<page>/实测第2页30条新货),ALL=首页/latest=最新每天更新
        path = (path or "all").strip("/")
        if path == "all":
            url = "https://kissjav.li/" if page <= 1 else "https://kissjav.li/latest-updates/%d/" % page
        elif path == "latest":
            url = "https://kissjav.li/latest-updates/" if page <= 1 else "https://kissjav.li/latest-updates/%d/" % page
        else:
            url = "https://kissjav.li/categories/%s/" % path
            if page > 1:
                url += "%d/" % page
        return self._parse_her(self._her_fetch(url, timeout=3))
    def _her_search(self, key, page=1):
        if not (key or "").strip():
            return []
        url = "https://kissjav.li/search/%s/" % quote(key.strip())
        if page > 1:
            url += "%d/" % page
        text, _f, _st = self._fetch_full(url, "https://kissjav.li/", ua=self.DUA, timeout=3.5, session_idx=9)
        return self._parse_her(text or "")
    def _her_play(self, page, quality):
        # 165s37:韩文URL先quote+同session带cookie抽链跟302,旧版race抓页共享session跟链cookie对不上502撞11秒parse=1
        import base64 as _b64
        page = quote(page, safe=":/?&=%")
        for _try in range(2):
            try:
                sess = self._session(new=True)
                r = sess.get(page, headers={"User-Agent": self.DUA, "Referer": "https://kissjav.li/"},
                             timeout=(3, 8))
                m = re.search(r"video_url:\s*'([^']+)'", r.text or "")
                if not m:
                    continue
                try:
                    url = _b64.b64decode(m.group(1)).decode()
                except Exception:
                    url = m.group(1)
                if "get_file" not in url:
                    continue
                rr = sess.get(url, headers={"User-Agent": self.DUA, "Referer": page},
                              timeout=(3, 8), allow_redirects=False, stream=True)
                loc = rr.headers.get("Location") or ""
                rr.close()
                if loc.startswith("http"):
                    return loc
                if rr.status_code in (200, 206):
                    return url
            except Exception:
                continue
        return ""
    EPM_PRESET = [['https://www.eporner.com/video-GZgVqXMtqcO/asian-massage/', 'Asian Massage', 'https://static-ca-cdn.eporner.com/thumbs/static4/1/12/125/12550663/10_240.jpg', 'Eporner 31:38'], ['https://www.eporner.com/video-q2aE4CPuHLH/kuru-shichisei-s-exciting-young-asian-massage-ends-with-intense-pleasure-filled-sex-scene/', "Kuru Shichisei's Exciting Young Asian Massage Ends With Intense Pleasure-Filled Sex Scene", 'https://static-ca-cdn.eporner.com/thumbs/static4/1/16/163/16326371/9_240.jpg', 'Eporner 8:12'], ['https://www.eporner.com/video-G4xkuYZkD8q/amp-long-hair-girl/', 'AMP - Long Hair Girl', 'https://static-ca-cdn.eporner.com/thumbs/static4/1/12/124/12489336/2_240.jpg', 'Eporner 23:01'], ['https://www.eporner.com/video-1rOwsG43pgs/sexy-thai-masseuse-provide-full-service/', 'Sexy Thai Masseuse Provide Full Service', 'https://static-ca-cdn.eporner.com/thumbs/static4/7/74/740/7407414/8_240.jpg', 'Eporner 4:12'], ['https://www.eporner.com/video-92a13qVHFOy/real-and-unscripted-happy-ending-at-a-massage-parlor/', 'Real And Unscripted Happy Ending At A Massage Parlor', 'https://static-ca-cdn.eporner.com/thumbs/static4/1/19/191/19144413/8_240.jpg', 'Eporner 11:34'], ['https://www.eporner.com/video-grFx1V9ybXh/blowjob-bar-thailand/', 'Blowjob Bar Thailand', 'https://static-ca-cdn.eporner.com/thumbs/static4/4/41/417/4178830/1_240.jpg', 'Eporner 8:51'], ['https://www.eporner.com/video-x428x3fD9EP/maria-nagai-your-favorite-neighbor-3/', 'Maria Nagai: Your Favorite Neighbor 3', 'https://static-ca-cdn.eporner.com/thumbs/static4/1/19/194/19464267/2_240.jpg', 'Eporner 126:30'], ['https://www.eporner.com/video-WlObEt2SkmX/wax-and-handjob-at-asian-massage-parlor-8/', 'Wax And Handjob At Asian Massage Parlor 8', 'https://static-ca-cdn.eporner.com/thumbs/static4/1/15/151/15102917/12_240.jpg', 'Eporner 2:52'], ['https://www.eporner.com/video-6IFQXImDvIh/kinky-asian-massage-intense-creampie-with-aya-mikami/', 'Kinky Asian Massage Intense Creampie With Aya Mikami!', 'https://static-ca-cdn.eporner.com/thumbs/static4/1/17/176/17650232/13_240.jpg', 'Eporner 7:36'], ['https://www.eporner.com/video-Q1GpJDhlhvb/thai-massage-handjob/', 'Thai Massage Handjob', 'https://static-ca-cdn.eporner.com/thumbs/static4/1/13/132/13264092/8_240.jpg', 'Eporner 3:34'], ['https://www.eporner.com/video-4YdxrX0CAZp/s7n8i7s-ltx-decensored/', 'S7N8I7S LTX Decensored - Shion Utsunomiya', 'https://static-ca-cdn.eporner.com/thumbs/static4/1/10/109/10969489/5_240.jpg', 'Eporner 165:24'], ['https://www.eporner.com/video-xouSYt2BPVQ/all-girl-massage-friendly-massage-gets-naughty-between-two-hotties-french-subtitles/', 'ALL GIRL MASSAGE - Friendly Massage Gets Naughty Between Two Hotties FRENCH SUBTITLES - Lulu Chu', 'https://static-ca-cdn.eporner.com/thumbs/static4/1/12/126/12696390/7_240.jpg', 'Eporner 15:34'], ['https://www.eporner.com/video-f4AG1u4FgB8/jaye-summers-rina-ellis-oil-massage/', 'Jaye Summers Rina Ellis Oil Massage', 'https://static-ca-cdn.eporner.com/thumbs/static4/1/19/194/19467880/14_240.jpg', 'Eporner 6:28'], ['https://www.eporner.com/video-tTinzWxQrBc/wax-and-double-handjob-at-asian-massage-parlor-1/', 'Wax And Double Handjob At Asian Massage Parlor 1', 'https://static-ca-cdn.eporner.com/thumbs/static4/1/15/156/15603596/12_240.jpg', 'Eporner 2:07'], ['https://www.eporner.com/video-s28lQEgO6Oc/aya-mikami-asian-massage-creampie-porn-video/', 'Aya Mikami Asian Massage Creampie Porn Video', 'https://static-ca-cdn.eporner.com/thumbs/static4/1/18/186/18693560/13_240.jpg', 'Eporner 7:51']]  # 165s35:Eporner亚洲按摩预置首屏官网真条目海报实测200,冷进分组秒出不空组
    def _epm_preset_page(self):
        _items = [list(i) + ["epm|tag:asian-massage"] for i in self.EPM_PRESET]
        _lst = self._preset_items(_items, limit=8, wait=1.8)  # 165s37:新站首屏海报等齐不整页黑
        if _lst:
            Spider._group_pick["group|site:epm"] = "epm|tag:asian-massage"
            self._seed_pool("epm|tag:asian-massage", _items); self._align_pool("epm|tag:asian-massage", _lst)
            return {"list": _lst, "page": 1, "pagecount": 99999, "limit": 8, "total": 999999}
        return None
    def _parse_epm(self, page_html):
        # 165s35:官网卡片class="mb hdy"+链接/video-和/hd-porn/两种,旧_parse_tube只认mb+video-会漏4K/HD分类0条,自解析全抓
        items, seen = [], set()
        for card in re.split(r'<div class="mb(?:\s[^"]*)?" data-id=', page_html or "")[1:]:
            card = card[:3500]
            m = re.search(r'href="(/video-([A-Za-z0-9]+)/[^"]+/|/hd-porn/([A-Za-z0-9]+)/[^"]+/)"', card)
            if not m:
                continue
            href = "https://www.eporner.com" + m.group(1)
            if href in seen:
                continue
            tm = re.search(r'class="mbtit"><a[^>]*>([^<]+)</a>', card) or re.search(r'<img[^>]+alt="([^"]+)"', card)
            title = self._clean(tm.group(1)) if tm else ""
            if not title or any(w in title.lower() for w in self.BLOCK_WORDS):
                continue
            pic_m = re.search(r'<img[^>]+src="(https://[^"]+_240\.jpg)"', card)
            dur = re.search(r'class="mbtim"[^>]*>([\d:]+)<', card)
            qual = re.search(r'class="mvhdico"[^>]*><span>([^<]+)</span>', card)
            seen.add(href)
            items.append({"vod_id": href, "vod_name": title, "vod_pic": pic_m.group(1) if pic_m else "",
                          "vod_remarks": ("Eporner " + ((qual.group(1).strip() + " ") if qual else "") + (dur.group(1) if dur else "")).strip()})
            if len(items) >= 60:
                break
        return items
    def _epm_list(self, page, path):
        # 165s35:单路先抓控制频率不抢前面海报,空才双路竞速;tag/cat/all翻页到尾官网现抓自动更新
        path = (path or "tag:asian-massage").strip("/")
        if path == "all":
            url = "https://www.eporner.com/%d/" % page
        elif path.startswith("cat:"):
            url = "https://www.eporner.com/cat/%s/%d/" % (quote(path[4:]), page)
        elif path.startswith("tag:"):
            url = "https://www.eporner.com/tag/%s/%d/" % (quote(path[4:]), page)
        else:
            url = "https://www.eporner.com/tag/%s/%d/" % (quote(re.sub(r"\s+", "-", path.lower())), page)
        text = self._fetch_race(url, "https://www.eporner.com/", ua=self.UA, marker='mbimg', minlen=3000, n=2, timeout=3.5)  # 165s35:单路_fetch带marker会截断只出0-8条(4K实测0条),双路竞速抓全22条,懒加载进组才抓不抢前面
        items = self._parse_epm(text)
        return [v for v in items if not any(w in (v.get("vod_name") or "").lower() for w in ("underage", "minor", "child", "loli", "shota", "未成年", "幼女", "小学生", "中学生"))]
    def _epm_search(self, key, page=1):
        if not (key or "").strip():
            return []
        url = "https://www.eporner.com/search/%s/%d/" % (quote(key.strip()), page)
        text = self._fetch_race(url, "https://www.eporner.com/", ua=self.UA, marker='mbimg', minlen=3000, n=2, timeout=3.5)
        return self._parse_epm(text)
    YPM_PRESET = [['https://www.youporn.com/watch/103863931/', "Stepsister has fun with her brother's cock until he makes him cum", 'https://fi1-ph.ypncdn.com/videos/202403/02/448956731/original/(m=eGM68f)(mh=2xwdKP-dk67Pf9YY)0.jpg', 'YouPorn 18:09'], ['https://www.youporn.com/watch/190965301/', 'Date with Gorgeous Vietnamese and Become Happy Ending Night', 'https://fi1-ph.ypncdn.com/videos/202501/24/463636625/original/(m=eGM68f)(mh=AMBwIMy4h7UCzjva)0.jpg', 'YouPorn 28:15'], ['https://www.youporn.com/watch/191812201/', 'Big tits Asian creampie FULL VIDEO - Massage Rooms', 'https://fi1-ph.ypncdn.com/videos/202412/13/461820801/original/(m=eGM68f)(mh=tor8IOb8k6PMZfow)12.jpg', 'YouPorn 35:33'], ['https://www.youporn.com/watch/189599261/', 'MILF Kim Gives The Best Massage With Happy Endings', 'https://fi1-ph.ypncdn.com/videos/202406/06/453445472/original/(m=eGM68f)(mh=2l6pNuoFePScl-vl)11.jpg', 'YouPorn 09:57'], ['https://www.youporn.com/watch/189357001/', 'Chinese massage nice ending', 'https://fi1-ph.ypncdn.com/videos/202201/24/401832271/thumbs_56/(m=eGM68f)(mh=HJDNIc73lNEjS8XT)13.jpg', 'YouPorn 15:55'], ['https://www.youporn.com/watch/190030901/', 'Beautiful Asian Massage Student at UCLA Falls in Love With Big Hard Cock - Mina Luxx - Brad Newman', 'https://fi1-ph.ypncdn.com/videos/202406/15/453842731/original/(m=eGM68f)(mh=4vKkh_Cb3SOaux2I)3.jpg', 'YouPorn 15:24'], ['https://www.youporn.com/watch/190557481/', 'Indian Massage for Desi Girl by Rough Horny Men ( Hindi Drama )', 'https://fi1-ph.ypncdn.com/videos/202406/21/454143981/thumbs_49/(m=eGM68f)(mh=vZhdbjA0AZzQV9xo)2.jpg', 'YouPorn 14:12'], ['https://www.youporn.com/watch/190850331/', 'Fake masseur gives unexpected orgasms to SPA clients', 'https://fi1-ph.ypncdn.com/videos/202409/27/458334951/original/(m=eGM68f)(mh=Tvx0lesWNop_S8MR)0.jpg', 'YouPorn 16:09'], ['https://www.youporn.com/watch/190009761/', 'KINKY SPA - Kimmy Kimm Uses Her Seductive Nature To Lure People In Her Newly Open Massage Spa', 'https://fi1-ph.ypncdn.com/videos/202408/23/456848461/original/(m=eGM68f)(mh=JQAvBuItBkjAmObY)0.jpg', 'YouPorn 15:30'], ['https://www.youporn.com/watch/103016011/', 'real masseuse gets fucked after making me hard - Unlimited Orgasm', 'https://fi1-ph.ypncdn.com/videos/202309/26/440134751/original/(m=eGM68f)(mh=0S6_bB22ZoUm-GzQ)0.jpg', 'YouPorn 56:34'], ['https://www.youporn.com/watch/190924531/', 'Lagi rame Selebgram IG di entot tukang pijat panggilan', 'https://fi1-ph.ypncdn.com/videos/202404/19/451286771/original/(m=eGM68f)(mh=s9YSeATRGdARwuA6)0.jpg', 'YouPorn 13:33'], ['https://www.youporn.com/watch/206476901/', 'ALL I NEED IS A GOOD SEX TO RELIEVE ALL MY STRESS AWAY (HAPPY ENDING MASSAGE IS DAMN GOOD)- MSBREEWC', 'https://fi1-ph.ypncdn.com/videos/202410/24/459572941/original/(m=eGM68f)(mh=w1xAaVnW5TLQA6Dp)12.jpg', 'YouPorn 18:04'], ['https://www.youporn.com/watch/214222721/', 'New asian massage with happy ending in massage parlor', 'https://pix-cdn77.ypncdn.com/c6371/videos/202603/08/41445595/original_41445595.mp4/plain/rs:fit:416:234/vts:844?hash=0A43_g1jEPkbzcCkRNsV9cr-IK4=&validto=1798644256', 'YouPorn 18:46'], ['https://www.youporn.com/watch/17139097/thai-massage-with-masseuse-filming-happy-ending/', 'Thai massage with masseuse filming happy ending', 'https://fi1-ph.ypncdn.com/videos/202305/22/432052081/thumbs_15/(m=eGM68f)(mh=Lrj7KptcLS-OpQvn)16.jpg', 'YouPorn 13:50'], ['https://www.youporn.com/watch/264310661/', 'Gresaids x Msbreewc - Lesbian Massage turn into face-sitting and Scissors', 'https://pix-cdn77.ypncdn.com/c6371/videos/202608/07/58183505/original_58183505.mp4/plain/rs:fit:416:234/vts:360?hash=c9FLc-6S_VyAlNH1md8ij5JTTpw=&validto=1798644256', 'YouPorn 08:01'], ['https://www.youporn.com/watch/191020251/', 'Dukun Kampung Pasang Susuk Pasien Malah Di Entot Ke enakan', 'https://fi1-ph.ypncdn.com/videos/202404/06/450705771/original/(m=eGM68f)(mh=4Y51zq_qAaVCbctx)2.jpg', 'YouPorn 14:21']]  # 165s37:Youporn亚洲按摩预置刷新签名海报
    def _ypm_preset_page(self):
        _items = [list(i) + ["ypm|search:asian massage"] for i in self.YPM_PRESET]
        _lst = self._preset_items(_items, limit=8, wait=1.8)  # 165s37:新站首屏海报等齐不整页黑
        if _lst:
            Spider._group_pick["group|site:ypm"] = "ypm|search:asian massage"
            self._seed_pool("ypm|search:asian massage", _items); self._align_pool("ypm|search:asian massage", _lst)
            return {"list": _lst, "page": 1, "pagecount": 99999, "limit": 8, "total": 999999}
        return None
    def _ypm_list(self, page, path):
        # 165s35:官网现抓翻页到尾,search/category/all,懒加载不抢前面海报
        path = (path or "search:asian massage").strip("/")
        if path == "all":
            return self._tube_list("youporn", page, None)
        if path.startswith("search:"):
            return self._tube_list("youporn", page, path[7:])
        return self._tube_list("youporn", page, path)
    def _ypm_search(self, key, page=1):
        return self._tube_list("youporn", page, key) if (key or "").strip() else []
    def _yp_play(self, page, quality):
        # 165s35:起播快,watch大页+embed小页双路竞速先出m3u8者胜,按官网真档选1080>720>480无则最高真档
        import threading as _th
        _idm = re.search(r"/watch/(\d+)", page or "")
        _urls = [page] + (["https://www.youporn.com/embed/" + _idm.group(1)] if _idm else [])
        _out = [""]
        _ev = _th.Event()
        def _one(_u):
            try:
                _t = self._fetch(_u, "https://www.youporn.com/", ua=self.UA, timeout=3, tries=1, minlen=2000)
                _t = (_t or "").replace("\\/", "/").replace("&amp;", "&")
                _found = [x.split(" ")[0].strip("\"'") for x in re.findall(r"[\"'](https?://[^\"']+\.m3u8[^\"']*)[\"']", _t)]
                _found = [x for x in _found if "preview" not in x.lower() and "trailer" not in x.lower()]
                if not _found:
                    return
                def _h(_x):
                    _m = re.search(r"(2160|1440|1080|720|540|480|360)P", _x)
                    return int(_m.group(1)) if _m else 0
                try:
                    _want = int(quality)
                except Exception:
                    _want = 1080
                _exact = [x for x in _found if _h(x) == _want]
                _below = [( _h(x), x) for x in _found if 0 < _h(x) < _want]
                _above = [(_h(x), x) for x in _found if _h(x) > _want]
                _pick = _exact[0] if _exact else (max(_below)[1] if _below else (min(_above)[1] if _above else _found[0]))
                if not _out[0]:
                    _out[0] = _pick; _ev.set()
            except Exception:
                pass
        _ths = [_th.Thread(target=_one, args=(_u,), daemon=True) for _u in _urls]
        for _t in _ths: _t.start()
        _ev.wait(3.2)
        return _out[0]
    BJAV_PRESET = [["https://thebjav.com/2026/12/30/bj%ec%9b%90%eb%84%a4%ec%9d%b4%ec%85%98-one666-26113072/", "BJ원네이션-one666-26113072", "https://thebjav.com/wp-content/uploads/2026/12/thumb_x6tebqt0l811-640x360.jpg", "TheBJAV"], ["https://thebjav.com/2026/12/30/bj%ec%9b%90%eb%84%a4%ec%9d%b4%ec%85%98-one666-26113071/", "BJ원네이션-one666-26113071", "https://thebjav.com/wp-content/uploads/2026/12/thumb_2p1wte0l9dzp-640x360.jpg", "TheBJAV"], ["https://thebjav.com/2026/12/30/bj%ec%9b%90%eb%84%a4%ec%9d%b4%ec%85%98-one666-26113070/", "BJ원네이션-one666-26113070", "https://thebjav.com/wp-content/uploads/2026/12/thumb_dqlkc80xgt3u-640x360.jpg", "TheBJAV"], ["https://thebjav.com/2026/12/30/bj%ec%9b%90%eb%84%a4%ec%9d%b4%ec%85%98-one666-26113069/", "BJ원네이션-one666-26113069", "https://thebjav.com/wp-content/uploads/2026/12/thumb_glf7kco098jy-640x360.jpg", "TheBJAV"], ["https://thebjav.com/2026/12/30/bj%ec%9b%90%eb%84%a4%ec%9d%b4%ec%85%98-one666-26113068/", "BJ원네이션-one666-26113068", "https://thebjav.com/wp-content/uploads/2026/12/thumb_8j89ckv6y32m-640x360.jpg", "TheBJAV"], ["https://thebjav.com/2026/12/30/bj%ec%9b%90%eb%84%a4%ec%9d%b4%ec%85%98-one666-26113067/", "BJ원네이션-one666-26113067", "https://thebjav.com/wp-content/uploads/2026/12/thumb_umho6wbiq1n6-640x360.jpg", "TheBJAV"], ["https://thebjav.com/2026/12/30/bj%ec%9b%90%eb%84%a4%ec%9d%b4%ec%85%98-one666-26113066/", "BJ원네이션-one666-26113066", "https://thebjav.com/wp-content/uploads/2026/12/thumb_u3rltsz2md8e-640x360.jpg", "TheBJAV"], ["https://thebjav.com/2026/12/30/bj%ec%9b%90%eb%84%a4%ec%9d%b4%ec%85%98-one666-26113065/", "BJ원네이션-one666-26113065", "https://thebjav.com/wp-content/uploads/2026/12/thumb_cj10dr9672hx-640x360.jpg", "TheBJAV"], ["https://thebjav.com/2026/12/30/bj%ec%9b%90%eb%84%a4%ec%9d%b4%ec%85%98-one666-26113064/", "BJ원네이션-one666-26113064", "https://thebjav.com/wp-content/uploads/2026/12/thumb_z19371fmqq9k-640x360.jpg", "TheBJAV"], ["https://thebjav.com/2026/12/30/bj%ec%9b%90%eb%84%a4%ec%9d%b4%ec%85%98-one666-26113063/", "BJ원네이션-one666-26113063", "https://thebjav.com/wp-content/uploads/2026/12/thumb_5mz1yjmt3bhi-640x360.jpg", "TheBJAV"], ["https://thebjav.com/2026/12/30/bj%ec%9b%90%eb%84%a4%ec%9d%b4%ec%85%98-one666-26113062/", "BJ원네이션-one666-26113062", "https://thebjav.com/wp-content/uploads/2026/12/thumb_mxlur8xh4rjk-640x360.jpg", "TheBJAV"], ["https://thebjav.com/2026/12/30/bj%ed%8c%ac%eb%8d%94%ed%81%b4%eb%9e%98%ec%8a%a4-pandaclass-26113061/", "BJ팬더클래스-pandaclass-26113061", "https://thebjav.com/wp-content/uploads/2026/12/thumb_a32co40nmook-640x360.jpg", "TheBJAV"], ["https://thebjav.com/2026/12/30/bj%ed%8c%ac%eb%8d%94%ed%81%b4%eb%9e%98%ec%8a%a4-pandaclass-26113060/", "BJ팬더클래스-pandaclass-26113060", "https://thebjav.com/wp-content/uploads/2026/12/thumb_ohxdam8vyggo-640x360.jpg", "TheBJAV"], ["https://thebjav.com/2026/12/30/bj%ed%8c%ac%eb%8d%94%ed%81%b4%eb%9e%98%ec%8a%a4-pandaclass-26113059/", "BJ팬더클래스-pandaclass-26113059", "https://thebjav.com/wp-content/uploads/2026/12/thumb_iipl70x2kge3-640x360.jpg", "TheBJAV"], ["https://thebjav.com/2026/12/30/bj%ed%8c%ac%eb%8d%94%ed%81%b4%eb%9e%98%ec%8a%a4-pandaclass-26113058/", "BJ팬더클래스-pandaclass-26113058", "https://thebjav.com/wp-content/uploads/2026/12/thumb_e7r1n1hrse6m-640x360.jpg", "TheBJAV"], ["https://thebjav.com/2026/12/30/bj%ed%8c%ac%eb%8d%94%ed%81%b4%eb%9e%98%ec%8a%a4-pandaclass-26113057/", "BJ팬더클래스-pandaclass-26113057", "https://thebjav.com/wp-content/uploads/2026/12/thumb_iumjhnagbtu5-640x360.jpg", "TheBJAV"]]  # 165s33:TheBJAV预置首屏官网最新真条目(详情+海报实测200),冷进分组秒出不空组
    def _bjav_preset_page(self):
        _items = [list(i) + ["bjav|all"] for i in self.BJAV_PRESET]
        _lst = self._preset_items(_items, limit=8, wait=1.8)  # 165s37:新站首屏海报等齐不整页黑
        if _lst:
            Spider._group_pick["group|site:bjav"] = "bjav|all"
            self._seed_pool("bjav|all", _items); self._align_pool("bjav|all", _lst)
            return {"list": _lst, "page": 1, "pagecount": 999, "limit": 8, "total": 999999}
        return None
    def _bjav_fetch(self, url, timeout=4):
        # 165s33:单路先抓控制频率别招429/人机验证,失败才双路竞速兜底
        text = self._fetch(url, "https://thebjav.com/", ua=self.DUA, timeout=timeout, tries=1, minlen=2000)
        if not text or "<article" not in text:
            text = self._fetch_race(url, "https://thebjav.com/", marker="<article", minlen=2000, ua=self.DUA, n=2, timeout=min(timeout, 3))
        return text or ""
    def _parse_bjav(self, page_html):
        items, seen = [], set()
        for a in re.findall(r"<article.*?</article>", page_html or "", re.S):
            m = re.search(r'<a href="(https://thebjav\.com/\d{4}/[^"]+)" title="([^"]*)"', a)
            if not m:
                continue
            url, title = m.group(1), self._clean(m.group(2))
            if url in seen or not title or any(w in title.lower() for w in self.BLOCK_WORDS):
                continue
            img = re.search(r'data-main-thumb="([^"]+)"', a) or re.search(r'<img[^>]+src="([^"]+)"', a)
            pic = (img.group(1).strip().replace("&amp;", "&") if img else "")
            seen.add(url)
            items.append({"vod_id": url, "vod_name": title, "vod_pic": pic,
                          "vod_remarks": "TheBJAV"})
            if len(items) >= 60:
                break
        return items
    def _bjav_list(self, page, path):
        # 165s33:官网分类全部+翻页到尾:全部/韩国BJ约66483条3324页,分类页20-26条/页实测
        path = (path or "all").strip("/")
        if path == "all":
            url = "https://thebjav.com/" if page <= 1 else "https://thebjav.com/page/%d/" % page
        elif path in ("latest", "popular"):
            f = "latest" if path == "latest" else "most-viewed"
            url = "https://thebjav.com/?filter=" + f if page <= 1 else "https://thebjav.com/page/%d/?filter=%s" % (page, f)
        elif path == "korean-amateur":
            url = "https://thebjav.com/category/korean-amateur/"
            if page > 1:
                url += "page/%d/" % page
        else:
            url = "https://thebjav.com/category/korean-bj/%s/" % path
            if page > 1:
                url += "page/%d/" % page
        return self._parse_bjav(self._bjav_fetch(url, timeout=3))
    def _bjav_search(self, key, page=1):
        if not (key or "").strip():
            return []
        url = "https://thebjav.com/?s=" + quote(key.strip())
        if page > 1:
            url = "https://thebjav.com/page/%d/?s=%s" % (page, quote(key.strip()))
        text, _f, _st = self._fetch_full(url, "https://thebjav.com/", ua=self.DUA, timeout=3.5, session_idx=8)
        return self._parse_bjav(text or "")
    _bjav_states = {}
    _bjav_exec = None
    _bjav_warm = {}
    def _bjav_state(self, master):
        key = hashlib.md5((master or "").encode()).hexdigest()[:16]
        st = Spider._bjav_states.get(key)
        if st is None:
            import threading
            st = {"key": key, "master": master, "segs": {}, "cache": {}, "inflight": {},
                  "lock": threading.Lock(), "pl_lock": threading.Lock(), "bytes": 0,
                  "at": time.time(), "head": {}, "playlists": {}, "master_pl": ""}
            if len(Spider._bjav_states) >= 4:
                for k in list(Spider._bjav_states)[:2]:
                    Spider._bjav_states.pop(k, None)
            Spider._bjav_states[key] = st
        return st
    def _bjav_parse_track(self, text, base):
        segs, pending = [], None
        for line in (text or "").splitlines():
            ls = line.strip()
            mb = re.match(r"#EXT-X-BYTERANGE:(\d+)(?:@(\d+))?", ls)
            if mb:
                pending = (int(mb.group(2) or 0), int(mb.group(1)))
            elif ls and not ls.startswith("#"):
                off, ln = pending or (0, 0)
                segs.append((urljoin(base, ls), off, ln))
                pending = None
        return segs
    def _bjav_master(self, master):
        st = self._bjav_state(master)
        with st["pl_lock"]:
            if st.get("master_pl"):
                return st["master_pl"]
            text = self._fetch(master, "https://embedorigin.cc/", ua=self.DUA, timeout=4, tries=1, minlen=50)
            if "#EXTM3U" not in (text or ""):
                return ""
            proxy = self._proxy_base(); sep = "&" if "?" in proxy else "?"
            def _pl_url(track):
                return "%s%surl=%s&type=bjavpl&k=%s&t=%s" % (proxy, sep, quote(base64.b64encode(master.encode()).decode()), st["key"], track)
            out, variant = [], ""
            for line in text.splitlines():
                ls = line.strip()
                if 'URI="' in line:
                    out.append(re.sub(r'URI="[^"]+"', 'URI="%s"' % _pl_url("a"), line))
                    m = re.search(r'URI="([^"]+)"', line)
                    st["audio_url"] = urljoin(master, m.group(1)) if m else ""
                elif ls and not ls.startswith("#"):
                    variant = urljoin(master, ls)
                    out.append(_pl_url("v"))
                else:
                    out.append(line)
            st["video_url"] = variant
            # 音视频两轨播放列表并行抓,起播少等一跳
            try:
                from concurrent.futures import ThreadPoolExecutor
                ex = ThreadPoolExecutor(max_workers=2)
                futs = {t: ex.submit(self._bjav_track_playlist, st, t) for t in ("v", "a")}
                for t, f in futs.items():
                    try:
                        f.result(timeout=6)
                    except Exception:
                        pass
                ex.shutdown(wait=False, cancel_futures=True)
            except Exception:
                pass
            if not st["segs"].get("v"):
                return ""
            st["master_pl"] = "\n".join(out)
            if not getattr(getattr(Spider, '_tls', None), 'bg_resolve', False):  # 165s36:后台不预取音视频分片
                self._bjav_prefetch(st, "v", 0, 8)
                self._bjav_prefetch(st, "a", 0, 8)
            return st["master_pl"]
    def _bjav_track_playlist(self, st, track):
        if st["playlists"].get(track):
            return st["playlists"][track]
        url = st.get("video_url" if track == "v" else "audio_url") or ""
        if not url:
            # 冷状态(壳子直达分轨):先建master
            if not self._bjav_master(st["master"]):
                return ""
            return st["playlists"].get(track) or ""
        text = self._fetch(url, "https://embedorigin.cc/", ua=self.DUA, timeout=4, tries=1, minlen=200)
        if "#EXTM3U" not in (text or ""):
            return ""
        segs = self._bjav_parse_track(text, url)
        if not segs:
            return ""
        st["segs"][track] = segs
        proxy = self._proxy_base(); sep = "&" if "?" in proxy else "?"
        out, idx = [], 0
        for line in text.splitlines():
            ls = line.strip()
            if ls.startswith("#EXT-X-BYTERANGE"):
                continue  # 165s33:代理已剥PNG头只给TS分片,去掉字节范围防壳子再切
            if ls and not ls.startswith("#"):
                out.append("%s%surl=%s&type=bjavseg&k=%s&t=%s&i=%d" % (
                    proxy, sep, quote(base64.b64encode(st["master"].encode()).decode()), st["key"], track, idx))
                idx += 1
            else:
                out.append(line)
        st["playlists"][track] = "\n".join(out)
        return st["playlists"][track]
    def _bjav_seg_download(self, st, track, idx, hedge=False):
        # 165s33:分片是Google图床PNG头+TS字节范围,Range请求实测429,整片GET剥头;慢片双连接竞速
        import threading
        url, off, ln = st["segs"][track][idx]
        result = {}
        def _one(tag):
            try:
                r = self._session().get(url, headers={"User-Agent": self.DUA, "Referer": "https://embedorigin.cc/"},
                                        timeout=(2.5, 12), stream=True)
                if r.status_code != 200:
                    r.close(); return
                clen = int(r.headers.get("content-length") or 0)
                chunks, total, t0 = [], 0, time.time()
                for chunk in r.iter_content(262144):
                    if result.get("data"):
                        r.close(); return
                    if not hedge and st.get("urgent") and st["urgent"] != (track, idx) and (not clen or total < clen * 0.7):
                        r.close(); return
                    if chunk:
                        chunks.append(chunk); total += len(chunk)
                        result[tag] = (total, clen, time.time() - t0)
                data = b"".join(chunks)
                if off and len(data) > off:
                    data = data[off:off + ln] if ln else data[off:]
                if len(data) > 1000:
                    result.setdefault("data", data)
            except Exception:
                pass
        th = threading.Thread(target=_one, args=("a",), daemon=True); th.start()
        hedged = False
        deadline = time.time() + (20 if hedge else 30)
        while time.time() < deadline:
            if result.get("data"):
                return result["data"]
            if not th.is_alive() and not hedged:
                break
            if hedge and not hedged:
                prog = result.get("a") or (0, 0, 0)
                if prog[2] > 4 and (not prog[1] or prog[0] < prog[1] * 0.15):
                    hedged = True
                    threading.Thread(target=_one, args=("b",), daemon=True).start()
            time.sleep(0.15)
        if result.get("data"):
            return result["data"]
        if not hedge:
            return self._bjav_seg_download(st, track, idx, hedge=True)
        return b""
    def _bjav_seg_fetch(self, st, track, idx, urgent=False):
        if idx < 0 or idx >= len(st.get("segs", {}).get(track) or []):
            return b""
        key = (track, idx)
        data = st["cache"].get(key) or b""
        if data:
            return data
        if urgent:
            st["urgent"] = key
        head = st["head"].get(track, 0)
        if not urgent and (idx < head - 2 or idx > head + 14):
            return b""
        with st["lock"]:
            ev = st["inflight"].get(key)
            if ev is None:
                import threading
                ev = threading.Event(); st["inflight"][key] = ev; owner = True
            else:
                owner = False
        if not owner:
            if urgent:
                if not ev.wait(3):
                    data = self._bjav_seg_download(st, track, idx, hedge=True)
                    if data:
                        with st["lock"]:
                            if key not in st["cache"]:
                                st["cache"][key] = data; st["bytes"] += len(data)
                        return data
                data = st["cache"].get(key) or b""
                if not data:
                    data = self._bjav_seg_download(st, track, idx, hedge=True)
                    if data:
                        with st["lock"]:
                            if key not in st["cache"]:
                                st["cache"][key] = data; st["bytes"] += len(data)
                return data
            ev.wait(20)
            return st["cache"].get(key) or b""
        try:
            data = self._bjav_seg_download(st, track, idx, hedge=urgent)
        except Exception:
            data = b""
        if data:
            with st["lock"]:
                if key not in st["cache"]:
                    st["cache"][key] = data; st["bytes"] += len(data)
                while st["bytes"] > 180 * 1024 * 1024 and len(st["cache"]) > 10:
                    far = max(st["cache"], key=lambda kk: abs(kk[1] - st["head"].get(kk[0], 0)))
                    if far == key:
                        break
                    st["bytes"] -= len(st["cache"].pop(far))
        with st["lock"]:
            st["inflight"].pop(key, None)
        if st.get("urgent") == key:
            st["urgent"] = None
        ev.set()
        return data
    def _bjav_prefetch(self, st, track, head, n=8):
        st["head"][track] = head
        if not st.get("segs", {}).get(track):
            return
        try:
            from concurrent.futures import ThreadPoolExecutor
            if Spider._bjav_exec is None:
                Spider._bjav_exec = ThreadPoolExecutor(max_workers=4)  # 165s33:音视频4路并行预取,太猛招429
            for i in range(head, min(len(st["segs"][track]), head + n)):
                if (track, i) not in st["cache"] and (track, i) not in st["inflight"]:
                    Spider._bjav_exec.submit(self._bjav_seg_fetch, st, track, i)
        except Exception:
            pass
    @staticmethod
    def _bjav_calc(t, f):
        # 165s33:embed签名函数每次随机形态,白名单算术解析(变量/imul/移位/异或/三目),不exec站方代码
        m = re.match(r"var ([A-Za-z_$][\w$]*)=(-?\d+),([A-Za-z_$][\w$]*)=0,([A-Za-z_$][\w$]*),([A-Za-z_$][\w$]*)=t\.length;for\(;\3<[^;]+;\3\+\+\)\{(.+)\}(.*)return \1\.toString\(36\)", f or "")
        if not m:
            return ""
        var, init, idx, ch, ln, body, tail = m.group(1), int(m.group(2)), m.group(3), m.group(4), m.group(5), m.group(6), m.group(7)
        def ev(expr, env):
            e = re.sub(r"Math\.imul\(([^,]+),(-?\d+)\)", r"((\1)*(\2))", expr.strip())
            e = re.sub(r">>>0$", "", e.strip()).replace(">>>", ">>")
            if "?" in e:
                q = e.find("?"); colon = e.rfind(":")
                cond = e[:q].strip("() "); a = e[q + 1:colon]; b = e[colon + 1:].strip()
                if b.endswith(")"):
                    b = b[:-1]
                e = "(%s if (%s) else %s)" % (a, cond, b)
            if not re.fullmatch(r"[0-9A-Za-z_$+\-*/%<>&^|() ]+", e):
                raise ValueError(e)
            return eval(e, {"__builtins__": {}}, env) & 0xffffffff
        s = init & 0xffffffff
        stmts = [x for x in body.split(";") if x.strip()]
        for i, c in enumerate(t):
            env = {var: s, idx: i, ch: ord(c), ln: len(t)}
            for st_ in stmts:
                if "charCodeAt" in st_:
                    continue
                mm = re.match(re.escape(var) + r"=(.+)$", st_.strip())
                if mm:
                    s = ev(mm.group(1), env); env[var] = s
        for st_ in [x for x in tail.split(";") if x.strip()]:
            mm = re.match(re.escape(var) + r"=(.+)$", st_.strip())
            if mm:
                s = ev(mm.group(1), {var: s, idx: len(t), ch: 0, ln: len(t)})
        digs = "0123456789abcdefghijklmnopqrstuvwxyz"; out = ""; x = s
        while x:
            out = digs[x % 36] + out; x //= 36
        return out or "0"
    def _bjav_so(self, text):
        m = re.search(r'id="so-play"[^>]*>(.*?)</script>', text or "", re.S)
        if not m:
            return {}
        try:
            return json.loads(html_lib.unescape(m.group(1)))
        except Exception:
            return {}
    def _bjav_embed(self, page):
        _ek = "bjavemb|" + page
        _hit = Spider._cache.get(_ek)
        if _hit and time.time() - _hit[0] < 1800:
            return _hit[1]
        text = self._fetch(page, "https://thebjav.com/", ua=self.DUA, timeout=3, tries=1, minlen=2000)
        if not text or "iframe" not in text:
            text = self._fetch_race(page, "https://thebjav.com/", marker="<iframe", minlen=2000, ua=self.DUA, n=2, timeout=3)
        embed = ""
        for m in re.finditer(r'<iframe[^>]+src="([^"]+)"', text or "", re.I):
            u = m.group(1).replace("&amp;", "&")
            if u.startswith("//"):
                u = "https:" + u
            if "embedorigin.cc/e/" in u or "streamtape.com/e/" in u:
                embed = u
                break
        if embed:
            self._cache_put(_ek, embed)
        return embed
    def _bjav_warm_run(self, page, slot):
        # 165s33:beat是站方广告门延迟实测6-12秒,预解析后台提前热,点开命中缓存秒开
        try:
            embed = self._bjav_embed(page)
            slot["embed"] = embed
            if not embed or "embedorigin.cc/e/" not in embed:
                return
            code = embed.rstrip("/").split("/")[-1].split("?")[0]
            slot["code"] = code
            text = self._fetch(embed, page, ua=self.DUA, timeout=4, tries=1, minlen=500)
            d = (self._bjav_so(text).get("data") or {})
            if d.get("hls"):
                slot["hls"] = d["hls"]; return
            if not d.get("ad"):
                return
            for _try in range(2):
                # 165s35:beat站方广告门单发实测4.8-15秒偶发20秒超时,2路并行beat先204者胜冷点播不再串行重试叠到38秒,预解析提前热
                import threading as _bt
                _bev = _bt.Event()
                def _beat_one(_n, _d=d):
                    try:
                        _br = self._session(new=True).post("https://embedorigin.cc/app/v1/play/%s/beat" % code,
                            json={"session": "bjav%d%d" % (int(time.time()), _n), "watched_sec": 0,
                                  "adblock": False, "ref": page, "pos": 0, "len": 0, "view": _d.get("view") or ""},
                            headers={"User-Agent": self.DUA, "Referer": embed, "Origin": "https://embedorigin.cc"},
                            timeout=(3, 18))
                        if _br.status_code in (200, 204):
                            _bev.set()
                    except Exception:
                        pass
                for _n in range(2):
                    _bt.Thread(target=_beat_one, args=(_n,), daemon=True).start()
                _bev.wait(7)
                if not _bev.is_set():
                    # 165s35:beat挂起时并行轮询签链,服务端已登记则提前出hls不等beat响应
                    _k0 = self._bjav_calc(d["ad"], d.get("f") or "")
                    if _k0:
                        from urllib.parse import urlencode as _ue
                        _q0 = _ue({"ref": page, "ad": d["ad"], "k": _k0})
                        for _pw in range(3):
                            _t0 = self._fetch("https://embedorigin.cc/e/%s?%s" % (code, _q0), page, ua=self.DUA, timeout=3, tries=1, minlen=500)
                            _d0 = (self._bjav_so(_t0).get("data") or {})
                            if _d0.get("hls"):
                                slot["hls"] = _d0["hls"]; return
                            if _bev.wait(3):
                                break
                _bev.wait(6)
                k = self._bjav_calc(d["ad"], d.get("f") or "")
                if not k:
                    return
                from urllib.parse import urlencode
                q = urlencode({"ref": page, "ad": d["ad"], "k": k})
                text2 = self._fetch("https://embedorigin.cc/e/%s?%s" % (code, q), page, ua=self.DUA, timeout=4, tries=1, minlen=500)
                d2 = (self._bjav_so(text2).get("data") or {})
                if d2.get("hls"):
                    slot["hls"] = d2["hls"]; return
                # 过期:换新embed页令牌再beat一轮
                text = self._fetch(embed, page, ua=self.DUA, timeout=4, tries=1, minlen=500)
                d = (self._bjav_so(text).get("data") or {})
                if d.get("hls"):
                    slot["hls"] = d["hls"]; return
                if not d.get("ad"):
                    return
        except Exception:
            pass
        finally:
            slot["event"].set()
    def _bjav_play(self, page, quality):
        smooth = str(quality) != "1080"
        _mk = "bjavm3u8|" + page
        _hit = Spider._cache.get(_mk)
        if _hit and time.time() - _hit[0] < 900:
            m3u8 = _hit[1]
        else:
            slot = Spider._bjav_warm.get(page)
            if slot is None or (slot["event"].is_set() and not slot.get("hls") and time.time() - slot.get("at", 0) > 120):
                import threading
                slot = {"event": threading.Event(), "hls": "", "embed": "", "at": time.time()}
                if len(Spider._bjav_warm) > 60:
                    for kk in list(Spider._bjav_warm)[:30]:
                        Spider._bjav_warm.pop(kk, None)
                Spider._bjav_warm[page] = slot
                threading.Thread(target=self._bjav_warm_run, args=(page, slot), daemon=True).start()
            slot["event"].wait(38)  # 165s34:beat重试最长约38秒,预解析热好则秒开
            m3u8 = slot.get("hls") or ""
            embed = slot.get("embed") or self._bjav_embed(page)
            if not m3u8 and embed and "streamtape.com/e/" in embed:
                return self._bjav_streamtape(embed, page, smooth)
            if not m3u8:
                return ""
            self._cache_put(_mk, m3u8)
        if not smooth:
            return m3u8
        try:
            import threading
            threading.Thread(target=self._bjav_master, args=(m3u8,), daemon=True).start()
        except Exception:
            pass
        proxy = self._proxy_base(); sep = "&" if "?" in proxy else "?"
        return "%s%surl=%s&type=bjav" % (proxy, sep, quote(base64.b64encode(m3u8.encode()).decode()))
    def _bjav_streamtape(self, embed, page, smooth):
        def _token(etext):
            vals = {}
            for m in re.finditer(r"getElementById\('(\w+)'\)\.innerHTML\s*=\s*['\"]([^'\"]*)['\"]\s*\+\s*(?:''\+\s*)?\('([^']+)'\)((?:\.substring\(\d+\))*)", etext or ""):
                _name, _prefix, _body, _subs = m.groups()
                _v = _body
                for _n in re.findall(r"substring\((\d+)\)", _subs):
                    _v = _v[int(_n):]
                vals[_name] = _prefix + _v
            link = vals.get("botlink") or vals.get("robotlink") or ""
            if link.startswith("//"):
                return "https:" + link + "&stream=1"
            if link.startswith("/"):
                return "https://streamtape.com" + link.replace("/streamtape.com/", "/") + "&stream=1"
            return link + "&stream=1" if link else ""
        if smooth:
            try:
                from concurrent.futures import ThreadPoolExecutor, as_completed
                urls = [embed, embed.replace("streamtape.com", "strtape.cloud"),
                        embed.replace("streamtape.com", "streamtape.to")]
                ex = ThreadPoolExecutor(max_workers=3)
                futs = [ex.submit(self._fetch_full, u, page, self.DUA, 3.0, None, None, False, i + 1)
                        for i, u in enumerate(urls)]
                try:
                    for f in as_completed(futs, timeout=3.6):
                        try:
                            link = _token(f.result()[0] or "")
                        except Exception:
                            link = ""
                        if link:
                            ex.shutdown(wait=False, cancel_futures=True)
                            return link
                except Exception:
                    pass
                ex.shutdown(wait=False, cancel_futures=True)
            except Exception:
                pass
        return _token(self._fetch(embed, page, ua=self.DUA, timeout=3.5, tries=1, minlen=500))
    SK_MIRRORS = ("mediatorvexa.pro", "financialmodeling.cfd", "businessanalytics.sbs",
                  "mediagorvexa.online", "streamnorvexa.xyz")  # 165s26:VidHide五镜像实测全通
    _sk_states = {}
    _sk_exec = None
    def _sk_expand(self, master):
        # 165s26:同一子域令牌换五镜像域名,分片路径不变,五路并行聚合9.7-17Mbps(单连接仅1.6Mbps低于码率卡顿根因)
        m = re.match(r"https://([^.]+)\.[^/]+(/.*)", master or "")
        if not m:
            return [master] if master else []
        return ["https://%s.%s%s" % (m.group(1), d, m.group(2)) for d in self.SK_MIRRORS]
    def _sk_construct(self, hls2):
        # 165s26:embed常只给hls2(本地403死链),用其srv参数构造hls3五镜像实测全200,165s25猎不到hls3就退死链是素人卡/播不了根因之一
        m = re.search(r"https://([^.]+)\.[^/]+/hls2/(\d+)/(\d+)/([^/]+)/master\.m3u8\?(.+)", hls2 or "")
        if not m:
            return []
        from urllib.parse import parse_qs
        srv = parse_qs(m.group(5)).get("srv", [""])[0]
        if not srv:
            return []
        return ["https://%s.%s/%s/hls3/%s/%s/%s/master.txt" % (m.group(1), d, srv, m.group(2), m.group(3), m.group(4))
                for d in self.SK_MIRRORS]
    def _sk_state(self, masters):
        key = hashlib.md5("|".join(masters).encode()).hexdigest()[:16]
        st = Spider._sk_states.get(key)
        if st is None:
            import threading
            st = {"key": key, "masters": list(masters), "segs": None, "cache": {},
                  "inflight": {}, "lock": threading.Lock(), "pl_lock": threading.Lock(),
                  "bytes": 0, "at": time.time(), "head": 0}  # 165s27:head=播放头,快进后旧预取自动作废不堵队列
            if len(Spider._sk_states) >= 4:
                for k in list(Spider._sk_states)[:2]:
                    Spider._sk_states.pop(k, None)
            Spider._sk_states[key] = st
        return st
    def _sk_variant_text(self, masters):
        # 165s26:variant路径固定index-v1-a1.txt,五镜像直达竞速省master一跳(单路master+variant串行3.5-7秒起播慢)
        def _direct(master):
            vurl = master.rsplit("/", 1)[0] + "/index-v1-a1.txt"
            vt, _f, _st = self._fetch_full(vurl, "https://sexkbj.top/", self.DUA, 3.5)
            return vt if "#EXTINF" in (vt or "") else ""
        def _via_master(master):
            mt, _f, _st = self._fetch_full(master, "https://sexkbj.top/", self.DUA, 3.0)
            if "#EXTINF" in (mt or ""):
                return mt
            if "#EXTM3U" not in (mt or ""):
                return ""
            for line in mt.splitlines():
                line = line.strip()
                if line and not line.startswith("#"):
                    vurl = line if line.startswith("http") else master.rsplit("/", 1)[0] + "/" + line.lstrip("/")
                    vt, _f2, _s2 = self._fetch_full(vurl, "https://sexkbj.top/", self.DUA, 3.0)
                    return vt if "#EXTINF" in (vt or "") else ""
            return ""
        for fn, budget in ((_direct, 4.0), (_via_master, 5.0)):
            try:
                from concurrent.futures import ThreadPoolExecutor, as_completed
                ex = ThreadPoolExecutor(max_workers=min(5, len(masters)))
                futs = [ex.submit(fn, m) for m in masters]
                try:
                    for f in as_completed(futs, timeout=budget):
                        try:
                            vt = f.result() or ""
                        except Exception:
                            vt = ""
                        if vt:
                            ex.shutdown(wait=False, cancel_futures=True)
                            return vt
                except Exception:
                    pass
                ex.shutdown(wait=False, cancel_futures=True)
            except Exception:
                pass
        return ""
    def _sk_seg_url(self, st, idx, mirror):
        path = st["segs"][idx]
        if path.startswith("http"):
            return re.sub(r"https://[^/]+", "https://" + mirror, path)
        return "https://" + mirror + (path if path.startswith("/") else "/" + path)
    def _sk_seg_one(self, st, idx, mirror, deadline=12, stop=None):
        # 165s27:慢滴水早掐——2秒不到200KB或4秒均速<90KB/s直接换镜像,不等18秒才发现卡
        sub = st["masters"][0].split("/")[2].split(".")[0]
        url = self._sk_seg_url(st, idx, "%s.%s" % (sub, mirror))
        try:
            r = self._race_session(10 + (idx + hash(mirror)) % 10).get(
                url, headers={"User-Agent": self.DUA, "Referer": "https://sexkbj.top/"},
                timeout=(2, 6), stream=True)
            if r.status_code != 200:
                r.close(); return b""
            clen = int(r.headers.get("content-length") or 0)
            chunks, total, t0 = [], 0, time.time()
            for chunk in r.iter_content(262144):
                if stop is not None and stop.is_set():
                    r.close(); return b""
                if chunk:
                    chunks.append(chunk); total += len(chunk)
                el = time.time() - t0
                if el > deadline:
                    break
                if el > 6.0 and total < 60000:
                    break  # 165s27:只掐真死连接,慢但在走的不掐(实测掐太狠全失败)
            r.close()
            data = b"".join(chunks)
            if len(data) > 10000 and (not clen or len(data) >= clen):
                return data
        except Exception:
            pass
        return b""
    def _sk_seg_chunked(self, st, idx, urgent=False):
        # 165s27:分片256KB分块五镜像并行下载拼装(Range实测206),单连接慢滴水靠并行聚合;
        # 起播/快进目标12路,普通预取6路不抢目标带宽
        sub = st["masters"][0].split("/")[2].split(".")[0]
        sizes = st.setdefault("sizes", {})
        total = sizes.get(idx, 0)
        if not total:
            for d in self.SK_MIRRORS:
                try:
                    r = self._race_session(20 + idx % 5).get(
                        self._sk_seg_url(st, idx, "%s.%s" % (sub, d)),
                        headers={"User-Agent": self.DUA, "Referer": "https://sexkbj.top/", "Range": "bytes=0-0"},
                        timeout=(3, 6))
                    cr = r.headers.get("content-range") or ""
                    if r.status_code == 206 and "/" in cr:
                        total = int(cr.rsplit("/", 1)[1]); sizes[idx] = total; break
                    if r.status_code == 200 and r.headers.get("content-length"):
                        total = int(r.headers["content-length"]); sizes[idx] = total; break
                except Exception:
                    continue
        if not total or total < 300000:
            return b""
        CH = 262144
        spans = [(a, min(total, a + CH) - 1) for a in range(0, total, CH)]
        import threading as _th
        if getattr(Spider, "_sk_chunk_sem", None) is None:
            Spider._sk_chunk_sem = _th.BoundedSemaphore(16)
            Spider._sk_chunk_sem_n = _th.BoundedSemaphore(7)
        def _chunk(args):
            n, (a, b) = args
            _sem_n = None if urgent else Spider._sk_chunk_sem_n
            if _sem_n is not None:
                _sem_n.acquire()
            Spider._sk_chunk_sem.acquire()
            try:
                return _chunk_inner(n, a, b)
            finally:
                Spider._sk_chunk_sem.release()
                if _sem_n is not None:
                    _sem_n.release()
        def _chunk_inner(n, a, b):
            for t in range(4):
                d = self.SK_MIRRORS[(idx + n + t) % len(self.SK_MIRRORS)]
                try:
                    rr = self._race_session(20 + (n + t) % 10).get(
                        self._sk_seg_url(st, idx, "%s.%s" % (sub, d)),
                        headers={"User-Agent": self.DUA, "Referer": "https://sexkbj.top/",
                                 "Range": "bytes=%d-%d" % (a, b)},
                        timeout=(3, 25))
                    if rr.status_code in (200, 206) and len(rr.content) == b - a + 1:
                        return n, rr.content
                    if rr.status_code == 200 and a == 0 and len(rr.content) == total:
                        return -1, rr.content
                except Exception:
                    continue
            return n, b""
        try:
            from concurrent.futures import ThreadPoolExecutor
            with ThreadPoolExecutor(max_workers=12 if urgent else 4) as ex:
                res = dict(ex.map(_chunk, enumerate(spans)))
            if -1 in res:
                return res[-1]
            if all(res.get(i) for i in range(len(spans))):
                data = b"".join(res[i] for i in range(len(spans)))
                if len(data) == total:
                    return data
        except Exception:
            pass
        return b""
    def _sk_seg_store(self, st, idx, data):
        with st["lock"]:
            if data and idx not in st["cache"]:
                st["cache"][idx] = data; st["bytes"] += len(data)
            _ev = st["inflight"].pop(idx, None)
        if _ev is not None:
            _ev.set()
        return st["cache"].get(idx) or data or b""
    def _sk_seg_fetch(self, st, idx, urgent=False):
        # 165s27:起播/快进目标分片三镜像并行竞速先完整者胜;普通预取单路+慢掐换镜像;
        # 快进后离播放头远的旧预取直接跳过,不占worker堵目标分片(快进卡根因)
        hit = st["cache"].get(idx)
        if hit:
            return hit
        head = st.get("head", 0)
        if not urgent and (idx < head - 1 or idx > head + 16):
            return self._sk_seg_store(st, idx, b"")
        if not urgent and idx > head + 2 and head not in st["cache"]:
            # 首分片/播放头分片没到手前远预取让路等3秒,不抢起播带宽(165s26首分片被9预取抢等20秒)
            _t0 = time.time()
            while time.time() - _t0 < 3.0 and head not in st["cache"] and st.get("head", 0) == head:
                time.sleep(0.1)
            if idx > st.get("head", 0) + 16:
                return self._sk_seg_store(st, idx, b"")
        order = [self.SK_MIRRORS[(idx + j) % len(self.SK_MIRRORS)] for j in range(len(self.SK_MIRRORS))]
        if urgent:
            _uset = st.setdefault("urgent", set())
            if idx in _uset:
                _ev = st["inflight"].get(idx)
                if _ev is not None:
                    _ev.wait(28)
                if idx in st["cache"]:
                    return st["cache"][idx]
            _uset.add(idx)
            try:
                data = self._sk_seg_chunked(st, idx, urgent=True)
            finally:
                _uset.discard(idx)
            if data:
                return self._sk_seg_store(st, idx, data)
            import threading
            stop = threading.Event(); got = []
            def _race(d):
                data = self._sk_seg_one(st, idx, d, deadline=14, stop=stop)
                if data and not stop.is_set():
                    got.append(data); stop.set()
            ths = [threading.Thread(target=_race, args=(d,), daemon=True) for d in order[:3]]
            for t in ths: t.start()
            for t in ths: t.join(15)
            if got:
                return self._sk_seg_store(st, idx, got[0])
            # 竞速全败再串行剩下镜像兜底
            for d in order[3:]:
                data = self._sk_seg_one(st, idx, d, deadline=12)
                if data:
                    return self._sk_seg_store(st, idx, data)
            return self._sk_seg_store(st, idx, b"")
        data = self._sk_seg_chunked(st, idx, urgent=False)
        if data:
            return self._sk_seg_store(st, idx, data)
        for d in order[:3]:
            if idx > st.get("head", 0) + 16 or idx < st.get("head", 0) - 1:
                break
            data = self._sk_seg_one(st, idx, d, deadline=20)
            if data:
                return self._sk_seg_store(st, idx, data)
        return self._sk_seg_store(st, idx, b"")
    def _sk_prefetch(self, st, start, count=8):
        # 165s27:播放头分片urgent竞速优先,后面11个并行预取;窗口加深12个保快进/持续播放
        if not st.get("segs"):
            return
        try:
            import threading
            st["head"] = start
            if Spider._sk_exec is None:
                from concurrent.futures import ThreadPoolExecutor
                Spider._sk_exec = ThreadPoolExecutor(max_workers=10)
            with st["lock"]:
                for k in list(st["cache"]):
                    if k < start - 2:
                        st["bytes"] -= len(st["cache"].pop(k))
                while st["bytes"] > 220 * 1024 * 1024 and st["cache"]:
                    _far = max(st["cache"], key=lambda k: abs(k - start))
                    if abs(_far - start) <= 4:
                        break
                    st["bytes"] -= len(st["cache"].pop(_far))
                todo = []
                for i in range(start, min(len(st["segs"]), start + count)):
                    if i not in st["cache"] and i not in st["inflight"]:
                        st["inflight"][i] = threading.Event()
                        todo.append(i)
            for n, i in enumerate(todo):
                Spider._sk_exec.submit(self._sk_seg_fetch, st, i, n == 0)
        except Exception:
            pass
    def _sk_playlist(self, masters):
        st = self._sk_state(masters)
        with st["pl_lock"]:
            return self._sk_playlist_locked(st, masters)
    def _sk_playlist_locked(self, st, masters):
        if not st.get("segs"):
            vt = self._sk_variant_text(masters)
            if not vt:
                return ""
            segs, out = [], []
            proxy = self._proxy_base()
            sep = "&" if "?" in proxy else "?"
            for line in vt.splitlines():
                ls = line.strip()
                if ls and not ls.startswith("#"):
                    idx = len(segs)
                    segs.append(ls)
                    out.append("%s%surl=%s&type=skseg&k=%s&i=%d" % (
                        proxy, sep, quote(base64.b64encode(masters[0].encode()).decode()), st["key"], idx))
                else:
                    out.append(line)
            if not segs:
                return ""
            st["segs"] = segs
            st["playlist"] = "\n".join(out)
            if not getattr(getattr(Spider, '_tls', None), 'bg_resolve', False):  # 165s36:后台不预取分片
                self._sk_prefetch(st, 0, 8)
        return st.get("playlist") or ""
    def _sk_warm(self, masters):
        if getattr(getattr(Spider, '_tls', None), 'bg_resolve', False):
            return  # 165s36:后台预解析不暖分片
        try:
            import threading
            threading.Thread(target=self._sk_playlist, args=(masters,), daemon=True).start()
        except Exception:
            pass
    def _sk_play(self, page, quality):
        # 165s26:BJ+素人两路都卡深攻。素人/Afreeca:构造hls3五镜像+本地代理并行预取分片(单连接1.6Mbps<码率2.7-4.25Mbps必卡,
        # 五镜像并行聚合9.7-17Mbps);BJ Streamtape单mp4无低档:详情缓存+embed三路竞速拿新鲜令牌+预解析命中。
        # 165s27:embed地址缓存30分钟+详情双路竞速,起播少抓一跳(旧串行抓详情最慢7秒)
        _ek = "skemb|" + page
        _ehit = Spider._cache.get(_ek)
        embed = _ehit[1] if _ehit and time.time() - _ehit[0] < 1800 else ""
        if not embed:
            text = self._fetch_race(page, "https://sexkbj.com/", marker="<iframe", minlen=2000, ua=self.DUA, n=2, timeout=3.0)
            emb = re.search(r'<iframe[^>]+src="([^"]+)"', text or "", re.I)
            if not emb:
                return ""
            embed = emb.group(1).replace("&amp;", "&")
            self._cache_put(_ek, embed)
        smooth = str(quality) != "1080"
        if "sexkbj.top/embed/" in embed:
            def _links(etext):
                found = {}
                for tt in [etext] + self._unpack_packed(etext):
                    for k in ("hls3", "hls4", "hls2"):
                        for mm in re.finditer(r'"%s"\s*:\s*"([^"]+)"' % k, tt or ""):
                            found[k] = mm.group(1).replace("\\/", "/")
                return found
            found = {}
            try:
                from concurrent.futures import ThreadPoolExecutor, as_completed
                ex = ThreadPoolExecutor(max_workers=3)
                futs = [ex.submit(self._fetch_full, embed, page, self.DUA, 3.0, None, None, False, i + 1)
                        for i in range(3)]
                try:
                    for f in as_completed(futs, timeout=3.6):
                        try:
                            fd = _links(f.result()[0] or "")
                        except Exception:
                            fd = {}
                        if fd:
                            found = fd
                            break
                except Exception:
                    pass
                ex.shutdown(wait=False, cancel_futures=True)
            except Exception:
                pass
            if not found:
                found = _links(self._fetch(embed, page, ua=self.DUA, timeout=3.5, tries=1, minlen=500))
            masters = []
            if found.get("hls3"):
                masters = self._sk_expand(found["hls3"])
            elif found.get("hls2"):
                masters = self._sk_construct(found["hls2"])
            if masters:
                if not smooth:
                    return masters[0]
                self._sk_warm(masters)
                proxy = self._proxy_base()
                sep = "&" if "?" in proxy else "?"
                return "%s%surl=%s&type=sk" % (proxy, sep,
                        quote(base64.b64encode("|".join(masters).encode()).decode()))
            if found.get("hls4"):
                return "https://sexkbj.top" + found["hls4"] if found["hls4"].startswith("/") else found["hls4"]
            if found.get("hls2"):
                return found["hls2"]
            return ""
        if "streamtape.com/e/" in embed:
            def _token(etext):
                vals = {}
                for m in re.finditer(r"getElementById\('(\w+)'\)\.innerHTML\s*=\s*['\"]([^'\"]*)['\"]\s*\+\s*(?:''\+\s*)?\('([^']+)'\)((?:\.substring\(\d+\))*)", etext or ""):
                    _name, _prefix, _body, _subs = m.groups()
                    _v = _body
                    for _n in re.findall(r'substring\((\d+)\)', _subs):
                        _v = _v[int(_n):]
                    vals[_name] = _prefix + _v
                link = vals.get("botlink") or vals.get("robotlink") or ""
                if link.startswith("//"):
                    return "https:" + link + "&stream=1"
                if link.startswith("/"):
                    return "https://streamtape.com" + link.replace("/streamtape.com/", "/") + "&stream=1"
                return link + "&stream=1" if link else ""
            if smooth:
                try:
                    from concurrent.futures import ThreadPoolExecutor, as_completed
                    urls = [embed, embed.replace("streamtape.com", "strtape.cloud"),
                            embed.replace("streamtape.com", "streamtape.to")]  # 165s27:BJ三域名竞速拿新鲜令牌
                    ex = ThreadPoolExecutor(max_workers=3)
                    futs = [ex.submit(self._fetch_full, u, page, self.DUA, 3.0, None, None, False, i + 1)
                            for i, u in enumerate(urls)]
                    try:
                        for f in as_completed(futs, timeout=3.6):
                            try:
                                link = _token(f.result()[0] or "")
                            except Exception:
                                link = ""
                            if link:
                                ex.shutdown(wait=False, cancel_futures=True)
                                return link
                    except Exception:
                        pass
                    ex.shutdown(wait=False, cancel_futures=True)
                except Exception:
                    pass
            return _token(self._fetch(embed, page, ua=self.DUA, timeout=3.5, tries=1, minlen=500))
        return ""
    def _wp_list(self, page, path):
        slug = (path or "teen").strip("/")
        url = "https://watchporn.to/categories/%s/" % slug
        if page > 1:
            url += "%d/" % page
        text = self._fetch_race(url, "https://watchporn.to/",
                                marker="/video/", ua=self.DUA, n=2, timeout=5)
        return self._parse_wp(text)
    def _wp_search(self, key):
        text = self._fetch("https://watchporn.to/search/?q=" + quote(key),
                           "https://watchporn.to/", marker="/video/",
                           ua=self.DUA, timeout=5, tries=2)
        return self._parse_wp(text)
    def _wp_play(self, page, quality):
        # get_file绑kt_acctoken cookie: 同session抓详情跟302拿zload终址, 裸给403;
        # 无后缀.mp4是gif占位陷阱只认_720p/_1080p真档(ffprobe验720=1280x720/1080=1920x1080);
        # 2路竞速先通先播, 偶发跳链超时不串行等6秒
        _vidm = re.search(r"/video/(\d+)/", page or "")
        _vid = _vidm.group(1) if _vidm else ""
        def _one():
            try:
                sess = self._session(new=True)
                r = sess.get(page, headers={"User-Agent": self.DUA,
                             "Referer": "https://watchporn.to/"}, timeout=(1.5, 3.5))
                text = (r.text or "").replace("\\/", "/").replace("&amp;", "&")
                files = sorted(set(re.findall(
                    r"https://watchporn\.to/get_file/[^\s\"']+_\d+p\.mp4/[^\s\"']*", text)))
                files = [u for u in files if not _vid or ("/" + _vid + "/") in u]
                if not files:
                    return ""
                pick = ""
                for want in self._want_order(quality):
                    cand = [u for u in files if "_%sp.mp4" % want in u]
                    if cand:
                        pick = cand[0]
                        break
                pick = pick or files[0]
                rr = sess.get(pick, headers={"User-Agent": self.DUA, "Referer": page},
                              timeout=(1.5, 3.5), stream=True, allow_redirects=False)
                loc, status = rr.headers.get("Location") or "", rr.status_code
                _ct = rr.headers.get("Content-Type") or ""
                rr.close()
                if loc.startswith("http"):
                    return loc + ("&x=.mp4" if "?" in loc else "?x=.mp4")
                if status in (200, 206) and "image" not in _ct:
                    return pick
            except Exception:
                pass
            return ""
        try:
            from concurrent.futures import ThreadPoolExecutor, as_completed
            ex = ThreadPoolExecutor(max_workers=2)
            futs = [ex.submit(_one) for _ in range(2)]
            try:
                for f in as_completed(futs, timeout=8):
                    u = f.result() or ""
                    if u:
                        ex.shutdown(wait=False, cancel_futures=True)
                        return u
            except Exception:
                pass
            ex.shutdown(wait=False, cancel_futures=True)
        except Exception:
            pass
        return _one()
    def _parse_hw(self, page_html):
        items, seen = [], set()
        pat = re.compile(
            r'slug:"((?:\\.|[^"\\])*)",title:"((?:\\.|[^"\\])*)",'
            r'thumbUrl:"(https://cdn\.hentaiworld\.tv/videos/[^"]+)"'
            r'(?:,thumbSmallUrl:"[^"]*")?(?:,thumbHeight:\d+)?'
            r'(?:,coverUrl:"[^"]*")?(?:,coverSmallUrl:"[^"]*")?'
            r'(?:,previewUrl:"[^"]*")?,durationSec:(\d+)'
            r'[^}]*?censored:(!0|!1|true|false)')
        for m in pat.finditer(page_html or ""):
            slug, raw_title, thumb, dur_s, cens = m.groups()
            if slug in seen:
                continue
            try:
                title = json.loads('"' + raw_title + '"')
            except Exception:
                title = raw_title
            title = self._clean(title)
            if not title or any(w in title.lower() for w in self.BLOCK_WORDS):
                continue
            seen.add(slug)
            _dir = re.search(r"/videos/([0-9a-f-]{36})/([0-9a-f]+)/", thumb)
            frag = ("%s/%s" % (_dir.group(1), _dir.group(2))) if _dir else ""
            sec = int(dur_s or 0)
            dur = ("%d:%02d:%02d" % (sec // 3600, sec % 3600 // 60, sec % 60)
                   if sec >= 3600 else "%d:%02d" % (sec // 60, sec % 60))
            rem = "HentaiWorld " + ("有码 " if cens in ("!0", "true") else "无码 ") + dur
            items.append({
                "vod_id": "https://hentaiworld.tv/videos/%s#%s" % (slug, frag),
                "vod_name": title, "vod_pic": thumb, "vod_remarks": rem})
            if len(items) >= 60:
                break
        return items
    def _hw_list(self, page, path):
        path = (path or "new-releases").strip("/")
        url = "https://hentaiworld.tv/" + path
        if page > 1:
            url += "?page=%d" % page
        text = self._fetch_race(url, "https://hentaiworld.tv/",
                                marker="thumbUrl", ua=self.DUA, n=2, timeout=5)
        return self._parse_hw(text)
    def _hw_search(self, key):
        text = self._fetch("https://hentaiworld.tv/search?q=" + quote(key),
                           "https://hentaiworld.tv/", marker="thumbUrl",
                           ua=self.DUA, timeout=5, tries=2)
        return self._parse_hw(text)
    def _hw_play(self, page, quality):
        # 海报目录零抽链：1080=video.mp4，720/480=hls/<档>/index.m3u8（真三档）。
        # CDN 验 Referer：错 Referer 403，播放头带 https://hentaiworld.tv/。
        frag = page.split("#", 1)[1] if "#" in (page or "") else ""
        m = re.match(r"([0-9a-f-]{36})/([0-9a-f]+)$", frag or "")
        if not m:
            text = self._fetch(page.split("#")[0], "https://hentaiworld.tv/",
                               marker="thumbUrl", ua=self.DUA, timeout=5, tries=2)
            tm = re.search(r'thumbUrl:"https://cdn\.hentaiworld\.tv/videos/'
                           r'([0-9a-f-]{36})/([0-9a-f]+)/', text or "")
            if not tm:
                return ""
            m = tm
        base = "https://cdn.hentaiworld.tv/videos/%s/%s" % (m.group(1), m.group(2))
        if quality == "1080":
            return base + "/video.mp4"
        if quality == "480":
            return base + "/hls/480p/index.m3u8"
        return base + "/hls/720p/index.m3u8"
    def _parse_mama_episodes(self, page_html):
        items, seen = [], set()
        for m in re.finditer(r'<article class="item se episodes[^"]*"[^>]*>(.*?)</article>', page_html or "", re.S):
            card = m.group(1)
            lm = re.search(r'href="(https://hentaimama\.io/episodes/([^"/]+)/)"', card)
            if not lm or lm.group(1) in seen:
                continue
            seen.add(lm.group(1))
            pm = re.search(r'(https://hentaimama\.io/wp-content/uploads/[^"\s]+-w400\.webp)', card) or\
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
            pm = re.search(r'(https://hentaimama\.io/wp-content/uploads/[^"\s]+-w350\.webp)', card) or\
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
            url = "https://hentaimama.io/episodes/" if page <= 1 else\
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
        if not items:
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
        m = re.match(r"(.+)-episode-(\d+(?:\.\d+)?)$", slug or "")
        if not m:
            return ""
        series, n = m.group(1), m.group(2)
        q = quality if quality in ("1080", "720", "480") else "720"
        _dir = series[0].upper() if series[0].isalpha() else "No"
        return ("https://gdvid.info/hls/output/%s/%s/%s/mp4/%sp/%s-%s-%sp.mp4"
                % (_dir, series, n, q, series, n, q))
    def _mama_ajax_play(self, page, quality):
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
            self._preparse_lines(_hit[1], force=_force_play, only_first=True)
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
        self._preparse_lines(_res, force=_force_play, only_first=True)
        return _res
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
            items.append({"vod_id": m.group(1) if m.group(1).startswith("http") else "https://xgroovy.com" + m.group(1), "vod_name": title,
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
        text = self._fetch("https://7mmtv.sx/en/searchform_search/all/index.html",
                           "https://7mmtv.sx/en/", ua=self.DUA, timeout=6,
                           data={"search_keyword": key, "search_type": "searchall", "op": "search"})
        return self._parse_7mm(text)
    def _7mm_embeds(self, page):
        _ck = "7mmembed|" + page
        _hit = Spider._cache.get(_ck)
        if _hit and time.time() - _hit[0] < 600:
            return _hit[1]
        text = self._fetch(page, "https://7mmtv.sx/en/", ua=self.DUA, timeout=6, tries=1)
        if not text or "mvarr" not in text:
            text = self._fetch_race(page, "https://7mmtv.sx/en/", ua=self.DUA, n=2, timeout=6)
        key_m = re.search(r"argdeqweqweqwe\s*=\s*'([^']+)'", text or "")
        iv_m = re.search(r"hdddedg252\s*=\s*'([^']+)'", text or "")
        _radix_m = re.search(r"hadeedd252=(\d+)", text or "")
        _xor_m = re.search(r"hadeedg252=(\d+)", text or "")
        _radix = int(_radix_m.group(1)) if _radix_m else 13
        _xor = int(_xor_m.group(1)) if _xor_m else 29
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
                    _sep = "o" if "o" in token else "n"
                    ct = "".join(chr(int(x, _radix) ^ _xor) for x in token.split(_sep) if x)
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
            m = re.search(r'"hls4"\s*:\s*"([^"]+)"', t or "") or\
                re.search(r'"hls3"\s*:\s*"([^"]+)"', t or "") or\
                re.search(r'"file"\s*:\s*"([^"]+\.(?:m3u8|txt)[^"]*)"', t or "") or\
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
            for sid in ("38_1", "37_1", "42_1") + tuple(k for k in embeds if k not in ("38_1", "37_1", "42_1")):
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
                        continue
                elif u.endswith(".m3u8") or ".m3u8?" in u:
                    pass
                if "/stream/" in u and re.match(r"https?://[^/]+", u).group(0) ==                         re.match(r"https?://[^/]+", embed).group(0):
                    _proxy = self._proxy_base()
                    _sep = "&" if "?" in _proxy else "?"
                    u = "%s%surl=%s&type=pd&ref=%s" % (
                        _proxy, _sep, quote(base64.b64encode(u.encode()).decode()),
                        quote(base64.b64encode(embed.encode()).decode()))
                self._cache_put(_ck, u)
                return u, embed
            Spider._cache.pop("7mmembed|" + page, None)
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
        _capped = host in ("hclips.com", "upornia.com", "hdzog.com")
        if cat:
            url = ("https://%s/api/json/videos2/86400/str/latest-updates/60/categories.%s.%d.all...jsond"
                   % (host, quote(cat), page))
        elif key:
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
