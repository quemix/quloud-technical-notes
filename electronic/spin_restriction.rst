.. _spin_restriction:

スピン制限計算とスピン非制限計算
================================

Hartree–Fock（HF）法やKohn–Sham密度汎関数理論（KS-DFT）では、スピンの扱いによって同じ分子でも異なる解が得られることがある。
上向きスピン（α）と下向きスピン（β）の電子に共通の空間軌道を使うのが\ **スピン制限計算**、αとβで空間軌道を別々に最適化するのが\ **スピン非制限計算**\ である。
水素分子を引き離す例では、α電子とβ電子が別々の原子に偏ることでエネルギーが下がる。
そのとき全スピンに何が起きるのかを、軌道の重なりから読み解く。

**前提知識**: Slater行列式、基底関数による軌道の展開、HF法またはKS-DFTの概要。

**学習目標**:

* スピン軌道とスピンごとの密度・密度行列を定義する。
* 閉殻のスピン制限方程式と、スピン非制限のPople–Nesbet方程式の違いを説明する。
* 非制限解のエネルギーが制限解以下になる理由と、安定性解析の考え方を説明する。
* 水素分子の解離を例に、スピン対称性の破れとスピン混入を式で確かめる。
* 単一行列式の :math:`\langle\hat S^2\rangle` を計算し、その値を解釈する。

スピン軌道とスピン密度
----------------------

電子1個の状態を、空間軌道 :math:`\phi(\boldsymbol r)` とスピン関数 :math:`\alpha`
または :math:`\beta` の積である **スピン軌道** で表す。:math:`N_\alpha` 個のα電子が
軌道 :math:`\phi_i^\alpha`、:math:`N_\beta` 個のβ電子が軌道 :math:`\phi_i^\beta` を
占有する単一のSlater行列式を考えると、各スピンの電子密度は

.. math::

   \rho^\alpha(\boldsymbol r)=\sum_{i=1}^{N_\alpha}|\phi_i^\alpha(\boldsymbol r)|^2,\qquad
   \rho^\beta(\boldsymbol r)=\sum_{i=1}^{N_\beta}|\phi_i^\beta(\boldsymbol r)|^2

であり、全電子密度とスピン密度は

.. math::
   :label: sr-spin-density

   \rho=\rho^\alpha+\rho^\beta,\qquad
   \rho_{\mathrm s}=\rho^\alpha-\rho^\beta

で与えられる。

スピンごとの密度を基底関数で表すと、軌道を決める方程式に使う密度行列が得られる。
スピン :math:`\sigma`\ （αまたはβ）の占有軌道を実基底関数 :math:`\chi_\mu` と実係数 :math:`C^\sigma_{\mu i}` で
:math:`\phi_i^\sigma=\sum_\mu\chi_\mu C^\sigma_{\mu i}` と展開する。これを電子密度の式に代入すると、
:math:`\chi_\mu\chi_\nu` の係数は :math:`D^\sigma_{\mu\nu}=\sum_{i=1}^{N_\sigma}C^\sigma_{\mu i}C^\sigma_{\nu i}` となる。
これがスピン :math:`\sigma` の密度行列の要素であり、全電子密度に対応する行列は :math:`D=D^\alpha+D^\beta` である。

スピン制限計算
--------------

閉殻の\ **スピン制限計算**\ では、全電子数 :math:`N` の半分ずつをα電子とβ電子に割り当てる
（:math:`N_\alpha=N_\beta=N/2`）。両スピンに同じ空間軌道 :math:`\phi_i^\alpha=\phi_i^\beta=\phi_i` を使うので、各占有軌道に
電子が対になって入り、

.. math::

   D^\alpha=D^\beta=\frac{D}{2},\qquad \rho_{\mathrm s}(\boldsymbol r)=0

となる。HF法では軌道係数がRoothaan方程式

.. math::

   FC=SC\varepsilon

を満たす。:math:`F` は両スピンに共通のFock行列、:math:`C` は軌道の展開係数の行列、
:math:`S` は基底関数の重なり行列、:math:`\varepsilon` は軌道エネルギーの対角行列である。
この方法をRHF（restricted HF）と呼び、KS-DFTで対応する方法を
RKSと呼ぶ。不対電子をもつ系を、二重占有の軌道と単占有の軌道を共通の空間軌道で
扱う制限開殻HF（ROHF）もある。

スピン非制限計算
----------------

**スピン非制限計算** では、α電子とβ電子の空間軌道を別々に最適化する。
HF法の場合、係数はPople–Nesbet方程式 [PN1954]_

.. math::
   :label: sr-pople-nesbet

   F^\alpha C^\alpha=SC^\alpha\varepsilon^\alpha,\qquad
   F^\beta C^\beta=SC^\beta\varepsilon^\beta

を満たす。αスピンのFock行列は

.. math::
   :label: sr-fock-alpha

   F^\alpha_{\mu\nu}=h_{\mu\nu}
   +\sum_{\lambda\sigma}\Bigl[D_{\lambda\sigma}(\mu\nu|\sigma\lambda)
   -D^\alpha_{\lambda\sigma}(\mu\lambda|\sigma\nu)\Bigr]

で、:math:`F^\beta` は :math:`\alpha` と :math:`\beta` を入れ替えたものである。
:math:`h` は1電子ハミルトニアン、:math:`(\mu\nu|\lambda\sigma)` は2電子積分である。
Coulomb項はスピン和の密度行列 :math:`D` で決まり、両スピンに共通である。
交換は同じスピンの電子間にだけ働くので、α電子の交換項には :math:`D^\alpha` だけが入る。
このようにαとβの軌道を別々に求めても、一方の密度が変われば他方のCoulomb項も変わる。そこで2つの方程式を自己無撞着に解く。
この方法をUHF（unrestricted HF）と呼ぶ。KS-DFTでは交換項の代わりに、
:math:`\rho^\alpha` と :math:`\rho^\beta` に依存する交換相関ポテンシャル
:math:`v^\sigma_{\mathrm{xc}}` を使い、この方法をUKSと呼ぶ。

:eq:`sr-fock-alpha` から、:math:`D^\alpha=D^\beta` ならば :math:`F^\alpha=F^\beta` となる。
したがってRHF解は常にUHF方程式の解でもある。問題は、それがエネルギーの最小点か
どうかである。

.. _spin-stability:

変分原理と制限解の安定性
------------------------

UHFの試行関数は、:math:`\phi_i^\alpha=\phi_i^\beta` という制約を外したものなので、
RHFの試行関数をすべて含む。変分原理から、最低エネルギーの解について

.. math::

   E_{\mathrm{UHF}}\le E_{\mathrm{RHF}}

が成り立つ。
最低エネルギーのUHF解がRHF解と一致し、等号が成り立つ系も多い。
一方、RHF解からαとβの軌道を別々に変えてエネルギーを下げられる場合は、スピン密度をもつより低エネルギーの解が存在する。

ある自己無撞着場（SCF）解が局所的な最小かどうかを調べるのが\ **安定性解析**\ である。SCF解の周りで占有軌道と空軌道を
わずかに混ぜる回転を考え、エネルギーを回転のパラメータの2次まで展開する。
その係数行列（軌道ヘシアン）がすべて正の固有値をもてば、その解は考えた変分空間で
局所的な最小である。負の固有値があれば、対応する固有ベクトルの方向へ軌道をわずかに回転させるとエネルギーが下がる [SP1977]_。

RHF解の安定性は、許す軌道回転によって分けられる。αとβの軌道を同じように回転させると、RHFの制約を保つ
（RHF→RHF、一重項の変動）。逆向きに回転させるとスピン密度が生じる（RHF→UHF、三重項の変動）。
後者の軌道ヘシアンに負の固有値があれば、RHF解よりエネルギーの低いUHF解がある。

簡単な例：水素分子の解離
------------------------

最小基底の水素分子で、2つの原子の1s関数を :math:`\chi_A`、:math:`\chi_B`、
重なりを :math:`s` とする。RHFでは両方の電子が結合性軌道
:math:`\sigma_g=(\chi_A+\chi_B)/\sqrt{2(1+s)}` に入り、波動関数の空間部分は

.. math::
   :label: sr-h2-rhf

   \begin{aligned}
   \sigma_g(1)\sigma_g(2)=\frac{1}{2(1+s)}\Bigl[&
   \underbrace{\chi_A(1)\chi_B(2)+\chi_B(1)\chi_A(2)}_{\text{共有結合項}}\\
   &+\underbrace{\chi_A(1)\chi_A(2)+\chi_B(1)\chi_B(2)}_{\text{イオン項}}\Bigr]
   \end{aligned}

となる。
共有結合項は2つの電子が別々の原子に1個ずつ分かれる配置（H–H）、イオン項は2つの電子が同じ原子に集まる配置（H\ :sup:`+`\ H\ :sup:`−`）を表す。
RHFでは、原子間距離を変えても展開式の共有結合項とイオン項には同じ係数が掛かる。
解離極限でもイオン対の寄与が残るため、RHFのエネルギーは中性の水素原子2個のエネルギーの和より高くなる。

UHFでは、α電子とβ電子の軌道を

.. math::

   \phi^\alpha\propto\cos\theta\,\chi_A+\sin\theta\,\chi_B,\qquad
   \phi^\beta\propto\sin\theta\,\chi_A+\cos\theta\,\chi_B

のように別々に選べる。:math:`\theta=\pi/4` がRHFの解である。原子間距離が
Coulson–Fischer点と呼ばれる距離を超えると、:math:`\theta\ne\pi/4` の解の方が
エネルギーが低くなり、α電子とβ電子が別々の原子に偏る [CF1949]_。
解離極限（:math:`s\to0`、:math:`\theta\to0`）では、α電子が原子A、β電子が
原子Bにある行列式

.. math::
   :label: sr-h2-uhf

   \Phi_{\mathrm{UHF}}=|\chi_A\alpha\,\chi_B\beta|
   =\frac{1}{\sqrt2}\left({}^1\Psi+{}^3\Psi_0\right)

となり、エネルギーは中性の水素原子2個の和に一致する。ここで :math:`{}^1\Psi` は
一重項（共有結合のHeitler–London関数）、:math:`{}^3\Psi_0` は全スピンの
:math:`z` 成分の量子数 :math:`M_S` が0の三重項である。解離極限のエネルギーを再現するこのUHF行列式には、
一重項と三重項が半分ずつ含まれる。したがって全スピンは定まらない。

スピン混入と :math:`\langle\hat S^2\rangle`
-------------------------------------------

非相対論的なハミルトニアンはスピンに依存しないので、厳密な固有状態は全スピン
演算子 :math:`\hat S^2` の固有状態である。全スピン量子数を :math:`S` とすると、その状態では
:math:`\langle\hat S^2\rangle=S(S+1)` となる（:math:`\hbar=1`）。
単一のSlater行列式では、:math:`M_S=(N_\alpha-N_\beta)/2` として

.. math::
   :label: sr-s2

   \langle\hat S^2\rangle
   =M_S(M_S+1)+N_\beta
   -\sum_{i=1}^{N_\alpha}\sum_{j=1}^{N_\beta}
   \bigl|\langle\phi_i^\alpha|\phi_j^\beta\rangle\bigr|^2

が成り立つ [Szabo1996]_。閉殻RHFでは占有軌道どうしの重なりが単位行列になり、
最後の和が :math:`N_\beta` に等しいので :math:`\langle\hat S^2\rangle=0` である。
異なる全スピンの状態が1つの行列式に混ざる現象を\ **スピン混入**\ という。
非制限計算でαとβの占有軌道の空間がずれると、式の最後で差し引く重なりの2乗和が減り、:math:`\langle\hat S^2\rangle` は
目的のスピン状態の値 :math:`S(S+1)` より大きくなる。:math:`M_S=0` の場合、\ :eq:`sr-s2`\ から
:math:`0\le\langle\hat S^2\rangle\le N_\beta` であり、上限はαとβの占有軌道が
互いに直交するときに達する。

解離した水素分子 :eq:`sr-h2-uhf` では :math:`N_\alpha=N_\beta=1`、
:math:`\langle\chi_A|\chi_B\rangle=0` なので :math:`\langle\hat S^2\rangle=1` となり、
一重項（0）と三重項（2）を半分ずつ混ぜた値に一致する。

αとβの軌道エネルギーが一致する場合
----------------------------------

スピン非制限解ではαとβのFock行列が異なるので、軌道エネルギーも一般には異なる。
ただし、空間対称操作でαとβの分布が入れ替わる場合は一致する。原子の並べ替えを
表す直交行列を :math:`R`\ （:math:`R^2=I`）とし、:math:`h`、:math:`S`、2電子積分が
:math:`R` で不変であるとする。解が

.. math::

   D^\beta=RD^\alpha R^{\mathsf T}

を満たすと、全密度 :math:`D=D^\alpha+D^\beta` は :math:`R` で不変になる。
:eq:`sr-fock-alpha` のCoulomb項は不変で、交換項は :math:`D^\alpha` から
:math:`D^\beta` に移るので :math:`F^\beta=RF^\alpha R^{\mathsf T}` となる。
:math:`R` は重なり行列 :math:`S` を保つので、αの軌道係数に :math:`R` を掛けると、同じ固有値をもつβの解が得られる。
したがって\ :eq:`sr-pople-nesbet`\ のαとβの軌道エネルギーは一致する。例えば偶数個の原子からなる鎖の
反転 :math:`i\to N+1-i` は奇数番目と偶数番目の原子を入れ替えるので、1つおきに
スピンが反転した解はこの条件を満たしうる。

説明用の事例：水素原子鎖
------------------------

`水素原子を並べると電子バンドは生まれるのか <https://example.quloud-platform.quemix.com/hydrogen_chain/band_formation.html>`_
では、STO-3G基底で原子間隔1.8 Åの中性水素原子鎖を、RHF、RKS-PBE、UHF、UKS-PBEで
計算している（Psi4 1.10）。中性鎖では原子数 :math:`N` と電子数が等しく、ここでは :math:`N_\alpha=N_\beta=N/2` である。
表は例題の再現用データから得た32原子鎖の値である。エネルギーの基準は、HFではRHF解、PBEではRKS-PBE解とした。
原子スピン密度は、各原子に割り当てたα電子数からβ電子数を引いた値である。

.. list-table:: :math:`N=32` の水素原子鎖でのスピン制限解と非制限解
   :header-rows: 1
   :widths: 22 26 26 26

   * - 手法
     - 制限解とのエネルギー差（eV/原子）
     - Löwdin原子スピン密度（中央の2原子）
     - :math:`\langle\hat S^2\rangle`
   * - RHF
     - 0
     - 0
     - 0
   * - UHF
     - −1.49
     - :math:`\pm0.895`
     - 12.97
   * - RKS-PBE
     - 0
     - 0
     - 0
   * - UKS-PBE
     - −0.125
     - :math:`\pm0.614`
     - 6.89

非制限計算では、\ :ref:`Löwdin解析<lowdin>`\ による原子スピン密度の符号が1原子ごとに反転する。
この\ :ref:`反強磁性的な解<antiferromagnetic-mean-field>`\ のエネルギーは、HFでもPBEでも、それぞれに対応する制限解より低い。
UHFの :math:`\langle\hat S^2\rangle` は12.97で、:math:`M_S=0` の上限 :math:`N_\beta=16` に近い。
α電子とβ電子が1つおきの原子にほぼ分かれており、解離した水素分子（:eq:`sr-h2-uhf`）と同じ種類のスピン混入が鎖全体で起きていると解釈できる。

鎖の反転で対応する原子を組にすると、原子 :math:`i` のスピン密度 :math:`m_i` は
:math:`m_{N+1-i}=-m_i` を数値精度で満たす。例題のαとβの軌道エネルギーも一致しており、反転で両スピンの分布が入れ替わる場合の結果と整合する。

UKSの :math:`\langle\hat S^2\rangle` は、Kohn–Sham軌道の行列式に :eq:`sr-s2` を
適用した値である。Kohn–Sham行列式は実際の多電子波動関数ではないので、この値は
スピン対称性の破れの程度を示す目安として扱う [Theophilou2007]_。

解釈と限界
----------

非制限計算で得られるこの低エネルギー解は、スピン対称性を破った\ :ref:`平均場解<hubbard-mean-field>`\ であり、全スピンが定まった厳密な固有状態をそのまま表すものではない。
エネルギーが下がるのは、制限計算では表現できない相関の効果の一部を、スピン密度の空間的な偏り（秩序）という形で取り込んだためとみなせる。
一方、スピン密度や :math:`\langle\hat S^2\rangle` などは、対称性の破れによって大きく歪むことがある。

どちらの解を使うべきかは、調べたい性質と系による。開殻分子や磁性体では非制限計算が
標準的に使われる。結合の解離や強い電子相関をもつ系で対称性の破れが起きた場合は、
スピン射影や多配置の方法など、より高い水準の方法での確認が必要になる。
HFとKS-DFTではエネルギー汎関数が異なるので、エネルギーの比較は同じ手法の中で行う。

関連資料
--------

* :ref:`lowdin`
* :ref:`bond_order`
* :ref:`tightbinding`
* `水素原子を並べると電子バンドは生まれるのか <https://example.quloud-platform.quemix.com/hydrogen_chain/band_formation.html>`_

参考文献
--------

* `PySCF: Self-consistent field (SCF) methods <https://pyscf.org/user/scf>`_

.. [Szabo1996] A. Szabo and N. S. Ostlund, *Modern Quantum Chemistry: Introduction to
   Advanced Electronic Structure Theory* (Dover, 1996), Chaps. 2–3.
.. [PN1954] J. A. Pople and R. K. Nesbet, “Self-Consistent Orbitals for Radicals,”
   *Journal of Chemical Physics* **22**, 571–572 (1954),
   `doi:10.1063/1.1740120 <https://doi.org/10.1063/1.1740120>`_.
.. [SP1977] R. Seeger and J. A. Pople, “Self-consistent molecular orbital methods.
   XVIII. Constraints and stability in Hartree–Fock theory,”
   *Journal of Chemical Physics* **66**, 3045–3050 (1977),
   `doi:10.1063/1.434318 <https://doi.org/10.1063/1.434318>`_.
.. [CF1949] C. A. Coulson and I. Fischer, “Notes on the molecular orbital treatment of
   the hydrogen molecule,” *Philosophical Magazine* **40**, 386–393 (1949),
   `doi:10.1080/14786444908521726 <https://doi.org/10.1080/14786444908521726>`_.
.. [Theophilou2007] I. Theophilou, S. Thanos, and A. K. Theophilou, “Spin contamination
   for Hartree–Fock, optimized effective potential, and density functional
   approximations,” *Journal of Chemical Physics* **127**, 234103 (2007),
   `doi:10.1063/1.2805367 <https://doi.org/10.1063/1.2805367>`_.
