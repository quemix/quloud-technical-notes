.. _harmonic-frequencies:

有限差分で求める調和振動数
==========================

分子を平衡位置から少し動かすと、元に戻そうとする力が生じる。同じ変位に対する力の変化が大きいほど、
同じ質量なら振動は速い。変位を小さくすれば平衡点での曲率に近づくが、計算した力やエネルギーに
わずかな誤差があれば、その差も読み取りにくくなる。どの大きさで動かせば振動数を決められるだろうか。

**前提知識**: :ref:`scf-convergence-criteria`、:ref:`structure-optimization`、:ref:`quadratic-fit-bias`

**学習目標**:

* エネルギーまたは力の中心差分からHessianを組み立て、質量重み付きの固有値を振動の波数に換算する。
* 打ち切り誤差と数値の雑音が変位にどう依存するかを導き、変位を変えた結果から信頼できる桁を判断する。
* 柔らかい振動の小さな固有値を、剛体運動や残留力、格子の数値誤差と区別する。

.. _hessian-from-finite-differences:

エネルギーの曲率から基準振動へ
------------------------------

孤立分子の同じ電子状態について、核の位置の関数としてポテンシャルエネルギー :math:`E` を考える。
原子 :math:`i` の直交成分 :math:`\alpha` をまとめて :math:`a=(i,\alpha)` とし、参照構造からの変位を
:math:`x_a` と書く。力 :math:`F_a` とヘッセ行列（Hessian） :math:`K` の成分は

.. math::
   :label: hf-curvature

   F_a=-\partial_a E,\qquad
   K_{ab}=\partial_a\partial_b E=-\partial_b F_a,\quad b=(j,\beta).

停留点では力がゼロなので、変位に対するエネルギーの最低次の変化は
:math:`\tfrac12\sum_{ab}x_aK_{ab}x_b` である。調和近似の運動方程式
:math:`m_i\ddot x_a=-\sum_b K_{ab}x_b` に :math:`x_a=e_a\cos(\omega t)/\sqrt{m_i}` を入れると

.. math::
   :label: hf-modes

   D_{ab}=K_{ab}/\sqrt{m_i m_j},\qquad
   D\boldsymbol e_k=\lambda_k\boldsymbol e_k,\quad \lambda_k=\omega_k^2 .

正の固有値の平方根がモード :math:`k` の角振動数、対応する規格化固有ベクトル
:math:`\boldsymbol e_k` が質量重み付き変位の方向である [IrWilson]_。
原子の実変位の比を得るには、成分を各質量の平方根で割る。
:ref:`分子の基準振動<molecular-normal-modes>`\ を分光で使う波数 :math:`\tilde\nu_k` に直すには、
:math:`K` を :math:`{\rm J\,m^{-2}}`、質量をkgで表して :math:`\omega_k` を :math:`{\rm s^{-1}}` で求めると、

.. math::
   :label: hf-wavenumber

   \tilde\nu_k=\frac{\omega_k}{2\pi c},
   \qquad c=2.99792458\times10^{10}\ {\rm cm\,s^{-1}}

で :math:`{\rm cm^{-1}}` が得られる。:math:`2\pi` は角振動数を単位時間当たりの周期数に変える係数である。
エネルギーをハートリー :math:`E_{\rm h}`、長さをボーア半径 :math:`a_0`、質量を統一原子質量単位 :math:`{\rm u}` で表す場合は
:math:`\tilde\nu_k/{\rm cm}^{-1}=5140.5\sqrt{\lambda_k/(E_{\rm h}a_0^{-2}{\rm u}^{-1})}` となる。

.. _finite-difference-formulas:

エネルギーの3点・4点差分と力の2点差分
--------------------------------------

対角成分には一つの座標だけを動かす。その座標方向の単位ベクトルを :math:`\boldsymbol u_a`、
変位の大きさを :math:`h>0`、参照構造を変位の原点とする。
正負の変位でエネルギーを足すと奇数次の項が消え、原点でのエネルギーの2倍を引くと定数項も消える。

.. math::
   :label: hf-diagonal

   \widehat K_{aa}^{(E)}
   =\frac{E(h\boldsymbol u_a)-2E(0)+E(-h\boldsymbol u_a)}{h^2} .

非対角成分では二つの座標を同時に動かす。:math:`E_{st}=E(sh\boldsymbol u_a+th\boldsymbol u_b)`
（:math:`s,t=\pm1,\ a\ne b`）と書く。二次までの項のうち、混合項 :math:`K_{ab}st h^2` だけは、
どちらか一方の変位を反転するたびに符号が変わる。四隅でこの符号を掛けて足すと

.. math::
   :label: hf-offdiagonal

   \widehat K_{ab}^{(E)}=
   \frac{E_{++}-E_{+-}-E_{-+}+E_{--}}{4h^2}

となる。対角成分の計算で得た :math:`E_{+0},E_{-0},E_{0+},E_{0-}` （添字0は変位なし）と参照値 :math:`E_0` を再利用すれば、
新たに同符号の二隅だけを計算してもよい。同じTaylor展開から

.. math::

   \begin{aligned}
   2h^2\widehat K_{ab}^{(E)}={}&E_{++}+E_{--}+2E_0\\
      &-E_{+0}-E_{-0}-E_{0+}-E_{0-}
   \end{aligned}

を得る。Psi4 1.10.2でエネルギーからHessianを作る3点公式はこの形を使う。

力を計算できるなら、一つの座標 :math:`b` を動かすだけで、全原子に働く力が同時に得られる。
力の **読み取る成分** を :math:`a`、**動かした成分** を :math:`b` として、

.. math::
   :label: hf-force-column

   \widehat K_{ab}^{(F)}=
   -\frac{F_a(h\boldsymbol u_b)-F_a(-h\boldsymbol u_b)}{2h} .

1対の変位で行列の第 :math:`b` 列が埋まる。対称性を使わず :math:`3N` 個の座標すべてを調べる場合、
この方法で必要な変位配置は :math:`6N` 個である。参照構造の計算は別に数える。
エネルギーだけで全成分を求める場合、各組で新たに要るのが4点でも2点でも、配置数は座標数の二乗に比例する。対称性で等価な列を関係付けたり、
既知のモードに沿ってその曲率だけを求めたりすると回数を減らせる。

滑らかなエネルギーの厳密な :math:`K` では混合微分の順序を交換できる。
力の差分から得た行列では、まず :math:`\widehat K_{ab}-\widehat K_{ba}` の大きさを記録し、
:math:`(\widehat K+\widehat K^{\mathsf T})/2` に対称化してから質量で重み付けする。
反対称成分は数値誤差の一つの指標になる。両方の成分が同じ向きにずれる誤差は、この検査では分からない。

.. _finite-difference-errors:

有限変位による誤差と差し引きで増幅される雑音
--------------------------------------------

滑らかな一座標のエネルギーを原点でTaylor展開し、正負を足すと

.. math::
   :label: hf-taylor

   E(h)+E(-h)-2E(0)
   =E''(0)h^2+\tfrac{1}{12}E^{(4)}(0)h^4+O(h^6)

である。式\ :eq:`hf-diagonal`\ の打ち切り誤差の主項は :math:`E^{(4)}h^2/12` となる。
同様に力の差は :math:`F(h)-F(-h)=2F'(0)h+F'''(0)h^3/3+O(h^5)` なので、
対角成分では式\ :eq:`hf-force-column`\ の主な誤差は :math:`-F'''h^2/6=E^{(4)}h^2/6` である。
エネルギー差分と同符号で大きさは2倍、刻みを半分にするとどちらの主項も4分の1になる。
4階微分がゼロなら :math:`h^2` の項は両方とも消え、次の項はエネルギー差分で :math:`E^{(6)}h^4/360`、
力の差分で :math:`E^{(6)}h^4/120` である。

一方、各配置の計算値に最大 :math:`\delta E` の絶対誤差があれば、対角3点の分子には最大
:math:`4\delta E` の誤差が残り、曲率では :math:`4\delta E/h^2` に増幅される。
力の各成分の絶対誤差が最大 :math:`\delta F` なら、中心差分では最大 :math:`\delta F/h` である。
これらは各点の誤差が最も不利な符号で組み合わさった場合の上界である。全点に共通の定数誤差なら差し引きで消える。

.. _optimal-displacement:

変位の大きさと残る不確かさ
--------------------------

両方の誤差を加えた見積もりを :math:`B(h)=C_{\rm t} h^2+C_{\rm n}\delta/h^p` とする。
:math:`C_{\rm t},C_{\rm n}>0` は打ち切りと雑音の係数で、エネルギー差分なら :math:`p=2`、力の差分なら :math:`p=1`。
:math:`B'(h)=2C_{\rm t}h-pC_{\rm n}\delta/h^{p+1}=0` を解くと

.. math::
   :label: hf-optimum

   h_*=\left(\frac{p C_{\rm n}\delta}{2C_{\rm t}}\right)^{1/(p+2)},\qquad
   B(h_*)=(1+2/p)C_{\rm t} h_*^2 .

前節の上界を使うと、エネルギー差分では :math:`C_{\rm t}=|E^{(4)}|/12,\ C_{\rm n}=4` で
:math:`h_*=(48\delta E/|E^{(4)}|)^{1/4}`、力の差分では :math:`C_{\rm t}=|E^{(4)}|/6,\ C_{\rm n}=1` で
:math:`h_*=(3\delta F/|E^{(4)}|)^{1/3}` となる。
エネルギーの雑音を抑えると適切な刻みは :math:`\delta^{1/4}`、力の雑音なら :math:`\delta^{1/3}` に比例して
小さくなる。残る曲率誤差の見積もりはそれぞれ :math:`\delta^{1/2},\delta^{2/3}` に比例する。
いずれも :math:`C_{\rm t}` と雑音の大きさがほぼ一定の範囲に限られる。

実際の計算で係数が分からないときは、複数の :math:`h` で曲率の変化を見る。正負両側の複数点を
多項式にフィットし、その二次係数の2倍を取ることもできる。広い範囲を二次式だけで表すと、
高次項まで曲率に取り込む。幅と次数を別々に変えたときの\ :ref:`フィットのずれ<quadratic-fit-bias>`\ は、
どの桁まで結果が安定しているかの手掛かりになる。

.. _numerical-noise-sources:

SCFの収束と積分格子に由来する数値誤差
-------------------------------------

同じ変位でも、電子状態の反復をどこで止めるかでエネルギーと力は変わる。
:ref:`SCFの収束条件<scf-convergence-criteria>`\ を厳しくした結果と比較すると、差分に残る電子状態の
解き残しの影響を調べられる。SCFで最後の2回のエネルギー差が小さいという条件だけでは、
変位間の力の差が必要な精度に達したとは限らない。電子数を固定した自己無撞着解の近くでは、変分原理により
エネルギーの密度誤差に関する一次項が消えるが、力には一般に一次の誤差が残る [HfChan]_。

ガウス基底の密度汎関数計算で原子中心の積分格子を使うと、分子を並進したとき格子も一緒に動くため、固定格子に対する並進の周期誤差は生じない。
一方、有限の角度分割では分子の向きによって交換相関積分の値が変わりうる。格子の重みも核位置に依存するので、
その微分を省いた力は数値積分したエネルギーの厳密な勾配に負号を付けたものと一致しなくなる [HfBaker]_。
これはエネルギー差分と力の差分の食い違いや、力から得た行列の非対称成分の原因になりうる。

:ref:`浮動小数点数の桁落ち<cancellation-resolution>`\ は別の誤差源である。
電子状態の収束や格子を変えたときの差が丸めの見積もりより大きければ、演算精度だけを上げても
その差は残る。

.. _egg-box-effect:

実空間格子の周期を持つegg-box効果
---------------------------------

孤立分子全体を剛体並進しても、本来は全エネルギーが変わらない。ところが固定された実空間格子では、
原子と格子点の相対位置が変わると積分値が周期的に揺れることがある（egg-box効果） [HfSoler]_。
平面波基底でも、GGAの交換相関エネルギーを有限のFFT格子上で積分すると、原子の並進によって値が変わりうる [HfDurham]_。
この誤差は同じ格子位置で繰り返す。独立な乱数として平均すると、変位に対する効果を取り違える。

一方向で格子周期を :math:`d`、振幅を :math:`A` として :math:`g(x)=A\cos(2\pi x/d)` を加えよう。
:math:`q=2\pi/d` とすると、位置 :math:`x_0` でエネルギーの中心差分に入る余分な曲率は

.. math::
   :label: hf-grid

   \begin{aligned}
   \Delta K_g&=\frac{g(x_0+h)+g(x_0-h)-2g(x_0)}{h^2}\\
             &=-\frac{4A}{h^2}\cos(qx_0)\sin^2(qh/2).
   \end{aligned}

刻みを小さくしてもこの余分な曲率は残る。周期項は計算したポテンシャルそのものに含まれるため、
:math:`h\to0` で差分が近づく先は :math:`g''(x_0)=-Aq^2\cos(qx_0)` であり、符号も大きさも格子に対する位置で決まる。
力に :math:`-g'` を加えた場合、力の中心差分への寄与は :math:`-Aq\cos(qx_0)\sin(qh)/h` で、極限は同じである。

この一方向の余弦模型では :math:`h=d` で周期成分が両方の差分から消え、力の差分では :math:`h=d/2` でも消える。
実際の三次元格子には複数方向の周期成分があり、大きい変位では分子自身の非調和性も効く。
格子間隔を変える検査と、原子の変位幅を変える検査は分ける。格子を細かくして曲率の格子依存性を確かめたうえで、変位幅を変えて残る差分の刻み依存性を調べる。
分子全体を平行移動したときのエネルギー変化は、格子への感度を測る別の目安である。

.. _residual-forces-zero-modes:

残留力と並進・回転の零モード
----------------------------

外場のない孤立分子では、全原子の一様並進はエネルギーを変えず、その方向は任意の配置で厳密な零モードになる。
回転では事情が異なる。回転角 :math:`\theta` に沿って原子位置 :math:`\boldsymbol r(\theta)` が描く経路は曲線である。
エネルギーの回転不変性を2回微分し、ドットを :math:`\theta` による微分とすると、

.. math::
   :label: hf-rotation

   0=\frac{d^2 E}{d\theta^2}
     =\dot{\boldsymbol r}^{\mathsf T}K\dot{\boldsymbol r}
      -\boldsymbol F\cdot\ddot{\boldsymbol r} .

残留力がある位置では、回転の接線方向だけを直線的に動かした曲率はゼロとは限らない。
回転接線に沿う質量重み付きの曲率は
:math:`\boldsymbol F\cdot\ddot{\boldsymbol r}/\sum_i m_i|\dot{\boldsymbol r}_i|^2` であり、この方向が固有モードならその固有値に等しい。
内部変位でも経路が曲がれば、式\ :eq:`hf-rotation`\ と同じく残留力と経路の二階微分の内積が効く。
停留点では回転で等価な停留点に移るので、力を回転方向に微分してもゼロで、回転方向はHessianの核に入る。
非直線分子には独立な剛体方向が6本、直線分子には5本ある。Eckart条件を使う射影は、
質量重み付き座標で剛体並進と回転の方向に直交する変位を取り出す。
参照構造に残る力は射影しても消えないので、先に\ :ref:`構造最適化の残留力<structure-optimization>`\ を調べる。

.. _imaginary-frequencies:

負の固有値をどう判定するか
--------------------------

:math:`\lambda_k<0` なら :math:`\omega_k` は純虚数になる。停留点で、剛体運動を除く許された変位方向に
負の曲率が残れば、その方向にエネルギーが下がる。計算で小さな負値が出たら、固有ベクトルから実変位を復元し、
剛体運動とどれだけ重なるか、参照構造を緩和し直しても符号が残るかを調べる。
さらに :math:`h` と電子状態の収束条件を変え、モードに沿うエネルギーの下がり方と照合する。
吸着サイトの\ :ref:`極小と鞍点の判定<adsorption-sites>`\ でも、固定した自由度の外にある運動には結論を広げられない。

.. _harmonic-vs-anharmonic:

調和振動数と実測の基本振動数
----------------------------

調和振動数は平衡点の局所曲率で決まる。変位を大きくして得た曲率が変わるのは、
差分に非調和項が入るためである。一方、分光で観測する基本振動数は基底振動状態と最初の励起状態の
エネルギー差を反映する。\ :ref:`非調和性<anharmonic-features>`\ を含むこの準位差は、
単に差分の変位を大きくしても求まらない。実測に合わせる経験的なスケール因子は電子状態の手法や基底に依存する。

.. _harmonic-frequencies-example:

説明用の事例：雑音を加えた振動子と直線3原子分子
------------------------------------------------

質量1の一座標模型で :math:`E(x)=kx^2/2+Cx^4/4`、:math:`k=4,\ C=2` とした。
厳密な角振動数は2で、雑音なしのエネルギー差分は :math:`k+Ch^2/2`、力の差分は :math:`k+Ch^2` を返す。
各評価点で独立な平均ゼロの正規雑音を加え、エネルギーと力のそれぞれの模型単位で標準偏差を :math:`\sigma=10^{-8}` とした。

エネルギー差分の雑音は三つの値に係数 :math:`1,-2,1` を掛けて足すので、曲率の標準偏差は
:math:`\sqrt{6}\sigma/h^2`。力の差分では :math:`\sigma/(\sqrt{2}h)` になる。
打ち切りによる一定のずれと平均ゼロの雑音の二乗平均は二乗和になるので、曲率のRMS誤差とそれを最小にする刻みは

.. math::
   :label: hf-rms

   B_{\rm rms}^2=C_{\rm t}^2h^4+C_{\rm n}^2\sigma^2/h^{2p},\qquad
   h_{\rm rms}=\left(\frac{p C_{\rm n}^2\sigma^2}{2C_{\rm t}^2}\right)^{1/(2p+4)} .

これを得るには二乗誤差を :math:`h` で微分する。エネルギーでは :math:`C_{\rm t}=C/2,\ C_{\rm n}=\sqrt6`、
力では :math:`C_{\rm t}=C,\ C_{\rm n}=1/\sqrt2` である。誤差が小さいとき、振動数の相対誤差は
曲率の相対誤差の約半分なので、最小となる刻みもほぼ一致する。

.. _hf-displacement-fig:

.. figure:: images/harmonic_displacement.svg
   :width: 680px
   :alt: 独立な雑音では誤差が最小になる刻みがある。格子点上に置いた周期誤差では、刻みを小さくしても振動数は真値より低い。

   左は独立な雑音を加えた8192組の差分で求めた、振動数の相対誤差のRMS。縦の点線は曲率のRMS誤差を最小にする刻み。
   右は雑音を周期項で置き換えた1本のポテンシャルで、縦軸は振動数の符号付き相対誤差（%）。
   両図とも実線はエネルギー差分、破線は力の差分。

:numref:`hf-displacement-fig`\ の左で、エネルギー差分の振動数の相対誤差がRMSで最小になった変位は
0.0124、力の差分では0.00138で、最小値はそれぞれ :math:`2.79\times10^{-5}`、:math:`8.11\times10^{-7}` である。
曲率のRMS誤差を最小にする式\ :eq:`hf-rms`\ の予測は0.0125と0.00136である。
一方、右図では参照位置を格子点上（:math:`x_0=0,\ \cos(qx_0)=1` ）に置き、 :math:`A=2\times10^{-5},\ d=0.08` の周期項を加え、力には同じ項の負の微分を加えた。
変位を小さくすると、どちらの振動数も真値を約1.55 %下回る。同じ周期項でも参照位置を半周期ずらすと、振動数は真値より高くなる。横軸の1（:math:`h=d`）では周期項の寄与が消えるが、
四次のポテンシャルによるずれが残り、エネルギー差分は真値より0.080 %、力の差分は0.160 %高い。
横軸の0.5で力の差分だけが真値に近いのも、周期項の寄与が消えるためである。

次に、両端の質量を1、中央を2とした孤立3原子分子で、すべての座標を動かす。
左の原子から右へ順に測った二つの結合の長さを :math:`l_1,l_2`、同じ向きに測った単位ベクトルを
:math:`\boldsymbol u_1,\boldsymbol u_2` とする。模型のエネルギーは

.. math::
   :label: hf-molecule

   E=\tfrac{k_{\rm s}}2\sum_{j=1}^2(l_j-1)^2+
     \kappa(1-\boldsymbol u_1\cdot\boldsymbol u_2),\qquad
   k_{\rm s}=4,\quad \kappa=0.02 .

曲げると結合の向きの差が増え、両方を同じだけ回すと内積は変わらない。
:math:`h=10^{-4}` の力の中心差分で9列を作り、対称化、質量重み付け、対角化を順に行った。
直線で :math:`l_1=l_2=1` なら5本の固有値が絶対値 :math:`10^{-7}` 未満、残る4本は
0.08、0.08、4、8である。伸縮の2本の角振動数は2と :math:`\sqrt8` になる。

小さな横変位 :math:`y_1,y_2,y_3` を原子の並び順に与えると、両結合の傾きの差は一次で
:math:`y_1-2y_2+y_3` になる。曲げの二次エネルギーは :math:`\kappa(y_1-2y_2+y_3)^2/2`。
:math:`\boldsymbol c=(1,-2,1)` と書くと、この二次形式は階数1で、質量重み付きの方向 :math:`(c_i/\sqrt{m_i})` にだけ
固有値 :math:`\kappa\sum_i c_i^2/m_i=0.08` を持つ。この方向は一様な並進と剛体回転の両方に質量重み付きで直交する。
もう一つの横方向にも同じ曲げがあるため、角振動数 :math:`\sqrt{0.08}` の変角は2本ある。

両結合を :math:`l=0.997` に縮めると、大きさ0.012の力が各端に外向きに残る。
回転経路の加速度は中心向きなので、式\ :eq:`hf-rotation`\ の内積は負になる。
並進3本は圧縮後もゼロにとどまる。この回転の固有値は :math:`-0.012/l=-0.01204`、引き伸ばした直線構造では力が内向きになり符号は正に変わる。平衡長に戻せば残留力が消え、回転2本も零モードに戻る。

残留力は内部振動の曲率にも効く。変角方向の直交変位を :math:`(y_1,y_2,y_3)=(1,-1,1)z` とすると、
各結合の長さが :math:`\sqrt{l^2+4z^2}=l+2z^2/l+O(z^4)` に変わる。
曲げの二次エネルギー :math:`(\kappa/2)(4z/l)^2=0.16096z^2` に、圧縮された結合が緩む寄与
:math:`4 k_{\rm s}(l-1)z^2/l=-0.04814z^2` が加わる。変位の質量ノルムの二乗は :math:`4z^2` なので、
固有値は :math:`2(0.16096-0.04814)/4\simeq0.05641`、平衡値より約30 %低く、振動数も約16 %低い。
この変位では二次で結合長が変わるが、結合長を固定して曲げる経路では伸縮の寄与は消える。
停留点から外れると内部モードの曲率も座標の取り方に依存し、回転を射影しても変角のずれは残る。

平衡構造に戻し、各変位で力の各成分に標準偏差 :math:`10^{-7}` の独立な雑音を加えると、
一組の差分で剛体方向に由来する5本は −0.00156〜+0.00110 に散り、変角の縮退対は0.07894と0.08085に分かれた。
正の固有値の変化 :math:`|\delta\lambda_k|\ll\lambda_k` に対して

.. math::
   :label: hf-soft

   \frac{\delta\omega_k}{\omega_k}\simeq\frac{\delta\lambda_k}{2\lambda_k}
   =\frac{\delta\lambda_k}{2\omega_k^2} .

この標本で変角の固有値の変化は :math:`-0.00106,+0.00085` である。
式\ :eq:`hf-soft`\ の予測はそれぞれ :math:`-0.66` %と :math:`+0.53` %で、実際に平方根を取った変化と丸めた桁まで合う。
同じ二つの変化が :math:`\lambda=8` に加わったとすると、振動数の変化はそれぞれ約 :math:`-0.0066` %と :math:`+0.0053` %にとどまる。
柔らかい振動が相対的に敏感なのは、同じ大きさの曲率誤差を比べた場合である。

.. _harmonic-frequencies-limits:

解釈と限界
----------

CO₂の静的計算では、モードに沿うエネルギーを複数の変位でフィットし、分子の剛体並進による格子誤差とも比べている。
小変位での振動数の見積もりは変角と対称伸縮でばらつき、逆対称伸縮では安定していた。
格子誤差が各モードの変位に沿ってどう変わるかは、振動の柔らかさだけからは分からない。
事例では正負の変位が等価な変角と逆対称伸縮に正の変位だけを使った。片側のエネルギー差から
:math:`2[E(h)-E(0)]/h^2` で曲率を読む場合、数値的な周期誤差がこの対称性を破れば :math:`2g'(x_0)/h` が残る。

GaN表面の気相参照に使ったH₂の出力（Psi4 1.10）では、勾配の有限差分で振動数を求めた [HfPsi4]_。
変位生成では並進だけを射影し、残る対称性に適合した線形結合（SALC）3本の正負と参照構造を合わせた7構造を使った。
配布版1.10.2では ``DISP_SIZE`` の既定値0.005は、質量重み付きSALCで測った刻みで、単位は :math:`a_0\,{\rm u}^{1/2}` である。
SALCの成分を :math:`b_{i\alpha}` とすると、直交座標での変位は :math:`0.005\,b_{i\alpha}/\sqrt{m_i/{\rm u}}` bohr。
H₂では両原子が反対向きに動き、成分の絶対値 :math:`1/\sqrt{2}` と質量 :math:`1.007825\,{\rm u}` から、出力の各原子の変位0.00352 bohrを再現できる。

回転を射影する段階にも区別がある。1.10.2の変位生成では参照勾配が無ければ停留点かどうかを判定できないため、
``FD_PROJECT`` を明示しない限りHessian用の変位から回転を除かない。事例の1.10では最終の振動解析で並進・回転の5方向を射影した。
射影前の全モード一覧には虚数の回転モードが2本あり、出力が注意するように、振動数の解釈には参照構造が停留点にあることが必要である。

結晶の有限変位法（Phonopyなど）では、セル間の力定数から波数ごとの\ :ref:`動力学行列<dynamical-matrix>`\ を作る [Togo2015]_。
密度汎関数摂動論は電子状態の線形応答から力定数を求める方法である [Baroni2001]_。
周期セルを固定すると分子全体を自由に回転する対称性はなく、三次元結晶で剛体運動に由来する零モードはΓ点での並進に対応する音響モード3本である。

関連資料
--------

* :ref:`molecular-normal-modes`、:ref:`saddle-point-check`、:ref:`quadratic-fit-bias`
* 計算事例：`CO₂の調和振動数と格子誤差 <https://example.quloud-platform.quemix.com/co2_ir/ir_spectrum.html#tab-co2-harmonic>`__、
  `気相H₂のPsi4振動数解析 <https://example.quloud-platform.quemix.com/gan_surface/reproduction.html#gan-repro-h2-psi4>`__

参考文献
--------

* [IrWilson]_ の分子振動の理論。数値微分の刻みの選び方は W. H. Press et al., *Numerical Recipes*, 3rd ed., §5.7 “Numerical Derivatives” (Cambridge University Press, 2007).
* Psi4, `FINDIF options <https://psicode.org/psi4manual/master/autodir_options_c/module__findif.html>`__、
  `Vibrational and Thermochemical Analysis <https://psicode.org/psi4manual/master/freq.html>`__。

.. [HfSoler] J\. M. Soler, E. Artacho, J. D. Gale, A. García, J. Junquera, P. Ordejón and D. Sánchez-Portal, “The SIESTA method for ab initio order-N materials simulation,” *J. Phys.: Condens. Matter* **14**, 2745–2779 (2002). https://doi.org/10.1088/0953-8984/14/11/302
.. [HfPsi4] D\. G. A. Smith et al., “Psi4 1.4: Open-source software for high-throughput quantum chemistry,” *J. Chem. Phys.* **152**, 184108 (2020). https://doi.org/10.1063/5.0006002
.. [HfChan] C\. T. Chan, K. P. Bohnen and K. M. Ho, “Accelerating the convergence of force calculations in electronic-structure computations,” *Phys. Rev. B* **47**, 4771–4774 (1993). https://doi.org/10.1103/PhysRevB.47.4771
.. [HfBaker] J\. Baker, J. Andzelm, A. Scheiner and B. Delley, “The effect of grid quality and weight derivatives in density functional calculations,” *J. Chem. Phys.* **101**, 8894–8902 (1994). https://doi.org/10.1063/1.468081
.. [HfDurham] B\. Durham, M. I. J. Probert and P. J. Hasnip, “Beating the egg-box effect in plane-wave DFT simulations,” *Electron. Struct.* **7**, 025004 (2025). https://doi.org/10.1088/2516-1075/adc056
