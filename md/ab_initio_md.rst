.. _ab-initio-md:

第一原理分子動力学：BOMDとCPMD
================================

同じ初期構造と核速度から分子を振動させても、電子をどう動かすかによって、計算した振動の周期が変わりうる。
Born–Oppenheimer分子動力学（BOMD）は、核が動くたびに電子のエネルギーを最小化する。
Car–Parrinello分子動力学（CPMD）は、電子軌道に慣性を与え、動いていく最小点に軌道を追随させる。
この慣性が周期とエネルギーの収支にどう現れるかを調べる。

**前提知識**: :ref:`原子に働く力の求め方<md-force-evaluation>`、:ref:`拘束とRATTLE<shake-rattle>`、:ref:`SCFの収束<scf-convergence>`。

**学習目標**:

* 二つの運動方程式から、それぞれの方法で保存量に含めるエネルギーを選ぶ。
* 電子の最も遅い振動と最も速い振動が、それぞれどの条件を制限するか説明する。
* 振動数と計算コストを比べるときに、仮想質量、時間刻み、軌跡の長さをどうそろえるか判断する。

.. _bomd:

核配置ごとに電子を最小化するBOMD
----------------------------------

核の質量を :math:`m_I`、位置を :math:`\boldsymbol r_I`、核配置全体を :math:`\boldsymbol R` とする。
大文字の :math:`I` は核、小文字の :math:`i` は占有軌道を数える。以下は原子単位で書き、
各スピン軌道に電子1個を入れる。核間の反発も含むKohn–Sham全エネルギーを :math:`E_{\rm KS}` と書く。
占有軌道を正規直交条件の下で最小化すると、核配置だけの関数（Born–Oppenheimer面）が得られる。

.. math::
   :label: aimd-bo-surface

   \begin{aligned}
   U_{\rm BO}(\boldsymbol R)
      &=\min_{\langle\psi_i|\psi_j\rangle=\delta_{ij}}
                      E_{\rm KS}[\{\psi_i\};\boldsymbol R],\\
   m_I\ddot{\boldsymbol r}_I&=-\nabla_I U_{\rm BO}(\boldsymbol R).
   \end{aligned}

軌道が最小点にあれば、許された軌道変化によるエネルギーの一次変化はゼロになる。
基底が核の位置に依存しなければ（平面波や実空間格子）、基底が完全でなくても、エネルギーの核座標への陽な依存性から力を評価できる（Hellmann–Feynman力）。
原子に追随する有限基底では、基底が動くことによるPulay力も必要になる。
セルを固定し、熱浴を外すと、核の運動エネルギーと :math:`U_{\rm BO}` の和が連続時間で保存する。

実際のBOMDでは\ :ref:`SCFの停止条件<scf-convergence-criteria>`\ が力の精度を左右する。
前のステップの軌道や密度を\ :ref:`次の初期値<scf-initial-guess>`\ に外挿すれば、解が近いときは反復を減らせる。
しかし最小化を途中で止めた力には初期値の影響が残り、保存量が一方向にずれることがある。
時間刻みを固定してSCFを厳しくしたときと、力の精度を保って刻みを半分にしたときの変化を分けて調べる。
初期推定に補助変数を使う拡張ラグランジアンBOMDもある [ScfNiklasson]_。

.. _cpmd-lagrangian:

軌道にも運動方程式を与えるCPMD
--------------------------------

CPMDでは、正規直交した軌道を核と一緒に時間積分する [MdCarParrinello1985]_。
核の運動エネルギーを :math:`K_{\rm n}`、軌道の仮想運動エネルギーを :math:`K_{\rm e}` と書く。
ここでは複素軌道とその複素共役を独立に変分し、仮想質量 :math:`\mu_{\rm e}` の規約を次式で定める。

.. math::
   :label: aimd-cp-l

   \begin{aligned}
   K_{\rm n}&=\tfrac12\sum_I m_I|\dot{\boldsymbol r}_I|^2,\qquad
   K_{\rm e}=\mu_{\rm e}\sum_i\langle\dot\psi_i|\dot\psi_i\rangle,\\
   L&=K_{\rm n}+K_{\rm e}-E_{\rm KS}\\
    &\quad+\sum_{ij}\Lambda_{ij}(\langle\psi_i|\psi_j\rangle-\delta_{ij}).
   \end{aligned}

:math:`\Lambda` はエルミートな未定乗数行列である。核に依存しない固定基底を使う。
軌道は長さ1に規格化してあるので、:math:`\mu_{\rm e}` の次元は質量ではなく質量×長さ\ :math:`^2`\ （エネルギー×時間\ :math:`^2`\ ）で、原子単位では :math:`m_{\rm e}a_0^2` を単位とする。
核速度に関する偏微分は :math:`m_I\dot{\boldsymbol r}_I` で、核座標に関する偏微分は軌道を固定した負のエネルギー勾配である。
軌道については :math:`\dot\psi_i^*` による偏微分が :math:`\mu_{\rm e}\dot\psi_i`、
:math:`\psi_i^*` によるエネルギーの汎関数微分が :math:`\hat H_{\rm KS}\psi_i` になる。
したがってEuler–Lagrange方程式は

.. math::
   :label: aimd-cp-motion

   \begin{aligned}
   m_I\ddot{\boldsymbol r}_I&=-\left.\nabla_I E_{\rm KS}\right|_{\{\psi_i\}},\\
   \mu_{\rm e}|\ddot\psi_i\rangle
       &=-\hat H_{\rm KS}|\psi_i\rangle+\sum_j\Lambda_{ij}|\psi_j\rangle .
   \end{aligned}

軌道方程式では、ラグランジアンに入る :math:`-E_{\rm KS}` の微分が第1項の負号を与える。
右辺最後の項が正規直交条件を保つ。時間離散化では\ :ref:`RATTLE型の拘束<shake-rattle>`\ によって、
更新後の軌道に :math:`\langle\psi_i|\psi_j\rangle=\delta_{ij}` を、軌道速度にはその時間微分がゼロという条件を課せる。
この軌道の運動に実在の電子の質量や励起寿命を対応させることはできない。

.. _cp-conserved-energy:

何を足せば保存量になるか
--------------------------

外部とのエネルギー交換がなく、ラグランジアンが時間に陽に依存しないとき、CPMDでは次の和が保存する。

.. math::
   :label: aimd-cp-energy

   E_{\rm ext}=K_{\rm n}+E_{\rm KS}+K_{\rm e},\qquad
   E_{\rm phys}=K_{\rm n}+E_{\rm KS}.

連続時間の運動方程式では、核と軌道に働く力（エネルギー勾配の負）の仕事率を足すと
:math:`-dE_{\rm KS}/dt` になる。拘束力の仕事率は正規直交条件の時間微分に比例し、ゼロである。
したがって :math:`\Delta E_{\rm phys}=-\Delta K_{\rm e}` である。
ここで物理的なエネルギーとして追跡する :math:`E_{\rm phys}` は、その時刻のCP軌道で評価している。
同じ構造でも、軌道が張る占有空間が最小点から外れれば :math:`E_{\rm KS}` はBO面より高い。

計算では二つの時系列を読む。拡張系の和 :math:`E_{\rm ext}` の変動は積分や拘束の精度を反映する。
他方、:math:`K_{\rm e}` には核に軌道が追随するだけでも周期的な揺らぎが生じる。
その平均が多数の核振動周期にわたり増え続ければ、核から仮想自由度へエネルギーが流れている。
拡張系の和が一定でも、この加熱は起こりうる。軌跡から核配置を取り出して電子だけを最小化すれば、
その瞬間に軌道がBO面からどれだけエネルギーの高い状態にあるかも測れる。

.. _cp-adiabaticity:

断熱分離を制限する電子の遅い振動
----------------------------------

軌道が核の運動に追随するには、電子の最も遅い仮想振動も、核の最も速い振動より十分速い必要がある。
この条件の起源を、核と有効ポテンシャルを固定した1電子の模型で見る。
占有固有軌道 :math:`|i\rangle` に空の固有軌道 :math:`|a\rangle` を少量混ぜ、
振幅 :math:`z` を変えても軌道の長さが1に保たれるようにする。それぞれの固有値を :math:`\epsilon_i,\epsilon_a` とすれば

.. math::
   :label: aimd-orbital-gap

   \begin{aligned}
   |\psi\rangle&=\sqrt{1-|z|^2}\,|i\rangle+z|a\rangle,\\
   \langle\psi|\hat H|\psi\rangle-\epsilon_i
     &=(\epsilon_a-\epsilon_i)|z|^2 .
   \end{aligned}

微小振動のラグランジアンは :math:`\mu_{\rm e}|\dot z|^2-(\epsilon_a-\epsilon_i)|z|^2` である。
:math:`z^*` について変分すれば調和振動の式と断熱分離の目安が得られる。

.. math::
   :label: aimd-electronic-band

   \begin{aligned}
   \mu_{\rm e}\ddot z&=-(\epsilon_a-\epsilon_i)z,\qquad
   \omega_{ia}^2=(\epsilon_a-\epsilon_i)/\mu_{\rm e},\\
   \omega_{\rm n}^{\max}&\ll\omega_{\rm e}^{\min}
                \ \sim\sqrt{E_{\rm gap}/\mu_{\rm e}} .
   \end{aligned}

ここで :math:`E_{\rm gap}` は占有状態と空状態の間の最小のエネルギー差である。
軌道を混ぜても占有空間が変わらない回転は数えない。自己無撞着な密度応答を含めるとエネルギーの曲率も変わるので、
上式のギャップは振動数の目安にとどまる。
Pastoreら [AimdPastore1991]_ やMarxとHutterの教科書 [AimdMarxHutter2009]_ は、二重占有の軌道でエネルギーを占有数2で数え、
仮想運動エネルギーは占有数で重み付けしない規約を使うので、同じ式を :math:`\omega_{ia}=[2(\epsilon_a-\epsilon_i)/\mu]^{1/2}` と書く。
同じ数値の仮想質量でも振動数が :math:`\sqrt2` 倍違うので、計算ソフトの仮想質量を本文の式に入れるときは、その規約を確かめる。ギャップが小さい系や金属では、振動数の分離を保ちにくい。
軌道にも熱浴を付ける手法はあるが、分離が成り立つかは軌跡で確かめる必要がある。

.. _cp-time-step:

時間刻みを制限する電子の速い振動
----------------------------------

時間積分にとって厳しいのは振動数の上端である。角振動数 :math:`\omega` の調和振動に速度Verlet法を適用し、
速度を消去すると、連続する3点の変位 :math:`q_j` が満たす式を得る。
:math:`q_j\propto e^{ij\phi}` を代入すると

.. math::
   :label: aimd-verlet-bound

   \begin{aligned}
   q_{j+1}-2q_j+q_{j-1}&=-(\omega\Delta t)^2 q_j,\\
   \cos\phi&=1-\tfrac12(\omega\Delta t)^2 .
   \end{aligned}

正の :math:`\omega,\Delta t` に対し、任意の初期値で解が有界であるための必要十分条件は :math:`\omega\Delta t<2` である。
平面波基底で一様な仮想質量を使うと、高いエネルギーの空状態の曲率は運動エネルギーに支配されるので、
電子の上端の尺度はカットオフ :math:`E_{\rm cut}` から :math:`\omega_{\rm e}^{\max}\approx\sqrt{E_{\rm cut}/\mu_{\rm e}}` となり、刻みの上限はおよそ :math:`2\sqrt{\mu_{\rm e}/E_{\rm cut}}` である。
実空間格子では格子間隔 :math:`h` が :math:`E_{\rm cut}` の役割を果たし、上端の曲率は :math:`h^{-2}` に比例する。
核と軌道の全モード中で最大の :math:`\omega` を使って刻みを決める。上限に近い刻みでは軌道が発散しなくても周期の誤差が大きい。

仮想質量を上げると上端が下がり、大きな刻みを使える反面、下端も核の振動に近づく。
さらに軌道が核に追随する慣性は核振動の\ :ref:`質量補正<cp-frequency-shift>`\ として現れ、BO面での振動より遅くなりうる [IrTangney]_。

.. _aimd-cost:

同じ物理時間を計算する費用
----------------------------

長さ :math:`t_{\rm obs}` の軌跡を得る時間は、およそ :math:`(t_{\rm obs}/\Delta t)` と1ステップの所要時間の積である。
BOMDでは一つの核配置でSCFを何回反復したかが効く。CPMDは通常、1ステップに1回、新しい配置・軌道で力と軌道の勾配を評価し、
さらに正規直交条件を満たす計算を行う。ステップが軽くても、刻みを小さくすれば同じ物理時間に要するステップ数は増える。
比べたい振動数や保存量の精度を先にそろえ、平衡化後に何周期を測れたかで費用を比べる。

.. _aimd-example:

説明用の事例：最小点が核と一緒に動く二つのばね
------------------------------------------------

核の変位を :math:`X`、軌道を表す実変数を :math:`c` とする。核のばね定数 :math:`K`、電子のばね定数 :math:`k_{\rm e}`、
最小点の移動量を決める係数 :math:`g` を使い、エネルギーを次のように定める。

.. math::
   :label: aimd-springs

   E(X,c)=\tfrac12 K X^2+\tfrac12 k_{\rm e}(c-gX)^2.

BOでは各配置で :math:`c=gX` を選ぶので、核質量を :math:`M` とすると :math:`\omega_{\rm BO}=\sqrt{K/M}` である。
CPでは :math:`c` に実座標の運動エネルギー :math:`\mu\dot c^2/2` を与える。ここでの :math:`\mu` は一つの実変数に対する係数で、:math:`c` は規格化した軌道ではないので、:math:`\mu_{\rm e}` とは直接対応しない。
二つの力を求め、変位が同じ角振動数で揺れる解を代入すると、振動数は次の行列式の二つの正の根から決まる。

.. math::
   :label: aimd-coupled-modes

   \det\begin{pmatrix}
       K+k_{\rm e}g^2-M\omega^2 & -k_{\rm e}g\\
       -k_{\rm e}g & k_{\rm e}-\mu\omega^2
   \end{pmatrix}=0 .

模型単位で :math:`M=K=g=1,\ k_{\rm e}=16` とし、両法で :math:`X(0)=1`、初速度をゼロにそろえる。
CPの軌道変数は電子の最小点 :math:`c(0)=gX(0)=1` から、速度ゼロで始める。
時間刻み0.004で100時間単位まで速度Verlet法で積分した。
:math:`\mu=0.04,\,0.25` で低い方の角振動数をBOの角振動数で割ると、固有値からは順に0.98054、0.89330となる。
軌跡の :math:`X` が正から負にゼロを横切る時刻の平均間隔からは0.98054、0.89326を得る。
:math:`c\simeq gX` と置けば、核に加わる質量は :math:`\Delta M=\mu g^2` になる。これを\ :eq:`irx-cp-frequency`\ に入れたCP対BOの振動数比は
0.98058、0.89443で、\ :numref:`aimd-modes-fig`\ の左で二つの線が近いことに対応する。

.. _aimd-modes-fig:

.. figure:: images/aimd_modes.svg
   :width: 680px
   :alt: 仮想質量を増すと低いモードの振動数が下がり、核と軌道の間で交換するエネルギーが増える。

   左の実線は低いモードの固有振動数、破線は質量補正による近似を、ともにBOの振動数で割ったもの。
   右は最初の7時間単位を示す。仮想運動エネルギーが増えた分（実線）だけ物理的なエネルギーが下がる（破線）。同じ色の2本が同じ仮想質量に対応する。

初期にゼロだった仮想運動エネルギーは、100時間単位の間にそれぞれ最大0.02122、0.12307になった。
物理的なエネルギーの変動幅（最大値と最小値の差）も0.02122、0.12307である。
一方、二つを足した保存量の変動幅はどちらも約 :math:`2.0\times10^{-6}` に収まる。
同じ積分精度でも、仮想質量によって物理的なエネルギーに現れる揺らぎは大きく違う。

高い方の固有振動数は発散の境界を予測する。:math:`\mu=0.25` では :math:`2/\omega_{\max}=0.22333` である。
初期条件をそろえて100ステップ進めると、刻み0.22では有界だが、0.23では拡張系のエネルギーが初期値の :math:`10^{39}` 倍を超える。
この境界を決めるのは、図の左で比べた低いモードより速い方のモードである。

.. _aimd-limits:

解釈と限界
----------

この模型には1個の電子変数しかなく、実際の分子で選ぶべき仮想質量や時間刻みを予言できない。
模型での有界なエネルギー交換と、実際の多モード系での仮想自由度の持続的な加熱も区別する必要がある。
実系で振動数の差を調べるには、同じ汎関数・基底・初期核配置・核速度を使い、
CPの初期軌道を電子基底状態から用意する。刻みを縮めた後にも差が残れば、仮想質量を変えたときのピーク移動と
仮想運動エネルギーの推移を合わせて調べられる。両手法ともここでは核を古典的に扱っており、核の零点運動やトンネル効果は含まない。

関連資料
--------

* :ref:`電子状態の初期値<scf-initial-guess>`、:ref:`振動スペクトルと仮想質量<cp-frequency-shift>`
* `CO₂の赤外スペクトル <https://example.quloud-platform.quemix.com/co2_ir/ir_spectrum.html>`__ では、同じ核の初期条件でBOMDとCPMDの振動を比較している。`軌跡の計算条件 <https://example.quloud-platform.quemix.com/co2_ir/reproduction.html>`__ に各手法の条件がある。

参考文献
--------

* CarとParrinelloによる拡張ラグランジアンの提案 [MdCarParrinello1985]_。
* Pastore、Smargiassi、BudaによるCPMDの断熱性の解析 [AimdPastore1991]_。
* MarxとHutterによる第一原理分子動力学の教科書 [AimdMarxHutter2009]_。
* TangneyとScandoloによるBO面からの力の偏りと質量補正の解析 [IrTangney]_。
* Niklassonによる拡張ラグランジアンBOMD [ScfNiklasson]_。

.. [AimdPastore1991] G. Pastore, E. Smargiassi and F. Buda, “Theory of ab initio molecular-dynamics calculations,”
   *Phys. Rev. A* **44**, 6334–6347 (1991), `doi:10.1103/PhysRevA.44.6334 <https://doi.org/10.1103/PhysRevA.44.6334>`__.
.. [AimdMarxHutter2009] D. Marx and J. Hutter, *Ab Initio Molecular Dynamics: Basic Theory and Advanced Methods*
   (Cambridge University Press, 2009), `doi:10.1017/CBO9780511609633 <https://doi.org/10.1017/CBO9780511609633>`__.
