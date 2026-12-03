.. _hubbard-model:

Hubbard模型と反強磁性の平均場解
===============================

水素原子を等間隔に並べ、上向きと下向きの電子に別々の軌道を許すと、原子間隔によっては隣の原子でスピン密度の符号が反転する解が得られる。
なぜこの解はエネルギーを下げるのか。その理由を、隣のサイトへの電子の移動と、同じサイトを二つの電子が占めたときの反発だけを残した模型で調べる。
まず2サイトで平均場解を厳密解と比べ、次に長い鎖でギャップと磁気秩序を区別する。

**前提知識**: :ref:`スピン制限・非制限計算<spin_restriction>`、:ref:`タイト・バインディング近似<tightbinding>`、
:ref:`半充填<half-filling>`、:ref:`有限鎖の準位<finite-chain>`、:ref:`SSH模型<tb-ssh>`、:ref:`軌道エネルギーとギャップ<orbital-energy-gap>`。

**学習目標**:

* 電子の移動と二重占有の競合をHubbard模型で表し、2サイトでスピン非制限解のエネルギーが下がる条件を導く。
* 半充填の一次元鎖で交替するスピン密度と軌道ギャップを結び、有限サイズと境界条件の効果を読み分ける。
* 電荷ギャップとスピン相関を使い、平均場が捉える反発の効果と、厳密解との違いを説明する。

.. _hubbard-hamiltonian:

ホッピングと同じサイトの反発
----------------------------

各サイトに直交した局在軌道を一つずつ置く。サイト :math:`i` にスピン :math:`\sigma` の電子を作る演算子を
:math:`\hat c^\dagger_{i\sigma}`、取り去る演算子を :math:`\hat c_{i\sigma}` とする。占有数を使うと、 **Hubbard模型** [Hubbard1963]_ のハミルトニアンを次のように書ける。

.. math::
   :label: hub-h

   \begin{aligned}
   \hat n_{i\sigma}&=\hat c^\dagger_{i\sigma}\hat c_{i\sigma},\\
   \hat H&=-t\sum_{\langle ij\rangle,\sigma}
       (\hat c^\dagger_{i\sigma}\hat c_{j\sigma}
        +\hat c^\dagger_{j\sigma}\hat c_{i\sigma})\\
      &\quad +U\sum_i\hat n_{i\uparrow}\hat n_{i\downarrow}.
   \end{aligned}

第1項では最近接の結合 :math:`\langle ij\rangle` を一度ずつ数える。隣へ電子が移る行列要素は
:math:`-t`\ （:math:`t>0`）で、\ :ref:`ホッピング積分<hopping-integral>`\ の規約に従った。
電子が複数サイトに広がると低い結合性の軌道を占められる。第2項は、同じ軌道を反対スピンの2電子が占めたときだけ
エネルギーを :math:`U>0` だけ上げる。裸のクーロン相互作用を局在軌道 :math:`w_i` に射影した値は

.. math::
   :label: hub-integral

   U_{\rm bare}=\iint |w_i(\boldsymbol r)|^2
   \frac{e^2}{4\pi\epsilon_0|\boldsymbol r-\boldsymbol r'|}
   |w_i(\boldsymbol r')|^2\,\mathrm d^3r\,\mathrm d^3r' .

実効模型の :math:`U` には、取り除いた軌道の電子による遮蔽が入りうる。以下では全サイトのエネルギーを等しくとり、
サイト間のクーロン相互作用を省く。半充填とは :math:`N` サイトに :math:`N` 電子がある場合で、二重占有と空サイトも許される。

.. _hubbard-mean-field:

二重占有を平均場で近似する
--------------------------

ある電子が感じる反発を、反対スピンの電子がそのサイトにいる平均の割合で置き換えよう。
:math:`\bar n_{i\sigma}=\langle\hat n_{i\sigma}\rangle` とし、占有数を平均とずれ :math:`\delta\hat n_{i\sigma}` に分ける。
二つのずれの積だけを落とすと、

.. math::
   :label: hub-mf

   \begin{aligned}
   \hat n_{i\uparrow}\hat n_{i\downarrow}
   &\simeq\bar n_{i\downarrow}\hat n_{i\uparrow}
       +\bar n_{i\uparrow}\hat n_{i\downarrow}
       -\bar n_{i\uparrow}\bar n_{i\downarrow}.
   \end{aligned}

これが共通の軸に沿ったスピンを扱うHartree–Fock（HF）平均場である。異なるスピンを混ぜない行列式では、逆スピン間の交換行列要素は消える。
上向きの電子はサイトごとに :math:`U\bar n_{i\downarrow}` のポテンシャルを感じ、その占有軌道から新しい :math:`\bar n_{i\uparrow}` が決まる。
下向きの電子にも同じ計算を行い、入力と出力の占有数が一致した状態が\ :ref:`自己無撞着解<scf-convergence>`\ である。
軌道エネルギーの和では相互作用を両スピンに一度ずつ数える。式\ :eq:`hub-mf`\ の最後の定数項を加えると全エネルギーになる。

半充填でサイトが等価なスピン制限解では :math:`\bar n_{i\uparrow}=\bar n_{i\downarrow}=1/2`。
一電子の準位はすべて :math:`U/2` だけ移動し、分散と軌道の形は :math:`U=0` のままになる。
スピン非制限解では、上向きと下向きの電子を別々のサイトに偏らせ、二重占有の確率を下げられる。

.. _magnetic-order:

磁気秩序と交替磁化
------------------

磁気秩序を記述するには、各サイトの平均スピンがどちらを向くかを指定する。
ここでは一つの軸に沿う **共線磁性** を扱う。強磁性では平均スピンが同じ向きに並ぶ。
反強磁性の最も簡単な例では、隣り合うサイトが属する二つの\ :ref:`部分格子<sublattice>`\ で平均スピンの向きが反転する。
格子間隔 :math:`a` の鎖に :math:`i=0,1,\ldots,N-1` と番号を付け、スピンを :math:`\hbar` 単位で表すと、

.. math::
   :label: hub-spin

   \begin{aligned}
   \hat S_i^z&=(\hat n_{i\uparrow}-\hat n_{i\downarrow})/2,\\
   m_i&=2\langle\hat S_i^z\rangle,\qquad
   m=\frac1N\sum_i(-1)^i\langle\hat S_i^z\rangle .
   \end{aligned}

:math:`m_i` は\ :ref:`原子スピン密度<lowdin>`\ と同じ電子数差、:math:`m` は1サイトあたりの **交替磁化** である。
サイトの占有数を1に保ち、均一な大きさで交替する状態を仮定すると、
:math:`\bar n_{i\sigma}=1/2+\sigma(-1)^i m`\ （:math:`\sigma=+1,-1`）。このとき
:math:`m_i=2(-1)^i m` であり、系全体のスピン密度の和が0でも、:math:`m` は0とは限らない。

.. _hubbard-two-site:

2サイトで比較する厳密解と平均場解
---------------------------------

まず一つの結合で結んだ2サイトに2電子を置く。:math:`S_z=0` の状態は、一方のサイトだけを二重占有する2通りと、
両サイトを一つずつ占める2通りの計4状態である。基底の左右の欄をサイト0、1の順に書く。一つずつ占める一重項と二重占有の対称な組合せは

.. math::
   :label: hub-dimer-basis

   \begin{aligned}
   |S\rangle&=(|\uparrow,\downarrow\rangle-|\downarrow,\uparrow\rangle)/\sqrt2,\\
   |D_+\rangle&=(|\uparrow\downarrow,0\rangle+|0,\uparrow\downarrow\rangle)/\sqrt2 .
   \end{aligned}

サイトごとに生成演算子を並べる規約では、ホッピングが :math:`|S\rangle` を左または右の二重占有に変える行列要素は
それぞれ :math:`-\sqrt2\,t` である。二つを足して :math:`\sqrt2` で割ると :math:`\langle D_+|\hat H|S\rangle=-2t` になる。
この二つの状態に対する行列と、その低い方の固有値は次のようになる。

.. math::
   :label: hub-dimer-exact

   H_{S,D_+}=\begin{pmatrix}0&-2t\\-2t&U\end{pmatrix},\qquad
   E_0=\frac{U-\sqrt{U^2+16t^2}}{2} .

残る二つは、左右反対称な二重占有 :math:`|D_-\rangle`\ （エネルギー :math:`U`）と、
両サイトを一つずつ占める三重項の :math:`S_z=0` 成分（エネルギー0）である。式\ :eq:`hub-dimer-exact`\ の
低い方の固有値はそれらを下回る。基底状態はスピン一重項で、各サイトのスピン密度は0である。

同じ2電子を一つの行列式で表すとどうなるか。上向き軌道の左右の振幅を :math:`(\cos\theta,\sin\theta)`、
下向きは逆の :math:`(\sin\theta,\cos\theta)` とする。両サイト間の広がりを表す
:math:`q=2\sin\theta\cos\theta` を使うと、ホッピングの期待値は両スピンの和で :math:`-2tq`、
二重占有の期待値は両サイトの和で :math:`q^2/2` である。従って

.. math::
   :label: hub-dimer-hf

   E_{\rm HF}(q)=-2tq+Uq^2/2,\qquad
   |m_0|=|m_1|=\sqrt{1-q^2},\qquad 0\le q\le1 .

制限解は :math:`q=1` で、エネルギーは :math:`-2t+U/2` となる。非制限計算では :math:`q` を変えられる。
:math:`\mathrm dE_{\rm HF}/\mathrm dq=-2t+Uq` より、:math:`U\le2t` では端点 :math:`q=1`、
:math:`U>2t` では :math:`q=2t/U` が最低となる。後者の全エネルギーは :math:`-2t^2/U` で、
どちらのスピンが左に偏るかによって等価な二つの解がある。これは\ :secref:`水素分子の解離<spin_restriction>`\ で
制限解から非制限解が分かれるCoulson–Fischer点に対応する [CF1949]_。

.. _superexchange:

強い反発のもとで働く超交換
--------------------------

:math:`U\gg t` で半充填なら、どのサイトにもほぼ1電子が残る。電子が隣へ移る中間状態には、
二重占有を作るエネルギー :math:`U` が要る。一重項はその二重占有状態と混ざってエネルギーを下げる。一方、
三重項はスピンを保存するホッピングでは二重占有の一重項へ移れない。
2サイトの厳密解を :math:`t/U` で展開すると、

.. math::
   :label: hub-exchange

   E_0=-\frac{4t^2}{U}+O(t^4/U^3),\qquad
   J\equiv E_{\rm triplet}-E_0\simeq\frac{4t^2}{U}>0 .

低エネルギーでは、隣接スピンの間に :math:`J(\hat{\boldsymbol S}_i\cdot\hat{\boldsymbol S}_j-1/4)` が働くのと同じである。
仮想的な電子の移動が生むこの反強磁性的交換を **超交換** という [HubAnderson1959]_。
電荷の移動を抑える大きな :math:`U` のもとでも、スピンの向きの組合せにはより小さなエネルギー差が残る。

.. _antiferromagnetic-mean-field:

半充填の周期鎖でギャップが開く条件
----------------------------------

均一な無限鎖の半充填、絶対零度を考える。反強磁性解では、上向きの電子にとって偶数サイトと奇数サイトの
ポテンシャルが :math:`U/2-Um` と :math:`U/2+Um` になる。電子の感じる周期は :math:`a` から :math:`2a` に倍化する。
二つの部分格子を基底に、エネルギーの原点を :math:`U/2` に移す。隣への二つのホッピングを足すと
:math:`\varepsilon_k=-t(e^{ika}+e^{-ika})=-2t\cos(ka)` となる位相の規約では、

.. math::
   :label: hub-band

   \begin{aligned}
   H_\sigma(k)&=\begin{pmatrix}-\sigma Um&\varepsilon_k\\
                         \varepsilon_k&\sigma Um\end{pmatrix},\\
   E_\pm(k)&=\pm E_k,\qquad E_k=\sqrt{\varepsilon_k^2+(Um)^2}.
   \end{aligned}

二種類のスピンの固有値は等しい。半充填では両スピンとも下のバンドだけを満たす。
折り畳んだゾーンの端 :math:`k=\pm\pi/(2a)` で :math:`\varepsilon_k=0` となり、
軌道ギャップは :math:`2U|m|` である。\ :ref:`SSH模型<tb-ssh>`\ も周期の倍化でギャップを開くが、
SSH模型で結合ごとに交替するのはホッピングで、Hubbard模型の反強磁性平均場でサイトごとに交替するのはスピン依存のポテンシャルである。

交替磁化の値は、占めた軌道の重みから決まる。下のバンドの射影行列は :math:`(I-H_\sigma/E_k)/2` なので、
1個の占有軌道の偶数・奇数サイトの重みの差は :math:`\sigma Um/E_k` になる。
式\ :eq:`hub-spin`\ のスピン差と因子 :math:`1/2` を入れると

.. math::
   :label: hub-self

   m=\frac1N\sum_{k\in {\rm RBZ}}\frac{Um}{E_k},\qquad
   1=\frac{U}{N}\sum_{k\in {\rm RBZ}}\frac1{E_k}\quad(m\ne0).

:math:`N` は元のサイト数で、縮小ゾーン（RBZ）には :math:`N/2` 個の波数がある。右辺にさらにスピン縮退の2を掛けない。
:math:`m=0` はもとの方程式の解として常に残る。どちらが低いかは式\ :eq:`hub-mf`\ の二重計数を補正した
1サイトあたりの全エネルギーで比べられる。

.. math::
   :label: hub-energy

   \frac{E_{\rm HF}}{N}=U(1/4+m^2)-\frac{2}{N}\sum_{k\in {\rm RBZ}} E_k .

無限鎖では任意の :math:`U>0` で非零の解の方が低い。半充填の二つのフェルミ点は波数 :math:`\pi/a` だけずらすと重なる
（ネスティング）。その近くで :math:`|\varepsilon_k|` はフェルミ点からの距離に比例する。
従って :math:`m\to0` で式\ :eq:`hub-self`\ の和を積分に移すと、端点付近の :math:`\int \mathrm dk/|k-k_{\rm F}|` が対数発散する。
:math:`m` を増すと和は減り、式\ :eq:`hub-energy`\ は非零の自己無撞着解で最小になる。
これは\ :ref:`Peierls不安定性<peierls-instability>`\ の小さな二量化によるエネルギー利得と同じ形の特異性である。
一様な強磁性への不安定性は別の応答で決まる。単純な平均場のStoner条件は
:math:`U D(E_{\rm F})>1` で、:math:`D` は常磁性バンドの1サイト・片スピンあたりの状態密度である [HubPenn1966]_。

.. _mott-insulator:

電荷ギャップとMott絶縁体
------------------------

電子を一つ入れる場合と一つ取り去る場合のエネルギーを比べると、絶縁性を直接調べられる。
同じ格子に :math:`N_{\rm e}` 個の電子を置いた基底状態の全エネルギーを :math:`E(N_{\rm e})` と書けば、
半充填の\ :ref:`電荷ギャップ（基本ギャップ）<ionization-affinity-gap>`\ は

.. math::
   :label: hub-charge

   \Delta_{\rm c}=E(N+1)+E(N-1)-2E(N) .

バンド絶縁体では、電子間の反発がなくても占有バンドと空バンドの間にギャップがある。
均一な半充填の鎖では非相互作用のバンドは途中までしか埋まらない。それでも反発によって電荷ギャップが開き、
熱力学極限で絶縁性を示す状態を **Mott絶縁体** と呼ぶ。極端な例は :math:`t=0` である。
半充填では反発をすべて避けられるが、電子を追加すれば必ず二重占有を一つ作るので、電荷ギャップは :math:`U` になる。

一次元の半充填Hubbard模型では、厳密解でも任意の :math:`U>0` で電荷ギャップが開く [HubLiebWu1968]_。
一方、絶対零度のスピン相関は長距離で減衰し、反強磁性の長距離秩序はない [HubEssler2005]_。
平均場では、静的なスピン密度の交替によって軌道ギャップが開く。これに対し、一次元鎖の厳密解では、静的な磁気秩序がなくても電荷ギャップは開く。有限温度の連続スピン対称性の破れを制限するMermin–Wagnerの定理 [HubMW1966]_ と、
ここでの絶対零度の結果は区別される。

.. _hubbard-example:

説明用の事例
------------

2サイトでのエネルギーとスピン密度
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

:numref:`fig-hub-dimer`\ は、2サイトの厳密解と行列式の解を同じ :math:`t` で比べたものである。
例えば :math:`U=4t` では制限解の全エネルギーは0、非制限解は :math:`-0.5t`、厳密解は約 :math:`-0.828t` となる。
非制限解は二重占有を減らして制限解より低くなるが、一重項の重ね合わせが得るエネルギーのすべては取り込めない。

.. figure:: images/hubbard_dimer.svg
   :name: fig-hub-dimer
   :width: 600px
   :align: center
   :alt: 反発がホッピングの2倍を超えると非制限解は制限解より低くなり、一方のサイトに有限のスピン密度が現れる。厳密解のスピン密度は全域で0。

   上は全エネルギー、下は分岐後に正のスピン密度をもつサイトの電子数差 :math:`m_0`。縦の一点鎖線は非制限解の分岐点である。

開放端と周期境界の有限鎖
~~~~~~~~~~~~~~~~~~~~~~~~

有限鎖ではフェルミ点が許された波数に含まれるかで、弱い反発への応答が変わる。
:numref:`fig-hub-chains`\ では半充填・絶対零度で各サイトの占有数を自己無撞着に求めた。
開放端では端と中央でスピン密度の大きさが異なるため、上段には式\ :eq:`hub-spin`\ のサイト平均を用いた。

.. figure:: images/hubbard_chains.svg
   :name: fig-hub-chains
   :width: 600px
   :align: center
   :alt: 弱い反発では開放端64サイトと周期62サイトの交替磁化は0で、周期64サイトだけが磁化をもつ。強い反発では3系列が近づく。

   上は交替磁化、下は最高占有・最低非占有の一電子準位差。記号は計算点。周期64サイトの上段の原点（三角の白抜き）は、縮退準位をスピン対称に占めた場合。

開放端64サイトでは :math:`U=0` で軌道ギャップが :math:`0.0967t` あり、弱い反発では交替磁化は生じない。
しきい値を求めるには、スピン対称な解に小さな局所スピン :math:`s_i=\langle\hat S_i^z\rangle` を与え、その変化が反復で増幅するかを調べる。
占有・空準位がギャップで隔たった閉殻で最初の一回の変化を一次までとると、
:math:`s_i^{\rm out}=U\sum_j\chi^0_{ij}s_j^{\rm in}` となる。
実数の無摂動軌道 :math:`\phi_\alpha(i)` の一次摂動から、占有軌道 :math:`\alpha` と空軌道 :math:`\beta` の寄与を足すと、

.. math::
   :label: hub-response

   \chi^0_{ij}=2\sum_{\alpha\,{\rm occ},\,\beta\,{\rm empty}}
       \frac{A_{i,\alpha\beta} A_{j,\alpha\beta}}{e_\beta-e_\alpha},
   \qquad A_{i,\alpha\beta}=\phi_\alpha(i)\phi_\beta(i).

ここで :math:`e_\alpha` は一電子準位である。最大固有値を :math:`\lambda_{\max}` とすると、交替する微小なスピン偏りが保たれるしきい値は
:math:`U_{\rm c}=1/\lambda_{\max}` である。開放端の16、32、64サイトでは :math:`U_{\rm c}/t=1.288,1.141,1.023` となる。
周期鎖でも :math:`N=4l+2` では\ :ref:`有限サイズのギャップ<fc-periodic-comparison>`\ があり、18、34、62サイトで
:math:`1.694,1.446,1.270` までしきい値が下がる。一方、周期64サイトでは :math:`k=\pm\pi/(2a)` の縮退準位が半分だけ埋まる。
このように縮退準位が半分だけ埋まる場合、任意の正の反発で二つのフェルミ点の重ね合わせが選ばれ、交替磁化が生じる。正の側から :math:`U` を0に近づけると、
式\ :eq:`hub-self`\ でフェルミ点の組から :math:`|m|=1/N` が残る。軌道ギャップ :math:`2U|m|` は0に近づく。

6サイト環に電子を出し入れする
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

周期6サイト、:math:`U=4t` で厳密対角化と非制限HFを比べる。
半充填では上・下が各3電子であり、占有配置は :math:`\binom{6}{3}^2=400` 通りである。
電荷ギャップには5、6、7電子それぞれで求めた全エネルギーを式\ :eq:`hub-charge`\ に入れた。
各電子数で上・下の数の差を最小にした。HFでも電子数ごとに軌道を緩和し、交替磁化をもつ初期値と12通りの乱数初期値から得た最も低い解を用いた。

.. list-table:: 6サイト環でのエネルギー、電荷ギャップ、スピン相関
   :header-rows: 1
   :widths: 54 23 23

   * - 量
     - 厳密対角化
     - 非制限HF
   * - 半充填の1サイトあたりのエネルギー :math:`E/(Nt)`
     - −0.6115
     - −0.4727
   * - 電荷ギャップ :math:`\Delta_{\rm c}/t`
     - 2.628
     - 2.745
   * - 交替磁化の大きさ :math:`|m|`
     - 0
     - 0.379
   * - 最近接 :math:`\langle\hat S_0^z\hat S_1^z\rangle`
     - −0.1089
     - −0.1688
   * - 向かい側 :math:`\langle\hat S_0^z\hat S_3^z\rangle`
     - −0.0469
     - −0.1448

この環には :math:`U=0` でも :math:`2t` の有限サイズギャップがある。従って表の正の電荷ギャップだけでは、
熱力学極限でMott絶縁体になるかは判定できない。また :math:`U=4t` の中性環のHF軌道ギャップは :math:`3.631t` である。一方、電子数を変えて軌道を緩和し、
全エネルギーの差から求めた表の電荷ギャップは :math:`2.745t` で、両者は一致しない。

厳密解でサイト0の平均スピンは0だが、隣との相関は負である。反対部分格子に属する2点を比べると、
最も遠いサイト3との相関の大きさは、隣との値の半分以下になる。HFではサイトの平均スピンが交互に向くので、
平均スピンの積は距離1でも3でも約 :math:`-0.1436` である。表の二点相関にはこの積に同じスピンの交換も加わる。
スピン :math:`\sigma` の一粒子密度行列を :math:`P^\sigma_{ij}=\langle\hat c^\dagger_{j\sigma}\hat c_{i\sigma}\rangle` とすると、
一行列式では異なるサイトについて

.. math::
   :label: hub-correlation

   \langle\hat S_i^z\hat S_j^z\rangle_{\rm HF}
   =\frac{m_i m_j}{4}
      -\frac{|P^\uparrow_{ij}|^2+|P^\downarrow_{ij}|^2}{4}\quad(i\ne j).

有限環の厳密解は、局所的に逆向きのスピンが現れやすいことを、一点の平均スピンを固定せずに表せる。

.. _hubbard-interpretation-limits:

解釈と限界
----------

水素原子のSTO-3Gの1s関数 [HubHehre1969]_ を式\ :eq:`hub-integral`\ に入れると、1中心のクーロン積分は約0.7746 Hartree（21.08 eV）になる。
3個の規格化したs型ガウス関数のすべての4重の組について積分し、縮約係数を掛けて足した値である。
水素原子鎖の事例で軌道ギャップから求めた有効ホッピングと組み合わせると、:math:`U_{\rm bare}/t` はおよそ11となる。
孤立原子の裸の積分とバンドからの推定値を組み合わせた桁の目安であり、水素鎖の遮蔽された :math:`U/t` を決定した値ではない。

鎖の結合の強弱とスピンの交替は、別々の対称性の破れである。等間隔・均一電荷のスピン制限Hubbard模型では
式\ :eq:`hub-mf`\ が変えるのはサイトエネルギーだけであり、結合を自発的に交替させる項がない。
実際の水素鎖のRHFに現れる\ :ref:`結合次数波<peierls-bond-order-wave>`\ を記述するには、サイト間の反発に由来する交換など、結合間の有効ホッピングを変える項が効く。
また開放端の近くでは、端そのものが並進対称性を破るため、有限鎖に見える交替から直ちにバルクの自発的な秩序は判定できない。サイト間反発を含む拡張Hubbard模型にも結合秩序をもつ領域がある [HubNakamura2000]_。
π電子系で長距離の反発まで扱う模型にPariser–Parr–Pople模型がある。

非制限の一行列式は系全体の :math:`S_z` を保っても、一重項と他の全スピンの成分を混ぜうる。
2サイトで分岐した解には局所スピン密度があり、一重項以外の全スピン成分も混ざる。この全スピン成分の混ざりを\ :ref:`スピン混入<spin_restriction>`\ と呼ぶ。
水素鎖の非制限Kohn–Sham（UKS）計算で現れる交替密度は、選んだ汎関数のもとでエネルギーを下げる密度である。
補助的なKohn–Sham行列式だけから、多電子の全スピンや長距離秩序は決められない。
有限の水素鎖のHF解の安定性はBénardとPaldus [HubBenard1980]_ が、原子間隔による絶縁性や磁気相関の変化はMottaら [HubMotta2020]_ が多体計算で調べている。

関連資料
--------

* :ref:`スピン制限と非制限<spin_restriction>`、:ref:`有限鎖の準位と境界条件<finite-chain>`、:ref:`軌道ギャップと基本ギャップ<ionization-affinity-gap>`
* :ref:`SSH模型<tb-ssh>`、:ref:`原子を固定した鎖の結合次数波<peierls-bond-order-wave>`
* `水素原子を並べると電子バンドは生まれるのか <https://example.quloud-platform.quemix.com/hydrogen_chain/band_formation.html>`__

参考文献
--------

* A\. Szabo and N. S. Ostlund, *Modern Quantum Chemistry*, スピン制限・非制限HFと基底関数の積分 [Szabo1996]_.

.. [Hubbard1963] J. Hubbard, “Electron correlations in narrow energy bands,” *Proc. R. Soc. Lond. A*
   **276**, 238–257 (1963), `doi:10.1098/rspa.1963.0204 <https://doi.org/10.1098/rspa.1963.0204>`__.
.. [HubAnderson1959] P. W. Anderson, “New approach to the theory of superexchange interactions,”
   *Phys. Rev.* **115**, 2–13 (1959), `doi:10.1103/PhysRev.115.2 <https://doi.org/10.1103/PhysRev.115.2>`__.
.. [HubPenn1966] D. R. Penn, “Stability theory of the magnetic phases for a simple model of the transition metals,”
   *Phys. Rev.* **142**, 350–365 (1966), `doi:10.1103/PhysRev.142.350 <https://doi.org/10.1103/PhysRev.142.350>`__.
.. [HubLiebWu1968] E. H. Lieb and F. Y. Wu, “Absence of Mott transition in an exact solution of the short-range, one-band model in one dimension,”
   *Phys. Rev. Lett.* **20**, 1445–1448 (1968), `doi:10.1103/PhysRevLett.20.1445 <https://doi.org/10.1103/PhysRevLett.20.1445>`__.
.. [HubEssler2005] F. H. L. Essler, H. Frahm, F. Göhmann, A. Klümper and V. E. Korepin,
   *The One-Dimensional Hubbard Model*, Cambridge University Press (2005).
.. [HubMW1966] N. D. Mermin and H. Wagner, “Absence of ferromagnetism or antiferromagnetism in one- or two-dimensional isotropic Heisenberg models,”
   *Phys. Rev. Lett.* **17**, 1133–1136 (1966), `doi:10.1103/PhysRevLett.17.1133 <https://doi.org/10.1103/PhysRevLett.17.1133>`__.
.. [HubHehre1969] W. J. Hehre, R. F. Stewart and J. A. Pople, “Self-consistent molecular-orbital methods. I. Use of Gaussian expansions of Slater-type atomic orbitals,”
   *J. Chem. Phys.* **51**, 2657–2664 (1969), `doi:10.1063/1.1672392 <https://doi.org/10.1063/1.1672392>`__.
.. [HubNakamura2000] M. Nakamura, “Tricritical behavior in the extended Hubbard chains,”
   *Phys. Rev. B* **61**, 16377–16392 (2000), `doi:10.1103/PhysRevB.61.16377 <https://doi.org/10.1103/PhysRevB.61.16377>`__.
.. [HubBenard1980] M. Bénard and J. Paldus, “Stability of Hartree–Fock solutions and symmetry breaking in the independent particle model,”
   *J. Chem. Phys.* **72**, 6546–6559 (1980), `doi:10.1063/1.439112 <https://doi.org/10.1063/1.439112>`__.
.. [HubMotta2020] M. Motta et al., “Ground-state properties of the hydrogen chain: dimerization, insulator-to-metal transition, and magnetic phases,”
   *Phys. Rev. X* **10**, 031058 (2020), `doi:10.1103/PhysRevX.10.031058 <https://doi.org/10.1103/PhysRevX.10.031058>`__.
