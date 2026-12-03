.. _surface-energy:

表面エネルギーと表面相図
========================

同じ結晶面でも、気相から原子を取り込むと、表面に並ぶ原子の数や配置が変わる。
原子数の異なる二つの構造のどちらが安定かを知るには、結晶表面のエネルギーに加え、
出入りした原子が気相で持っていた自由エネルギーも数える。これにより、分圧や温度を変えたときに
安定な表面が入れ替わる条件を求められる。

**前提知識**: :ref:`variable-cell-optimization`、:ref:`defect-formation`、:ref:`chemical-potential-limits`、:ref:`chemical-potential`

**学習目標**:

* スラブの二つの表面に由来するエネルギーをバルクの寄与から分け、層数と真空層に対する収束を判断する。
* 同じ裏面を持つスラブを用いて、組成の違う表面の安定性を比較する。
* 二原子分子の分配関数から気相の化学ポテンシャルを求め、表面相図の境界を温度と分圧に読み替える。

.. _slab-model:

結晶を板状に切り出すスラブ模型
------------------------------

周期境界条件で表面を作るには、調べたい格子面に平行な板（スラブ）と真空層を一つのセルに収めて繰り返す。
面内には無限に広い表面ができる。面内の格子定数は、対象の結晶を支えるバルクに合わせる。
セルを厚くする操作には二種類あり、それぞれ抑える相互作用が違う。

* 結晶の層を増やすと、表と裏の緩和や電子状態が分離し、中央の層がバルクに近づく。
* 真空を厚くすると、向かい合う周期像の電子密度の重なりが減る。スラブに双極子がある場合には静電場も検討する。

片方の厚さを固定してもう片方を増やし、表面エネルギーや候補間の差の変化を見ると、
どちらの有限サイズ効果が判定に残っているかを区別できる。

.. _surface-energy-definition:

等価な二面の表面エネルギー
--------------------------

単体のバルクから、上下の表面が等価なスラブを切り出す。
バルク1原子あたりのエネルギーを :math:`e_{\rm b}`、原子数を :math:`N`、片面の面積を :math:`A` とすれば、
静止格子での表面エネルギー（片面・単位面積あたり）は、厚いスラブの極限で

.. math::
   :label: surf-gamma

   \gamma=\lim_{N\to\infty}\frac{E_{\rm slab}(N)-N e_{\rm b}}{2A}

となる。スラブとバルクのエネルギー差は二つの表面を作る仕事である。例えば表面が一つのセルにつき二つとも同じように再構成すれば、
その仕事を :math:`2A` で割ると片面の値になる。多成分の系では、各元素の原子数 :math:`N_i` に対応する
リザーバーからの寄与 :math:`\sum_i N_i\mu_i` を引く。上下の終端が異なると、この方法で得るのは二面の平均である。

.. _slab-convergence:

層数に比例して増える参照エネルギーの誤差
----------------------------------------

厚いスラブのエネルギーを :math:`E_{\rm slab}(N)=N e_{\rm b}+2A\gamma+r_N` と書く。
ここで :math:`r_N` は両面が独立になると消える補正である。別計算で得た参照値が
:math:`e_{\rm ref}=e_{\rm b}-\delta` なら、有限の :math:`N` で見積もった表面エネルギーは

.. math::
   :label: surf-reference-drift

   \gamma_N^{\rm ref}=\gamma+\frac{r_N}{2A}+\frac{N\delta}{2A}

となる。厚さとともに小さくなるはずの :math:`r_N` と違い、参照の小さな誤差は層数とともに増幅される。
この誤差を抑えるには、バルクとスラブで格子定数、基底、逆空間の積分精度をそろえる。

同じ断面・終端で層を増やした一連の :math:`E_{\rm slab}` からも参照を取れる。
隣り合う厚さでエネルギー差を追加原子数で割る方法 [SurfBoettger]_ と、
厚い領域で直線に当てはめる方法 [SurfFM]_ がある。後者では傾きがバルク1原子のエネルギー、
切片が二面の過剰エネルギーになる。薄いスラブの両面が干渉する領域を含めれば、切片にも誤差が残る。

.. _slab-passivation:

非対称スラブの裏面と擬水素
--------------------------

一方の面だけを再構成・\ :ref:`吸着<adsorption-energy>`\ させると、裏面の結合が切れたまま残ることがある。
裏面の原子をバルク位置に固定すると土台の変形を抑えられる。未結合の軌道（ダングリングボンド）を
水素や擬水素で終端すると、そこに生じる状態と表面の電子とのやりとりを抑えられる。
裏面のどの原子座標を固定するかと、ダングリングボンドに何個の電子を供給するかは、別々に決める。

四配位のIII–V族化合物を結合ごとに数えると、III族は :math:`3/4` 個、V族は :math:`5/4` 個の価電子を
各結合に供給する。裏面のIII族には :math:`5/4` 個、V族には :math:`3/4` 個を供給する擬水素を置くと
結合あたり2電子になる [SurfShiraishi]_ 。分数はこの模型で擬水素に与える価数を表す。
表面再構成での占有の目安には電子計数則がある [SurfPashley]_ 。
同じ面積・裏面終端・固定条件の候補を比べると、表裏が十分に分離した極限で裏面の寄与が差から消える。

.. _dipole-correction:

真空中の電場と双極子補正
------------------------

中性の板でも、表側と裏側で電荷の分布が違えば面に垂直な双極子を持ちうる。
孤立した板の静電ポテンシャルは、十分遠くでは両側で別々の定数に近づく。これを周期的につなぐと、
真空に人工的な一様電場が生じ、ポテンシャルが傾く。真空中に補償する双極子層を置く双極子補正は、
この人工的な電場を打ち消す [SurfNeugebauer]_ [SurfBengtsson]_ 。
補正後も真空厚を増やしたときのエネルギー差と、真空領域のポテンシャルが平らになるかが、周期像の影響の指標になる。

.. _surface-gibbs-energy:

組成が変わるときの表面のギブズエネルギー
----------------------------------------

温度 :math:`T`、リザーバーの化学ポテンシャル :math:`\mu_i` が一定なら、スラブからリザーバーの寄与を
引いた量で表面を比べられる。第一原理熱力学では、これをスラブのギブズエネルギー :math:`G_{\rm slab}` と
気相の熱力学から組み立てる [SurfReuter]_ 。片面の面積で割った **両面の和** を :math:`\Omega_{\rm cell}` と書けば

.. math::
   :label: surf-excess

   \Omega_{\rm cell}=\frac{G_{\rm slab}-\sum_i N_i\mu_i}{A}
      =\Omega_{\rm top}+\Omega_{\rm back}.

対称スラブでは :math:`\Omega_{\rm top}=\Omega_{\rm cell}/2` である。非対称スラブでも裏面を共通にすれば、
候補間の :math:`\Delta\Omega_{\rm cell}` が、調べたい片面の差 :math:`\Delta\Omega_{\rm top}` を直接与える。
固体の体積仕事と候補間の振動自由エネルギー差が小さいとき、:math:`G_{\rm slab}` の差を静止格子の全エネルギー差で近似する。

バルクとの平衡条件は独立に選べる :math:`\mu_i` の数を減らす。例えばAB結晶なら
:math:`\mu_{\rm A}+\mu_{\rm B}=g_{\rm AB}`\ （右辺は式単位あたり）なので、
:math:`N_{\rm A}g_{\rm AB}+(N_{\rm B}-N_{\rm A})\mu_{\rm B}` をリザーバーの寄与として引ける。
単体の析出や競合する結晶相が許す\ :ref:`化学ポテンシャルの範囲<chemical-potential-limits>`\ の中で、
この残りの変数を動かす。気体分子と原子の交換が平衡にあると、例えば :math:`\mu_{\rm B}=\mu_{{\rm B}_2}/2` と書ける。

.. _gas-chemical-potential:

気体の分配関数から温度依存性を求める
------------------------------------

理想気体の分圧依存性は\ :eq:`thermo-ideal-gas-mu`\ で決まる。ここでは、標準圧力
:math:`p^\circ=1\,\mathrm{bar}` での温度依存性を、気体1分子が取れる状態の数から求める。
分子の並進にBoltzmann統計を使える希薄な二原子気体について、分子の電子エネルギーの極小 :math:`E_{\rm tot}` を基準にする。
質量 :math:`m` の分子1個の分配関数と熱波長は

.. math::
   :label: surf-molecular-q

   q=e^{-E_{\rm tot}/k_{\rm B}T}
      \frac{V}{\Lambda^3} q_{\rm rot}q_{\rm vib}q_{\rm el},
   \qquad \Lambda=\frac{h}{\sqrt{2\pi m k_{\rm B}T}}.

並進には体積 :math:`V` が入る。同種分子 :math:`N` 個では区別のつかない入れ替えを除き
:math:`Z=q^N/N!` となる。正準分配関数から得るのはHelmholtz自由エネルギー :math:`F` である。
Stirlingの公式と :math:`pV=Nk_{\rm B}T` を使うと

.. math::
   :label: surf-gas-mu

   \begin{aligned}
   F&=-k_{\rm B}T\ln Z\simeq-Nk_{\rm B}T[\ln(q/N)+1],\\
   \mu&=\frac{F+pV}{N}=-k_{\rm B}T\ln(q/N).
   \end{aligned}

回転には剛体回転子、振動には調和振動子を使う。回転定数 :math:`B_{\rm e}` と調和振動の波数
:math:`\tilde\nu` はともに長さの逆数で、エネルギーに直す係数は :math:`hc` である。
電子励起を無視できる温度で基底電子状態の縮重度を :math:`g_{\rm el}` とすると

.. math::
   :label: surf-internal-q

   q_{\rm rot}\simeq\frac{k_{\rm B}T}{s hcB_{\rm e}},\qquad
   q_{\rm vib}=\frac{\exp[-hc\tilde\nu/(2k_{\rm B}T)]}
                   {1-\exp[-hc\tilde\nu/(k_{\rm B}T)]},\qquad q_{\rm el}=g_{\rm el}.

回転の和を積分で近似する条件は :math:`k_{\rm B}T\gg hcB_{\rm e}` である。
対称数 :math:`s` は同核二原子分子で2、異核で1である。ここでは熱化学表の慣例に合わせ、核スピンの一定の重みを除く。
振動準位を井戸の底から測ると、最低準位でもエネルギーは :math:`hc\tilde\nu/2` である。これが振動分配関数の分子の指数因子を与える。

:math:`V/N=k_{\rm B}T/p` を入れると並進項の体積が消え、標準状態の値は

.. math::
   :label: surf-gas-standard

   \mu^\circ(T)-E_{\rm tot}=-k_{\rm B}T
    \ln\!\left[\frac{k_{\rm B}T}{p^\circ\Lambda^3}\,
               q_{\rm rot}q_{\rm vib}g_{\rm el}\right]

となる。右辺は1分子あたりで、分圧 :math:`p` では :math:`k_{\rm B}T\ln(p/p^\circ)` を加える。
電子エネルギーに零点エネルギーをあらかじめ足して基準とする場合は、:math:`q_{\rm vib}` の分子を1にする。
両方に入れると零点エネルギーを二重に数える。

.. _surface-phase-diagram:

表面相図の傾きと相境界
----------------------

片面の余分な原子数を :math:`n_j` とし、候補 :math:`j` の片面・単位面積あたりの
ギブズエネルギーを :math:`\Omega_j` と書く。基準 :math:`\mu^{\rm ref}` からの差を
:math:`\Delta\mu=\mu-\mu^{\rm ref}`、:math:`\Delta\mu=0` での片面セルあたりの過剰量を :math:`C_j` とすれば

.. math::
   :label: surf-phase-lines

   \Omega_j=\frac{C_j-n_j\Delta\mu}{A},\qquad
   \Delta\mu_{jk}=\frac{C_j-C_k}{n_j-n_k}\quad(n_j\ne n_k).

原子を多く含む面ほど、気相の化学ポテンシャルが上がると大きく安定化する。
各 :math:`\Delta\mu` で最も低い直線をたどった線が表面相図を与え、その線上の交点で安定相が入れ替わる。
二原子分子を供給源に選んだときは、境界 :math:`\Delta\mu_{jk}` と温度を決めれば境界の分圧も決まる。

.. math::
   :label: surf-boundary-pressure

   \ln(p_{jk}/p^\circ)=
   \frac{2(\mu^{\rm ref}+\Delta\mu_{jk})-\mu^\circ_{{\rm B}_2}(T)}{k_{\rm B}T}.

.. _surface-example:

説明用の事例：層数、気相、表面相図
-----------------------------------

**スラブの層数。** fcc(100)面を切り出し、格子定数 :math:`a=1.55\sigma`、
距離 :math:`2.5\sigma` 未満で働くLennard–Jones相互作用 :math:`4\epsilon[(\sigma/r)^{12}-(\sigma/r)^6]` を使う。
面内の基本セルは1層あたり1原子、:math:`A=a^2/2`、層間隔は :math:`a/2` である。
真空を相互作用距離より厚く取り、切った結合の寄与だけを比べるため原子を緩和しない。
面に垂直な方向に :math:`k` 層隔たった隣接ベクトルは、:math:`N` 層の板では
:math:`\max(N-|k|,0)` 回使える。この数を対のエネルギーに掛けて足し、二重計数を除くため2で割った。

.. figure:: images/surface_slab_layers.svg
   :name: fig-surface-layers
   :width: 590px
   :alt: 同じ格子和を使うと3層から一定。バルク参照を1原子あたり0.02だけ低くすると厚いほど表面エネルギーが増える。

   片面・単位面積あたりの表面エネルギー。丸はスラブと同じ相互作用で求めたバルク参照、
   四角は参照を :math:`0.02\epsilon` 下げた場合。点線は最後の8点への直線当てはめで得た切片を :math:`2A` で割った値。

:numref:`fig-surface-layers`\ の丸は3層で :math:`2.647\,\epsilon/\sigma^2` に達し、切片からも同じ値を得る。
この模型では3層先までしか相互作用が届かない。一方、誤った参照で求めた四角は20層で
:math:`2.813\,\epsilon/\sigma^2` となり、厚くしても改善しない。

**気体の温度依存性。** H₂、N₂、O₂の基底状態の分光定数 [SurfHuber]_ と\ :eq:`surf-gas-standard`\ から、
300〜1500 Kで気体の寄与を求めた。回転定数と振動波数の組（cm⁻¹）は順に
(60.853, 4401.21)、(1.99824, 2358.57)、(1.4456, 1580.19) である。
次表の振動の列には零点エネルギーを含めた。O₂の基底状態は三重項なので、電子項の分だけ化学ポテンシャルが :math:`k_{\rm B}T\ln 3` 下がる。

.. list-table:: 標準圧力での化学ポテンシャルと1000 Kでの内訳（電子エネルギー基準、eV/分子）
   :header-rows: 1

   * - 気体
     - 並進
     - 回転
     - 振動
     - 電子
     - 計（1000 K）
   * - H₂
     - −1.264
     - −0.150
     - +0.273
     - 0
     - −1.142
   * - N₂
     - −1.604
     - −0.445
     - +0.143
     - 0
     - −1.905
   * - O₂
     - −1.621
     - −0.472
     - +0.089
     - −0.095
     - −2.100

熱化学表と比較するにはエネルギーの原点をそろえる。JANAFのギブズエネルギー関数
:math:`\Phi(T)=-[G^\circ_{\rm m}(T)-H^\circ_{\rm m}(298.15\,{\rm K})]/T` は1 molあたりの量である。
模型の298.15 Kのエンタルピーには並進と体積仕事、回転、零点を含む振動の内部エネルギーを足す。
Chaseの熱化学データ [SurfChase]_ に対するShomate近似からは、標準モルエントロピーと
298.15 Kからのエンタルピー変化を使って同じ関数を求められる。

.. list-table:: 温度による化学ポテンシャルの変化とギブズエネルギー関数の照合
   :header-rows: 1

   * - 気体
     - 化学ポテンシャル（300 → 1500 K）
     - 300 K
     - 1000 K
     - 1500 K
   * - H₂
     - −0.042 → −2.034
     - 130.34 / 130.68
     - 145.14 / 145.54
     - 154.16 / 154.65
   * - N₂
     - −0.359 → −3.125
     - 191.56 / 191.61
     - 206.64 / 206.71
     - 216.17 / 216.28
   * - O₂
     - −0.450 → −3.400
     - 205.08 / 205.15
     - 220.75 / 220.87
     - 230.81 / 231.00

化学ポテンシャルは :math:`\mu^\circ-E_{\rm tot}`\ （eV/分子）。右3列は :math:`\Phi` の模型値 / 熱化学データの近似値（J mol⁻¹ K⁻¹）。

軽いH₂は回転準位の間隔が広く、低温側では回転の積分近似が粗い。模型には回転と振動の結合、
振動の非調和性、電子励起も入れていない。一定の縮重度や零点の基準の違いをそろえた後にも、小さな差が残る。

**仮想的な三つの終端。** 面積10 Å²のセルで余分な原子が0、1、2個のとき、
:math:`C_j` をそれぞれ0.90、0.60、0.50 eVとした。これは直線の読み方を見るための模式値である。

.. figure:: images/surface_phase_lines.svg
   :name: fig-surface-phase
   :width: 590px
   :alt: 化学ポテンシャルを上げると、最も低い直線が余分な原子0個、1個、2個の順で交代する。

   片面のギブズエネルギー。線種は片面セルに加えた原子の個数、太い部分は各条件で最も低い候補、
   縦の点線は安定な候補が交代する化学ポテンシャルを表す。

:numref:`fig-surface-phase`\ では、左から順に原子を1個ずつ多く含む候補が選ばれ、
相境界は :math:`\Delta\mu=-0.30,-0.10\,\mathrm{eV}` にある。
余分な原子が0個と2個の候補を表す直線も交わるが、その交点では1個の候補の :math:`\Omega_j` がさらに低い。したがって、この交点は相境界にならない。

例えば交換する原子をH、基準を孤立H₂の電子エネルギーの半分とする。
300 Kでの分子の値 :math:`\mu^\circ-E_{\rm tot}=-0.04249\,\mathrm{eV}` を\ :eq:`surf-boundary-pressure`\ に入れると、
1個と2個の境界（原子あたり−0.10 eV）は、水素分圧 :math:`2.26\times10^{-3}\,\mathrm{bar}` に対応する。

.. _surface-interpretation-limits:

解釈と限界
----------

温度とともに無視しにくくなるのは、候補間のエントロピー差である [SurfReuter]_ 。
例えば1セルあたり0.05 eVの静的な差に対し、振動や吸着原子の配置に由来する
エントロピー差が :math:`k_{\rm B}` なら、約580 Kで :math:`T|\Delta S|` が並ぶ。
これは仮定した差から決まる尺度であり、どの表面にも共通する温度ではない。
競合する構造のエネルギーが近い場合には、比較的低温でも相の順序や境界が変わりうる。

相図で最安定と呼べるのは、与えた候補と許した交換過程の範囲内である。初期の\ :ref:`吸着サイト<adsorption-sites>`\ が異なると、
:ref:`構造最適化<structure-optimization>`\ で別の局所極小に達することがある。また成長中には、
供給した気体の分圧と、表面が平衡にあると仮定した分圧が一致するとは限らない。
`GaN表面の相図と分圧モデルの適用範囲 <https://example.quloud-platform.quemix.com/gan_surface/phase_diagram.html#gan-scope>`__ では、
気相の供給条件をどのように表面の比較に用いたかを読める。

関連資料
--------

* :ref:`chemical-potential-limits`、:ref:`chemical-potential`
* `GaN表面の相図 <https://example.quloud-platform.quemix.com/gan_surface/phase_diagram.html>`__

参考文献
--------

* D\. A. McQuarrie, *Statistical Mechanics*, University Science Books. 理想気体の分子分配関数。

.. [SurfBoettger] J\. C. Boettger, “Nonconvergence of surface energies obtained from thin-film calculations,” *Phys. Rev. B* **49**, 16798 (1994). https://doi.org/10.1103/PhysRevB.49.16798
.. [SurfFM] V\. Fiorentini and M. Methfessel, “Extracting convergent surface energies from slab calculations,” *J. Phys.: Condens. Matter* **8**, 6525 (1996). https://doi.org/10.1088/0953-8984/8/36/005
.. [SurfShiraishi] K\. Shiraishi, “A new slab model approach for electronic structure calculation of polar semiconductor surface,” *J. Phys. Soc. Jpn.* **59**, 3455 (1990). https://doi.org/10.1143/JPSJ.59.3455
.. [SurfPashley] M\. D. Pashley, “Electron counting model and its application to island structures on molecular-beam epitaxy grown GaAs(001) and ZnSe(001),” *Phys. Rev. B* **40**, 10481 (1989). https://doi.org/10.1103/PhysRevB.40.10481
.. [SurfNeugebauer] J\. Neugebauer and M. Scheffler, “Adsorbate-substrate and adsorbate-adsorbate interactions of Na and K adlayers on Al(111),” *Phys. Rev. B* **46**, 16067 (1992). https://doi.org/10.1103/PhysRevB.46.16067
.. [SurfBengtsson] L\. Bengtsson, “Dipole correction for surface supercell calculations,” *Phys. Rev. B* **59**, 12301 (1999). https://doi.org/10.1103/PhysRevB.59.12301
.. [SurfReuter] K\. Reuter and M. Scheffler, “Composition, structure, and stability of RuO₂(110) as a function of oxygen pressure,” *Phys. Rev. B* **65**, 035406 (2001). https://doi.org/10.1103/PhysRevB.65.035406
.. [SurfHuber] K\. P. Huber and G. Herzberg, *Constants of Diatomic Molecules* (1979), NIST Chemistry WebBook, 基底電子状態の分光定数。 `H₂ <https://webbook.nist.gov/cgi/cbook.cgi?ID=C1333740&Mask=1000>`__ 、`N₂ <https://webbook.nist.gov/cgi/cbook.cgi?ID=C7727379&Mask=1000>`__ 、`O₂ <https://webbook.nist.gov/cgi/cbook.cgi?ID=C7782447&Mask=1000>`__ 。
.. [SurfChase] M\. W. Chase, Jr., *NIST-JANAF Thermochemical Tables*, 4th ed. (1998). NIST Chemistry WebBook の標準状態の熱化学関数とShomate係数。 `H₂ <https://webbook.nist.gov/cgi/cbook.cgi?ID=C1333740&Mask=1>`__ 、`N₂ <https://webbook.nist.gov/cgi/cbook.cgi?ID=C7727379&Mask=1>`__ 、`O₂ <https://webbook.nist.gov/cgi/cbook.cgi?ID=C7782447&Mask=1>`__ 。
