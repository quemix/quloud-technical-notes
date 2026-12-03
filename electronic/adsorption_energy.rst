.. _adsorption-energy:

吸着エネルギーと被覆率
======================

水素原子が表面に結合してエネルギーが下がっても、水素分子を解離させて同じ吸着状態を作るときにエネルギーが下がるとは限らない。
二つの過程は終状態が同じで、出発点が違う。一方、吸着原子の数が同じでも、隣り合って並ぶか、互いに離れて並ぶかで終状態のエネルギーが変わる。
この二つの違いを、基準状態と表面上の配置に分けて考える。

**前提知識**: :ref:`スラブ模型と表面エネルギー<surface-energy>`、:ref:`構造最適化<structure-optimization>`。

**学習目標**:

* 供給源を指定した吸着反応を書き、セルあたりと原子あたりのエネルギーを換算する。
* 被覆率と吸着原子の配列を区別し、吸着サイトの局所安定性を判断する。
* 電子エネルギーに基準状態、振動、温度・分圧の寄与がどう入るかを追う。

.. _adsorption-energy-definition:

吸着でエネルギーがいくら変わるか
----------------------------------

片面の面積 :math:`A` の\ :ref:`スラブ<slab-model>`\ を考える。面内の周期、裏面の終端、固定する層をそろえ、
清浄なスラブと、その上面に同種の原子を :math:`n` 個吸着させたスラブを用意する。
それぞれの構造を、指定した自由度の範囲で緩和する。供給源での1原子あたりの電子エネルギーを
:math:`E_{\rm A}^{\rm ref}` とすると、吸着したセル1個を作る反応の電子エネルギー変化は

.. math::
   :label: ads-cell-energy

   E_{\rm ads}(n)
     =E_{\rm slab+nA}-E_{\rm slab}-nE_{\rm A}^{\rm ref} .

ここでは終状態から始状態を引くので、負の値はこの反応によって電子エネルギーが下がることを表す。
この量には表面と吸着種が結合する寄与だけでなく、元のスラブが変形するエネルギーも入る。
結合エネルギー（binding energy）を放出エネルギーとして正で報告する場合は符号が逆になる。
同じ始・終状態を逆向きにたどる脱離の反応エネルギーも符号が逆だが、途中に鞍点があれば
速度を決める\ :ref:`活性化障壁<migration-barrier>`\ は両端の差だけでは求まらない。

.. _adsorption-reference-states:

孤立原子・気体分子・バルクを基準にする違い
--------------------------------------------

供給源は、どの結合を切って表面に原子を運ぶかを決める。
水素では、孤立原子のエネルギー :math:`E_{\rm H}` を使うと原子状水素の付着を、
分子のエネルギーの半分 :math:`E_{\rm H_2}/2` を使うと気体分子の解離を伴う吸着を測る。
孤立分子の平衡結合長での電子的な解離エネルギーを :math:`D_{\rm e}=2E_{\rm H}-E_{\rm H_2}` とすると

.. math::
   :label: ads-reference-shift

   E_{\rm ads}^{({\rm H_2})}(n)-E_{\rm ads}^{({\rm H})}(n)
          =n(E_{\rm H}-E_{\rm H_2}/2)=nD_{\rm e}/2 .

分子基準の値が原子1個につき :math:`D_{\rm e}/2` だけ高くなるのは、この分だけ解離に費やすためである。
金属原子をバルクから供給する場合は、バルク結晶の1原子あたりのエネルギー :math:`\varepsilon_{\rm bulk}` を引く。
孤立原子基準との差は原子1個につき凝集エネルギー :math:`E_{\rm coh}=E_{\rm A}-\varepsilon_{\rm bulk}` で、バルク基準の値は :math:`nE_{\rm coh}` だけ高い。
同じ汎関数・擬ポテンシャルを使い、孤立種には周期像から離れる大きさの箱を用意する。
電荷やスピン状態が異なる参照計算は、供給源自身のエネルギーを変える。

吸着原子あたりの平均値は :math:`E_{\rm ads}(n)/n` である。
例えば水素2個を載せたセル1個の値は、H₂基準なら水素分子1個が解離吸着する反応の値であり、H原子あたりに直すには2で割る。
両面に同数の原子を吸着させた計算では、式の :math:`n` に両面の吸着原子の総数を入れる。
両面が等価なら、セル全体の反応エネルギーを2で割ると片面の表面単位胞あたりの値になる。原子1個あたりの値とは別である。被覆率は片面の個数 :math:`n/2` から数える。

.. _adsorption-coverage:

被覆率、平均吸着エネルギー、微分吸着エネルギー
------------------------------------------------

被覆率は、面内で数えた基準サイトの数に対する吸着原子数の比である。
片面のセルに同種のサイトが :math:`N_{\rm s}` 個あり、それぞれに1個ずつ置いたときを1単原子層（1 ML）と決めれば

.. math::
   :label: ads-theta

   \theta=n/N_{\rm s} .

1サイトに1個までなら :math:`0\le\theta\le 1` である。表面最外層の原子数を1 MLの基準とする場合もあり、そのときは :math:`\theta>1` もありうるので、分母に何を数えたかを添える。
周期セルに原子を1個だけ置いても、無限の表面にはその周期像が並ぶ。セルを広げると被覆率が下がり、像の間隔が広がる。
面内では直接の反発や引力に加え、基板の変形や電子状態を介した相互作用、吸着で生じる双極子どうしの相互作用 [SurfNeugebauer]_ が効く。
真空を隔てた隣のスラブとの人工的な電場に対する\ :ref:`双極子補正<dipole-correction>`\ を施しても、この面内の相互作用は残る。

原子を1個追加したときの変化は、それまでに吸着した全原子の平均とは異なる。
周期セルに1個足すと、無限の表面では各セルに1個ずつ増え、被覆率は :math:`1/N_{\rm s}` 上がる。同じ表面セル・基準状態で :math:`n` 個と :math:`n-1` 個の配置を決めると、両者の関係は

.. math::
   :label: ads-increment

   \begin{aligned}
   e_{\rm diff}(n)&=E_{\rm ads}(n)-E_{\rm ads}(n-1),\\
   \bar e(n)&=\frac{E_{\rm ads}(n)}{n}
             =\frac{1}{n}\sum_{j=1}^n e_{\rm diff}(j) .
   \end{aligned}

:math:`E_{\rm ads}(0)=0` なので、1個ずつ加えたエネルギーを足すと全セルの値に戻る。
各個数で最も低い配置を選べば、隣の個数に移ったときに配列が組み替わる効果も :math:`e_{\rm diff}` に入る。
この差には、足した原子とその周期像との相互作用も入る。1原子を足すときの :math:`\partial E/\partial n` に近づくのは、:math:`N_{\rm s}` が大きい極限である。

この差を、1サイトに1個まで吸着する格子模型で導ける。占有数 :math:`s_i=0,1`、
孤立吸着のエネルギー :math:`\epsilon`、第 :math:`l` 近接の対のエネルギー :math:`V_l` を使って

.. math::
   :label: ads-pairs

   E_{\rm ads}=\epsilon\sum_i s_i
           +\sum_l V_l\sum_{\langle ij\rangle_l}s_i s_j .

内側の和では対を1回だけ数える。第 :math:`l` 近接の配位数を :math:`z_l` とすると対は :math:`N_{\rm s}z_l/2` 本ある。
各サイトを独立に確率 :math:`\theta` で占有する無秩序な層では、対の両端が埋まる確率は :math:`\theta^2` である。
:math:`B=\sum_l z_l V_l` と書き、十分大きな層で個数の増分を微分で表すと

.. math::
   :label: ads-random-layer

   \begin{aligned}
   \langle E_{\rm ads}\rangle/N_{\rm s}&=\epsilon\theta+\tfrac12 B\theta^2,\\
   \bar e(\theta)&=\epsilon+\tfrac12 B\theta,\qquad
   e_{\rm diff}(\theta)=\epsilon+B\theta .
   \end{aligned}

2行目はそれぞれ1行目を :math:`\theta` で割った量と、:math:`\theta` で微分した量である。
:math:`\epsilon` からの増加分は、微分値の :math:`B\theta` が平均値の :math:`B\theta/2` の2倍である。
:math:`B>0`\ （正味の反発）なら、追加する1個には既に埋まった隣接サイトとの反発がすべて掛かる。
規則配列では対の確率が :math:`\theta^2` からずれるため、同じ被覆率でもどの対が埋まったかを数える必要がある。

.. _adsorption-sites:

吸着サイトと対称性で消える力
------------------------------

吸着位置は最上層の原子の直上（top）、2原子の間（bridge）、原子に囲まれた中空（hollow）などに分類できる。
三角形の中空では、平面図で同じ配位に見えても下層の積層によって区別が生じる。例えばfcc(111)面では、hcp中空の直下には第2層の原子があり、fcc中空の直下には第3層の原子がある。GaN(0001)にもT4（第2層のN原子の直上）、H3（直下に原子がない中空）と呼ばれる異なる中空がある。
「中空」とだけ記録すると、エネルギー差を生む下層との位置関係が失われる。

高い対称性をもつサイトでは、一部の力が対称性だけでゼロになる。
例えば鏡映で左右が入れ替わる配置では、鏡映で符号を変える力の成分は、その点で自分自身の負に等しくゼロである。
高さを緩和して残りの力も消えたとき、並進の零モードを除くHessianの固有値がすべて正なら極小であり、負があれば極小でない。
対称性を少し破った構造から\ :ref:`最適化<symmetry-constrained-relaxation>`\ し直すと、対称性で力が消えていた（あるいはプログラムが対称性を課していた）下り方向が現れることがある。
自由に動ける座標の\ :ref:`質量重み付きHessian<harmonic-frequencies>`\ に負の固有値があれば、質量重み付き座標でその固有ベクトルの向き（直交座標では質量行列 :math:`M` の :math:`M^{-1/2}` を掛けた変位）にエネルギーが下がり、振動数は虚数になる。
並進による零モードや数値精度による微小な負値を区別して\ :ref:`停留点を判定する<saddle-point-check>`。

.. _adsorption-corrections:

振動・分散力・スピン・基底関数の寄与
--------------------------------------

静止した核で求めた吸着エネルギーに\ :ref:`零点振動<zero-point-vibration>`\ を加えるときも、終状態から始状態を引く。
各構造が安定な極小なら、振動モードの角振動数 :math:`\omega_\nu` から零点エネルギー :math:`E_{\rm ZP}` を求め、原子1個あたりの供給源の値を
:math:`E_{\rm ZP,A}^{\rm ref}` として

.. math::
   :label: ads-zpe

   E_{\rm ZP}=\tfrac12\sum_\nu\hbar\omega_\nu,\qquad
   \Delta E_{\rm ZP}=E_{\rm ZP}^{\rm slab+nA}-E_{\rm ZP}^{\rm slab}-nE_{\rm ZP,A}^{\rm ref} .

電子エネルギーに足す量は :math:`\Delta E_{\rm ZP}` である。吸着で新たに生じる振動と、気相分子の結合を切るときに失われる振動があるので、
補正の符号は各状態で全モードを足した後の差で決まる。有限温度では、スラブ側は振動自由エネルギーの差を取り、基板のどの層を動かしたかをそろえる。
気体の供給源は、並進と回転を含む化学ポテンシャル（\ :secref:`後の節<adsorption-gibbs-link>`\ ）で置き換える。

吸着種と基板との長距離の分散力は引力であり、離れた中性種の間の対ポテンシャルは漸近的に :math:`-C_6/r^6` となる。
半無限の基板について足すと、高さ :math:`z` に対して :math:`-C_3/z^3` になる。半局所汎関数はこの長距離の尾を欠くので、分散力補正を加える方法がある [AdsGrimme]_。
同じ配置で吸着種と基板の間の引力だけを加えると吸着エネルギーはより負になる。実際の差には、基準種や基板内の補正と、
再最適化で変わる高さの影響も入る。

基準に孤立した開殻原子を使う場合は、\ :ref:`スピンを制限するか<spin_restriction>`\ で基準エネルギーが変わる。
例えばスピン偏極を許して孤立原子のエネルギーが下がると、他の項を固定した\ :eq:`ads-cell-energy`\ の吸着エネルギーは上がる。
局在基底では、吸着した系で吸着種と基板が相手の基底関数も使えるため、別々に計算した両者より変分の自由度が増える。
この基底関数重ね合わせ誤差（BSSE）は結合を過大に見せうる。対策の一つであるカウンターポイズ法では、
相手の核や電子を取り除いてもその位置の基底関数を残し、同じ吸着構造で断片のエネルギーを評価する [AdsBoysBernardi1970]_。
原子の位置によらない平面波基底では、この誤差は生じない。

.. _adsorption-gibbs-link:

温度・分圧を変えたときの安定性
--------------------------------

同じ面積と裏面をもつ二つのスラブを\ :eq:`surf-excess`\ で比べる。
吸着で増えた原子だけがリザーバーと交換されるので、面積あたりの差に :math:`A` を掛けたセルあたりの差 :math:`\Delta G` は

.. math::
   :label: ads-grand-difference

   \begin{aligned}
   \Delta G=A\Delta\Omega_{\rm cell}
      &=G_{\rm slab+nA}-G_{\rm slab}-n\mu_{\rm A},\\
      &\simeq E_{\rm ads}(n)+\Delta F_{\rm vib}^{\rm slab}
                       -n\Delta\mu_{\rm A},\\
   \Delta\mu_{\rm A}&=\mu_{\rm A}(T,p)-E_{\rm A}^{\rm ref}.
   \end{aligned}

2行目では固体の体積仕事、電子の熱励起、吸着原子の並べ方の数による配置のエントロピーを無視し、二つのスラブの振動自由エネルギー差を
:math:`\Delta F_{\rm vib}^{\rm slab}=F_{\rm vib}^{\rm slab+nA}-F_{\rm vib}^{\rm slab}` とした [SurfReuter]_。
規則配列の候補どうしを比べる場合の近似で、無秩序な層では1サイトあたり :math:`k_{\rm B}T[\theta\ln\theta+(1-\theta)\ln(1-\theta)]` が加わる。
:math:`\Delta\mu_{\rm A}` は\ :eq:`surf-phase-lines`\ の :math:`\Delta\mu` で :math:`\mu^{\rm ref}=E_{\rm A}^{\rm ref}` と選んだものである。
:math:`T\to0` では\ :eq:`surf-gas-standard`\ の並進と回転の寄与と :math:`k_{\rm B}T\ln(p/p^\circ)` が0に近づき、
気体の化学ポテンシャルは電子エネルギーと零点エネルギーの和に近づく。したがって :math:`\Delta\mu_{\rm A}\to E_{\rm ZP,A}^{\rm ref}` である。
零点振動を除き、:math:`\Delta F_{\rm vib}^{\rm slab}` も0とすれば :math:`\Delta\mu_{\rm A}\to0` で、\ :eq:`ads-cell-energy`\ が残る。
実際の気体では温度と分圧に応じた\ :ref:`化学ポテンシャル<gas-chemical-potential>`\ を使う。
H₂を供給源とすると :math:`\mu_{\rm H}=\mu_{\rm H_2}/2` であり、分子の零点振動を含めた気体の化学ポテンシャルを使えば、その分は既にリザーバーの項に入っている。

.. _adsorption-example:

説明用の事例：周期像の反発と橋サイトからの緩和
------------------------------------------------

表面を間隔 :math:`a` の正方格子とし、孤立原子基準で孤立吸着のエネルギーを :math:`\epsilon=-1.00` eV、
最近接と対角線上の第2近接の反発を :math:`V_1=0.16,\ V_2=0.04` eVと置く。
:math:`L\times L` のセルに1個置くと :math:`\theta=1/L^2` である。
:math:`L=1` ではそれぞれ4本の結合を隣と共有するので、1原子あたりの値は :math:`-1+2(0.16+0.04)=-0.60` eVになる。
:math:`L=2` から先は近接する周期像がなくなり、短距離の模型では :math:`-1.00` eVで一定となる。

表面に垂直な平行双極子の反発を模して、距離 :math:`r` の対に :math:`C(a/r)^3` を加える。:math:`C=0.04` eVとすると、
格子点 :math:`(h,k)` にある周期像の距離は :math:`La\sqrt{h^2+k^2}` なので、原子1個あたりの追加分は

.. math::
   :label: ads-image-tail

   \delta e(L)=\frac{C}{2L^3}
       \sum_{(h,k)\ne(0,0)}(h^2+k^2)^{-3/2} .

\ :numref:`ads-lattice-fig`\ の左では :math:`|h|,|k|\le2048` の範囲で和を取った。:math:`L=1,2,3` の全吸着エネルギーはそれぞれ
約 :math:`-0.419,-0.977,-0.993` eV/原子である。近接対がなくなってからも、双極子の寄与は :math:`L^{-3}` でしか消えない。
一方、2×2セルに2個置いた場合、短距離模型だけでも、隣り合った列状の配列は :math:`-0.84` eV/原子、
対角に置いた配列は :math:`-0.92` eV/原子になる。ともに1/2 MLだが、反発する近接対の内訳が違う。
同じ模型で各サイトを独立に占有した無秩序な層なら、\ :eq:`ads-random-layer`\ で :math:`B=4(0.16+0.04)=0.80` eV、:math:`\theta=1/2` として
:math:`\bar e=-0.80` eV/原子であり、二つの規則配列はどちらもこれより低い。
2個目を列状に加えるときの微分吸着エネルギーは、同じセルの1個だけの状態を引いて :math:`2(-0.84)-(-1.00)=-0.68` eVになる。
2個をともに :math:`-0.84` eVで加えたと考えると、最初の吸着原子にはなかった反発を最初の1個にも割り振ることになる。

サイトの安定性は別の二次元模型で調べる。格子間隔を単位とする座標 :math:`u=x/a,\ v=y/a` に対し、
高さを固定した1個の吸着原子のエネルギーを

.. math::
   :label: ads-site-landscape

   U(u,v)=U_0[\cos(2\pi u)+\cos(2\pi v)],\qquad U_0=0.20\ {\rm eV}

とする。橋 :math:`(0,1/2)` では二つの一階微分が消える。しかし二階微分は :math:`u` 方向が :math:`-(2\pi)^2 U_0`、
:math:`v` 方向が :math:`+(2\pi)^2 U_0` であり、一方向だけが下りになる。
:math:`(u,v)` を負の勾配の方向に係数 :math:`0.04\ {\rm eV}^{-1}` で更新する最急降下を行うと、
橋からは動かず、少しずらした :math:`(0.02,0.47)` からは中空 :math:`(1/2,1/2)` に達し、橋より0.40 eV低くなる。

.. _ads-lattice-fig:

.. figure:: images/adsorption_lattice.svg
   :width: 680px
   :alt: 周期セルを広げると反発が減る。橋から少しずれた原子は勾配に沿って中空へ移る。

   左は正方格子に原子を1個ずつ周期配置した模型。右は1個の原子が動く別の周期ポテンシャルで、等高線の値はeV。
   橋の上（×）から始めると動かず、少しずれた点（丸）から始めた経路は矢印の向きに中空（星）へ達する。

.. _adsorption-limits:

解釈と限界
----------

格子模型が表すのは、指定したサイトを占めた原子間の対の相互作用である。吸着に伴う電荷移動や基板の緩和、表面再構成は含まない。
実際の表面でセルを広げると、周期像の影響だけでなく、以前のセルでは周期が合わなかった再構成が現れることもある。
等しい個数の吸着原子をもつ二つのサイトの差を取れば、供給源のエネルギーは厳密に相殺する。
一方、電子状態や吸着高さの誤差はサイトごとに違いうるので、この相殺だけではサイトの順位の精度は保証できない。
例えばPt(111)上のCOでは、LDAやGGAが中空を最安定と予測し、低被覆で上サイトを占める実験と食い違った [AdsFeibelman2001]_。
候補間の差が小さいときほど、基板の厚さ、面内サイズ、スピン、分散力をそろえた比較が効く。

関連資料
--------

* :ref:`表面相図<surface-phase-diagram>`、:ref:`スラブ模型の収束<slab-convergence>`
* `GaN表面の相図 <https://example.quloud-platform.quemix.com/gan_surface/phase_diagram.html>`__ では、Gaの吸着サイトの選択が候補構造の安定領域をどう変えるかを読める。スラブと供給源の詳細は\ `再現用の計算条件 <https://example.quloud-platform.quemix.com/gan_surface/reproduction.html>`__\ にある。

参考文献
--------

* 吸着種間の相互作用とスラブの静電場 [SurfNeugebauer]_、リザーバーと平衡にある表面の自由エネルギー [SurfReuter]_。
* GaN表面の水素の相図 [AdsVandeWalle2002]_。

.. [AdsGrimme] S\. Grimme, “Semiempirical GGA-type density functional constructed with a long-range dispersion correction,”
   *J. Comput. Chem.* **27**, 1787–1799 (2006). https://doi.org/10.1002/jcc.20495
.. [AdsBoysBernardi1970] S\. F. Boys and F. Bernardi, “The calculation of small molecular interactions by the differences of separate total energies. Some procedures with reduced errors,”
   *Mol. Phys.* **19**, 553–566 (1970). https://doi.org/10.1080/00268977000101561
.. [AdsFeibelman2001] P\. J. Feibelman, B. Hammer, J. K. Nørskov, F. Wagner, M. Scheffler, R. Stumpf, R. Watwe and J. Dumesic, “The CO/Pt(111) puzzle,”
   *J. Phys. Chem. B* **105**, 4018–4025 (2001). https://doi.org/10.1021/jp002302t
.. [AdsVandeWalle2002] C\. G. Van de Walle and J. Neugebauer, “First-principles surface phase diagram for hydrogen on GaN surfaces,”
   *Phys. Rev. Lett.* **88**, 066103 (2002). https://doi.org/10.1103/PhysRevLett.88.066103
