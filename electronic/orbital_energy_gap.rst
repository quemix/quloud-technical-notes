.. _orbital-energy-gap:

軌道エネルギーとエネルギーギャップ
==================================

分子から電子を1個取り去るのに必要なエネルギーは、電子を取り去った後の状態にも依存する。
一方、中性分子の軌道エネルギーは、中性分子だけを計算すれば得られる。
この二つの量の関係は、Hartree–Fock法とKohn–Sham法で異なる。
この区別は、有限鎖のHOMO–LUMOギャップや結晶のバンドギャップを解釈するときにも重要になる。

**前提知識**: :ref:`スピン制限・非制限計算とFock行列<spin_restriction>`、:ref:`Kohn–Sham法<kohn-sham-dft>`、:ref:`交換相関汎関数<exchange-correlation-functional>`。

**学習目標**:

* 電子数を増減した全エネルギーから、垂直イオン化エネルギー、電子親和力、基本ギャップを求める。
* Koopmansの定理における軌道の凍結と、Janakの定理における占有数による微分を区別する。
* 軌道ギャップと基本ギャップの差を、分数の電子数に対するエネルギーの傾きから説明する。

.. _ionization-affinity-gap:

電子を取り去るエネルギーと付け加えるエネルギー
--------------------------------------------------

中性の有限系が :math:`N` 個の電子をもつとする。同じ原子核を同じ位置に固定し、
電子数 :math:`M` での基底状態の全エネルギーを :math:`E(M)` と書く。
真空中に静止した自由電子のエネルギーをゼロとすると、電子を1個取り去るのに必要なエネルギー :math:`I` と、
電子を1個加えるときに放出されるエネルギー :math:`A` は

.. math::
   :label: orbital-gap-ia

   I=E(N-1)-E(N),\qquad A=E(N)-E(N+1)

となる。これらが **イオン化エネルギー** と **電子親和力** である。ここで「垂直」とは、
電子数を変える間に原子核の位置を変えないことを指す。電荷状態ごとに構造を緩和して得る
断熱イオン化エネルギーと区別する。以下で陰イオンの基底状態を使う厳密な関係は、
電子を加えた系が束縛される場合を考える。

同じ中性系を無限に離して二つ用意し、片方から他方へ電子を1個移すと、一方は陽イオン、
他方は陰イオンになる。二つの電荷の間の相互作用は無限遠で消えるので、必要なエネルギーは
:math:`I-A` である。これが電荷の **基本ギャップ** である。

.. math::
   :label: orbital-gap-fundamental

   E_{\rm g}=I-A=E(N+1)+E(N-1)-2E(N).

この差をHF法や密度汎関数法で評価する **ΔSCF法** では、電荷状態ごとに軌道を自己無撞着に最適化し、残りの電子が電子数の変化に応じて再配置できるようにする。
ただし、各電荷状態に同じ近似を使っても、全エネルギーの誤差が差を取ることで完全に打ち消されるとは限らない。

.. _koopmans-theorem:

Hartree–Fock法で軌道を凍結すると何が消えるか
---------------------------------------------

正準Hartree–Fock（HF）軌道では、Fock演算子の固有値が軌道エネルギーである。
基底関数の表示では :math:`FC=SC\varepsilon` の :math:`F` がFock行列、:math:`S` が重なり行列、
:math:`C` が軌道係数である。スピンも含めた占有軌道の集合を :math:`O`、
一電子演算子の対角成分を :math:`h_{ii}`、占有軌道間のCoulomb積分と交換積分を
:math:`J_{ij},K_{ij}` とする。核間反発 :math:`E_{\rm nn}` まで含む行列式のエネルギーと固有値は

.. math::
   :label: orbital-gap-hf

   E_{\rm HF}(N)=E_{\rm nn}+\sum_{i\in O} h_{ii}
   +\tfrac12\sum_{i,j\in O}(J_{ij}-K_{ij}),\qquad
   \varepsilon_k=h_{kk}+\sum_{j\in O}(J_{kj}-K_{kj}).

ここで :math:`J_{ij}` は二つの軌道密度の静電相互作用、:math:`K_{ij}` は軌道を交換した積分で、
異なるスピン間では :math:`K_{ij}=0` となる。:math:`J_{kk}=K_{kk}` なので自己相互作用は残らない。

占有スピン軌道 :math:`k` から電子を1個取り去り、全ての軌道の形を凍結する。
一電子項からは :math:`h_{kk}` が消える。二電子項では :math:`i=k` の行と :math:`j=k` の列が
同じ寄与を与え、この2が式\ :eq:`orbital-gap-hf`\ の :math:`1/2` を相殺する。したがって

.. math::
   :label: orbital-gap-koopmans

   E_{\rm HF}^{\rm frozen}(N-1;k)-E_{\rm HF}(N)
   =-h_{kk}-\sum_{j\in O}(J_{kj}-K_{kj})=-\varepsilon_k .

この等式が **Koopmansの定理** [Koopmans1934Gap]_ である。最高被占有軌道（HOMO）から
取り去る場合、凍結した行列式のエネルギー差 :math:`-\varepsilon_{\rm H}` が第一イオン化エネルギーの近似となる。
陽イオンの軌道を緩和すれば、変分的に最適化できる範囲が広がり、同じ中性HF解を基準にした
ΔSCFの :math:`I` は凍結した値以下になる。実測値との比較には、
中性と陽イオンの相関エネルギーの差も含まれる。緩和を省く誤差と相関を省く誤差が
部分的に打ち消し合えば、凍結した値の方が実験に近い場合もある。

.. _janak-theorem:

Kohn–Sham固有値は占有数に対するエネルギーの傾き
------------------------------------------------

Kohn–Sham（KS）法では、相互作用する電子系の密度をもつ補助系を解く。
軌道 :math:`i` の占有数 :math:`n_i` を連続に変え、各占有数で規格化した軌道を最適化する。
微分可能な区間では、軌道の微小変化によるエネルギーの一次変分は停留条件により消える。
残るのは汎関数の占有数への陽な依存である。KS方程式の左辺の演算子を :math:`\hat h_{\rm KS}` と書けば、

.. math::
   :label: orbital-gap-janak

   \frac{\partial E}{\partial n_i}
   =\langle\psi_i|\hat h_{\rm KS}|\psi_i\rangle=\varepsilon_i .

これが **Janakの定理** [Janak1978Gap]_ である。例えばHOMOの占有を0から1へ増やして
陽イオンから中性へ連続につなぐ場合、軌道が同じ枝をたどるなら、全エネルギーの変化は
固有値の積分になる。

.. math::
   :label: orbital-gap-occupation-integral

   E(N)-E(N-1)=\int_0^1 \varepsilon_{\rm H}(n)\,dn .

占有数を変える区間でエネルギーの傾きが変わる場合、端点での :math:`-\varepsilon_{\rm H}` と垂直イオン化エネルギー :math:`I` は一般には一致しない。
したがって、近似汎関数が式\ :eq:`orbital-gap-janak`\ を満たすという事実だけでは、Kohn–Sham固有値がイオン化エネルギーを与えるとはいえない。

.. _derivative-discontinuity:

分数電子数での直線性と微分の不連続
----------------------------------

厳密な基底状態理論で、平均電子数が整数の間にある孤立系を考える。
隣り合う整数の基底状態が安定なとき、平均 :math:`N+\eta`\ （:math:`0\le\eta\le1`）は
:math:`N` 電子と :math:`N+1` 電子の状態を重み :math:`1-\eta,\eta` で混合した集団で表せる。
この集団のエネルギーは整数点を結ぶ直線の上にある [PPLB1982Gap]_。

.. math::
   :label: orbital-gap-piecewise

   E(N+\eta)=(1-\eta)E(N)+\eta E(N+1),\qquad
   E(N-\eta)=(1-\eta)E(N)+\eta E(N-1).

平均電子数を :math:`M` と書く。整数 :math:`N` の左側では電子を増やす向きが
陽イオンから中性へ向かうので傾きは :math:`-I`、右側では中性から陰イオンへ向かうので :math:`-A` である。
左右の傾きの差が式\ :eq:`orbital-gap-fundamental`\ と一致する。

.. math::
   :label: orbital-gap-slopes

   \mu^-=\left.\frac{\partial E}{\partial M}\right|_{N^-}=-I,\quad
   \mu^+=\left.\frac{\partial E}{\partial M}\right|_{N^+}=-A,\quad
   \mu^+-\mu^-=I-A .

左の区間で占有数が変わるのは中性系のHOMOである。真空準位を基準にすれば、
式\ :eq:`orbital-gap-janak`\ と式\ :eq:`orbital-gap-slopes`\ から、厳密なKS法では
:math:`\varepsilon_{\rm H}(N^-)=-I` となる。こちらの等式は、軌道の凍結を仮定しない。

右の区間では、中性の最低空軌道（LUMO）に電子が入り始める。整数をまたぐと
局所KSポテンシャルの交換相関部分に定数のずれ :math:`\Delta_{\rm xc}` が現れ、
電子数を右から整数に近づけたときの部分占有軌道の固有値は :math:`-A` になる。
一方、中性系で読み取る :math:`\varepsilon_{\rm L}(N^-)` は左側のポテンシャルの固有値である。
両者の差がこのずれに等しい
[PerdewLevy1983Gap]_ [ShamSchlueter1983Gap]_。これが交換相関汎関数の **微分の不連続** である。

.. math::
   :label: orbital-gap-discontinuity

   -A=\varepsilon_{\rm L}(N^-)+\Delta_{\rm xc},\qquad
   E_{\rm g}=
   \underbrace{\varepsilon_{\rm L}(N^-)-\varepsilon_{\rm H}(N^-)}_{E_{\rm g}^{\rm KS}}
   +\Delta_{\rm xc} .

:math:`E_{\rm g}^{\rm KS}` の二つの固有値は同じ中性KSポテンシャルのもとで求める。
通常のLDA・GGAは密度やその勾配の滑らかな関数で、この定数の跳びをもたない。
有限系でのエネルギーも整数点の間でしばしば下に膨らみ、中性HOMOの傾きは区間平均ほど負にならない。
このため、:math:`-\varepsilon_{\rm H}` が :math:`I` を過小評価することが多い [MoriSanchez2008Gap]_。
近似汎関数の整数点にも誤差があるので、実験ギャップとの差をそのまま厳密な :math:`\Delta_{\rm xc}` とはみなせない。

説明用の事例：分子・有限鎖・結晶
--------------------------------

**気相分子の垂直イオン化**　H₂OとNH₃はいずれも中性で閉殻だが、電子を1個除くと
不対電子が一つ残る。垂直イオン化を比較するには、中性を一重項のRHFまたはRKS-PBE、
陽イオンを同じ核配置で二重項のUHFまたはUKS-PBEとして扱う。各手法で比較する量は
中性の :math:`-\varepsilon_{\rm H}` と、式\ :eq:`orbital-gap-ia`\ のΔSCF値の二つである。

.. list-table:: 分子の比較に用いる固定核配置と、気相光電子分光による第一垂直イオン化エネルギー
   :header-rows: 1

   * - 分子
     - 結合長 (Å)
     - 結合角
     - 実験 :math:`I` (eV)
   * - H₂O
     - O–H　0.958
     - H–O–H　104.5°
     - 12.62
   * - NH₃
     - N–H　1.012
     - H–N–H　106.7°
     - 10.85

実験値はNIST Chemistry WebBookの光電子分光のうち、どちらもKimuraらの垂直値を取った。
`水 <https://webbook.nist.gov/cgi/cbook.cgi?ID=C7732185&Mask=20#Ion-Energetics>`_ と
`アンモニア <https://webbook.nist.gov/cgi/cbook.cgi?ID=C7664417&Mask=20#Ion-Energetics>`_ の同じ表には
振動基底状態間のしきい値も収録されている。上の構造は比較用の入力である。
PySCF [Sun2020Gap]_ の分子比較にはaug-cc-pVTZを用いる。価電子の形を変えられる三重ゼータと
分極関数を含み、拡散関数が軌道の外側の裾を表せる。HF・PBEの電子相関の扱いの違いは基底を広げても残る。

.. list-table:: 第一垂直イオン化エネルギーの計算値（PySCF 2.15.1、aug-cc-pVTZ、単位eV）
   :header-rows: 1

   * - 分子
     - HF :math:`-\varepsilon_{\rm H}`
     - HF ΔSCF
     - PBE :math:`-\varepsilon_{\rm H}`
     - PBE ΔSCF
     - 実験
   * - H₂O
     - 13.89
     - 10.99
     - 7.25
     - 12.80
     - 12.62
   * - NH₃
     - 11.69
     - 9.39
     - 6.18
     - 10.96
     - 10.85

HFでは、凍結した値 :math:`-\varepsilon_{\rm H}` が実験より1.3 eV（H₂O）と0.8 eV（NH₃）大きく、
軌道を緩和したΔSCFは逆に1.6 eVと1.5 eV小さい。緩和で下がる2.9 eVと2.3 eVの一部を、相関の欠落が打ち消している。
このため凍結した値の方が実験に近い。PBEの :math:`-\varepsilon_{\rm H}` は実験より5.4 eVと4.7 eV小さいが、
同じ汎関数のΔSCFは実験と0.2 eV以内で合う。PBEで固有値だけが大きく外れるのは、HOMOの固有値が
整数点の左側での傾きであり、区間 :math:`[N-1,N]` の平均の傾き :math:`-I` ではないためである（前節）。

**有限水素鎖の長さ依存性**　\ `水素原子鎖の計算事例 <https://example.quloud-platform.quemix.com/hydrogen_chain/band_formation.html>`_\ と同じく、
水素を1.8 Å間隔で一直線上に置き、両端をつながず核を固定し、STO-3G基底を使う。
中性鎖の原子数 :math:`L` と電子数 :math:`N` は等しい。荷電状態を作るときは原子数を :math:`L` に保ち、
電子数だけを :math:`L-1,L+1` に変える。

伸びた鎖では、スピンを制限した中性解より、隣り合う原子にαとβの電子が偏った対称性の破れた解の方が
低くなりうる（\ :secref:`スピン制限計算とスピン非制限計算<spin_restriction>`）。電荷状態ごとに制限の有無を変えると、
全エネルギーの基準がそろわない。実際、中性をRHF、イオンをUHFで解くと、16原子では陽イオンの方が中性より低くなり、
:math:`I` が負になった。そこで下表のΔSCFでは、3つの電荷状態をすべてスピン非制限で解いた。
3通りの初期推定から始め、内部安定性解析で不安定な方向をたどって得た安定な解のうち、最も低いものを採った。
制限した軌道ギャップは中性の制限解（RHF、RKS-PBE）から求め、事例のPsi4の値と2 meV以内で一致した。

.. list-table:: 水素鎖のHFの軌道ギャップとΔSCFの基本ギャップ（PySCF 2.15.1、STO-3G、単位eV）
   :header-rows: 1

   * - 原子数 :math:`L`
     - 制限解の軌道ギャップ
     - 非制限の中性解の :math:`\langle\hat S^2\rangle`
     - 非制限解の軌道ギャップ
     - ΔSCFの :math:`E_{\rm g}`
   * - 2
     - 12.12
     - 0.89
     - 21.26
     - 18.25
   * - 4
     - 9.32
     - 1.70
     - 20.35
     - 16.95
   * - 8
     - 7.09
     - 3.31
     - 19.81
     - 17.04
   * - 16
     - 5.68
     - 6.53
     - 19.58
     - 17.12

.. list-table:: 水素鎖のPBEの軌道ギャップとΔSCFの基本ギャップ（PySCF 2.15.1、STO-3G、単位eV）
   :header-rows: 1

   * - 原子数 :math:`L`
     - 制限解の軌道ギャップ
     - 非制限の中性解の :math:`\langle\hat S^2\rangle`
     - 非制限解の軌道ギャップ
     - ΔSCFの :math:`E_{\rm g}`
   * - 2
     - 3.81
     - 0.00
     - 3.81
     - 14.92
   * - 4
     - 2.33
     - 0.00
     - 2.33
     - 9.57
   * - 8
     - 1.30
     - 1.91
     - 4.20
     - 7.88
   * - 16
     - 0.69
     - 3.57
     - 3.77
     - 6.63

RKS-PBEの軌道ギャップは16原子で0.69 eVまで縮むが、同じ汎関数のΔSCFの基本ギャップは6.6 eVあり、
10倍近い開きがある。中性の固有値の差から基本ギャップを読めないのは、分子のイオン化エネルギーと同じである。
PBEでも8原子以上ではスピンの対称性が破れた中性解の方が低く、その軌道ギャップは制限解より大きい。
HFでは2原子から対称性が破れ、:math:`\langle\hat S^2\rangle` は原子数とともに増える。
非制限解の軌道ギャップは制限解の1.8〜3.4倍になり、ΔSCFの基本ギャップは鎖長によらず約17 eVである。
HFでは、どちらの軌道ギャップもΔSCFの基本ギャップと一致しない。

STO-3Gでは各Hに空間基底関数が1個しかなく、陰イオンの追加電子が広がる自由度が足りない。
表のすべての鎖で、STO-3Gの電子親和力 :math:`A` は負になった（追加した電子が束縛されない）。
4原子の同じ核配置で基底をaug-cc-pVTZに広げると、:math:`A` はHFで −6.25 eVから +0.28 eV、
PBEで −1.79 eVから +2.58 eVに変わり、ΔSCFの基本ギャップはHFで16.95 eVから10.98 eV、
PBEで9.57 eVから7.50 eVに下がった。したがって、STO-3GのΔSCFの値は基本ギャップの大きさの目安にならない。
一方、PBEの軌道ギャップは2.33 eVから1.95 eVへの変化にとどまり、軌道ギャップが基本ギャップよりずっと小さいという結論は
広い基底でも変わらない。初期推定によって別の安定解に収束した例もあり（4原子のHFの陰イオンなど）、
採った解が真の基底状態である保証はない。

**結晶Siのバンドギャップ**　結晶では、価電子帯の最高点と伝導帯の最低点の固有値差が軌道ギャップになる。
Siは間接ギャップをもち、二つの端の波数が異なる。TranとBlahaが報告したダイヤモンド構造のSiの値は
PBEで0.57 eV、同論文が比較に用いた実験ギャップは1.17 eVである [TranBlaha2017Gap]_。
実験値は低温に対応する。Bludauらの2–300 Kの吸収測定で得た間接ギャップの低温側の外挿値は1.170 eVである [Bludau1974Gap]_。
この計算での過小評価は0.60 eVである。ほかに、軌道に依存する交換を取り入れるハイブリッド汎関数や、
電子の付加・除去に対応する準粒子エネルギーを求めるGW近似がある [TranBlaha2017Gap]_。

.. _optical-vs-fundamental-gap:

光学ギャップと励起子
--------------------

光を吸収すると、系の中で電子が励起され、元の軌道に正孔が残る。この過程で全電子数は変わらない。
基底状態のエネルギーを :math:`E_0(N)`、光学遷移が許される最低の励起状態のエネルギーを
:math:`E_{\rm bright}(N)` とすれば、対応する **光学ギャップ** は

.. math::
   :label: orbital-gap-optical

   E_{\rm opt}=E_{\rm bright}(N)-E_0(N).

電子と正孔がクーロン引力で束縛された状態を励起子と呼ぶ。
直接ギャップをもつ結晶で、バンド端の電子・正孔対から生じる励起子への光学遷移が許される場合、離れた電子・正孔対を作るしきい値 :math:`E_{\rm g}` と光学ギャップとの差 :math:`E_{\rm b}=E_{\rm g}-E_{\rm opt}` が、その励起子の束縛エネルギーとなる。
一方、Siのような間接ギャップ結晶では、光子の運動量だけでは波数の差を補えず、フォノンも吸収端に影響する。
したがって、遷移の選択則やフォノン過程を考慮せずに光吸収端を基本ギャップと見なすと、異なる励起過程を比較することになる。

.. _gap-interpretation-limits:

解釈と限界
----------

:ref:`開放端の有限鎖の軌道ギャップ<homo-lumo-gap-open-chain>`\ は、単純な一電子模型でも長さと境界条件に依存する。
有限鎖のΔSCFで求める基本ギャップにも、余分な電荷を有限領域に置く効果が入る。
無限鎖の電荷ギャップを求めるには原子間隔と境界条件をそろえて鎖長を増やし、
各長さで電子を増減したエネルギー差がどの値へ近づくかを調べる必要がある。

水素原子間の距離が長く、複数の電子配置が競合すると、単一行列式のHFや近似KS法の
ΔSCFが多電子系の基本ギャップを再現する保証はない。スピンを制限した中性解よりも
対称性の破れた解が低い場合がある。上の軌道ギャップの大小だけでは、絶縁体か金属かは判定できない。
`水素原子鎖の計算事例の文献4 <https://example.quloud-platform.quemix.com/hydrogen_chain/band_formation.html#id16>`_ で紹介されている密度行列繰り込み群（DMRG）の研究は原子間隔1.4 Åを扱っており、
1.8 Åの鎖とは条件が異なる。

陰イオンの扱いにはもう一つ条件がある。有限の基底に電子を閉じ込めると、真空へ逃げる電子にも
離散的な軌道が得られる。ΔSCFの電子親和力の符号、拡散関数を加えたときの安定性、電子の空間分布が、
追加電子を束縛した系としてその値を読めるかの判断材料となる。

関連資料
--------

* :ref:`スピン制限計算とスピン非制限計算<spin_restriction>`
* `水素原子鎖のバンド形成とDMRG研究への参照（事例の文献4） <https://example.quloud-platform.quemix.com/hydrogen_chain/band_formation.html>`_
* `水素原子鎖の計算条件と数値データ <https://example.quloud-platform.quemix.com/hydrogen_chain/reproduction.html>`_

参考文献
--------

* A\. Szabo and N. S. Ostlund, *Modern Quantum Chemistry*, Ch. 3（HFの軌道エネルギーと凍結軌道近似）.

.. [Koopmans1934Gap] T. Koopmans, *Physica* **1**, 104–113 (1934),
   `doi:10.1016/S0031-8914(34)90011-2 <https://doi.org/10.1016/S0031-8914(34)90011-2>`_.
.. [Janak1978Gap] J. F. Janak, *Physical Review B* **18**, 7165–7168 (1978),
   `doi:10.1103/PhysRevB.18.7165 <https://doi.org/10.1103/PhysRevB.18.7165>`_.
.. [PPLB1982Gap] J. P. Perdew, R. G. Parr, M. Levy and J. L. Balduz, Jr.,
   *Physical Review Letters* **49**, 1691–1694 (1982), `doi:10.1103/PhysRevLett.49.1691 <https://doi.org/10.1103/PhysRevLett.49.1691>`_.
.. [PerdewLevy1983Gap] J. P. Perdew and M. Levy, *Physical Review Letters* **51**, 1884–1887 (1983),
   `doi:10.1103/PhysRevLett.51.1884 <https://doi.org/10.1103/PhysRevLett.51.1884>`_.
.. [ShamSchlueter1983Gap] L. J. Sham and M. Schlüter, *Physical Review Letters* **51**, 1888–1891 (1983),
   `doi:10.1103/PhysRevLett.51.1888 <https://doi.org/10.1103/PhysRevLett.51.1888>`_.
.. [Sun2020Gap] Q. Sun et al., *Journal of Chemical Physics* **153**, 024109 (2020),
   `doi:10.1063/5.0006074 <https://doi.org/10.1063/5.0006074>`_.
.. [TranBlaha2017Gap] F. Tran and P. Blaha, *Journal of Physical Chemistry A* **121**, 3318–3325 (2017),
   `doi:10.1021/acs.jpca.7b02882 <https://doi.org/10.1021/acs.jpca.7b02882>`_.
.. [MoriSanchez2008Gap] P. Mori-Sánchez, A. J. Cohen and W. Yang, *Physical Review Letters* **100**, 146401 (2008),
   `doi:10.1103/PhysRevLett.100.146401 <https://doi.org/10.1103/PhysRevLett.100.146401>`_.
.. [Bludau1974Gap] W. Bludau, A. Onton and W. Heinke, *Journal of Applied Physics* **45**, 1846–1848 (1974),
   `doi:10.1063/1.1663501 <https://doi.org/10.1063/1.1663501>`_.
