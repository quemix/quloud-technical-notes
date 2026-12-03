.. _unitcell:

==============================
ブラベー格子と結晶系
==============================

14種類のブラベー格子型は、格子系の名前と慣用単位胞の中心化の記号で読み分けられる。
ここでは、記号から胞内の格子点の位置と数を読み取り、格子系と結晶系がどう対応するかを調べる。
立体図では、7つの結晶系ごとに、そこに現れる格子の慣用単位胞を示す。

**前提知識**: :ref:`基本並進ベクトル<lattice-translations>`、:ref:`格子定数<lattice-metric>`、
:ref:`慣用単位胞<lattice-unit-cells>`、:ref:`中心並進<centring-translation>`。

**学習目標**:

* ブラベー格子型が格子の何を分類したものかを説明でき、14の型を格子系と中心並進の記号（P、I、F、C、R）で読み取れる。
* 格子系と結晶系の違いを、三方晶系に菱面体格子と六方格子の両方が現れる例を用いて説明できる。

.. _bravais-lattice-types:

格子の分類
----------

格子は、\ :ref:`基本並進ベクトル<lattice-translations>`\ の長さや角度（\ :ref:`格子定数<lattice-metric>`）を連続的に変えると無数に作れる。
格子点の集合を自分自身に重ねる回転・鏡映などの対称性で格子を分類したものが\ **格子系**\ である。
さらに\ :ref:`慣用単位胞<lattice-unit-cells>`\ の\ :ref:`中心並進<centring-translation>`\ の種類まで区別すると、三次元の格子は14の\ **ブラベー（Bravais）格子型**\ に分かれる。
ここでいう14は格子の個数ではなく、対称性による「型」の数である。

表の各行が一つの格子系に当たり、その行に並ぶ記号が異なる格子型を表す。例えば、立方格子系の行にはP、I、Fの3種類がある。
立体図の見出しに使う結晶系と、表の行に使う格子系との対応は「\ :secref:`格子系と結晶系<lattice-systems>`」で述べる。

.. list-table:: 3次元の14ブラベー格子型
   :header-rows: 1

   * - 格子系
     - 慣用単位胞の中心化
     - 種類数
   * - 三斜
     - P
     - 1
   * - 単斜
     - P, C
     - 2
   * - 直方（斜方）
     - P, C, I, F
     - 4
   * - 正方
     - P, I
     - 2
   * - 菱面体
     - R
     - 1
   * - 六方
     - P
     - 1
   * - 立方
     - P, I, F
     - 3
   * - 合計
     -
     - 14

.. |centring-and-points| replace:: 中心化の記号と格子点の数

.. _centring-symbols:

|centring-and-points|
---------------------

中心化の記号を読むと、慣用単位胞の辺の整数結合で並ぶ格子点に、どの位置の格子点を加えるかが分かる。
原点を頂点の一つに置き、中心並進 :math:`\boldsymbol\tau` を胞の3辺の係数で表す。
向かい合う面の中心どうしは胞の辺だけ離れた同等な点なので、各組から一方だけを数える。原点の1個に、表の各行で挙げた位置の数を加えたものが胞内の格子点の総数である。

.. list-table:: 慣用単位胞の中心化と格子点
   :name: tbl-centring-points
   :header-rows: 1

   * - 記号と呼び名
     - 原点以外に加える格子点の位置
     - 胞内の格子点の総数
   * - P（単純）

       立方では単純立方
     - なし
     - 1
   * - I（体心）

       立方では体心立方（BCC）
     - 体心 :math:`(1/2,1/2,1/2)`
     - 2
   * - F（面心）

       立方では面心立方（FCC）
     - 向かい合う面の各組から1点ずつ

       :math:`(0,1/2,1/2)`、:math:`(1/2,0,1/2)`、:math:`(1/2,1/2,0)`
     - 4
   * - C（底心）
     - 底面の中心 :math:`(1/2,1/2,0)`
     - 2
   * - R（菱面体）
     - 六方軸の標準設定（obverse）で :math:`(2/3,1/3,1/3)`、:math:`(1/3,2/3,2/3)`
     - 3

同じ中心化の記号でも、格子系によって格子型の呼び名は変わる。例えばIは、立方格子系では体心立方格子（BCC）、正方格子系では体心正方格子である。
底心の記号は、中心に格子点をもつ面の組によって変わる。第1・第2の辺が張る面ならC、第2・第3の辺ならA、第3・第1の辺ならBである。

Rの行は、菱面体格子を\ :ref:`六方軸の慣用単位胞<lt-rhombohedral-hexagonal>`\ で表したものである。
原点のある層に対して、高さが胞の :math:`1/3` と :math:`2/3` の層では格子点が横にずれる。菱面体の基本単位胞を選べば、同じ格子を胞あたり1格子点で書ける。
中心並進の設定と位置は\ `Hahn（2006） <https://doi.org/10.1107/97809553602060000501>`__\ の表による。

.. |lattice-and-crystal-systems| replace:: 格子系と結晶系

.. _lattice-systems:

|lattice-and-crystal-systems|
-----------------------------

格子系を決めるには、一つの格子点を固定し、格子点の集合全体を自分自身に重ねる回転・鏡映などの操作をすべて集める。
これが格子の点群であり、その型をホロヘドリーと呼ぶ。同じ型の点群をもつ格子が一つの格子系に属する。

結晶系を決めるには、原子の種類と位置まで含めて結晶全体を自分自身に重ねる操作を調べる。
これらの操作全体を空間群といい、各操作から並進成分を除いて回転・鏡映などの部分を集めたものが結晶の点群である。
結晶の点群がどのブラベー格子型と両立するかに基づいて空間群を分類したものが、七つの\ **結晶系**\ である
（\ `Souvignier（2016） <https://doi.org/10.1107/97809553602060000921>`__）。空間群から点群を取り出す手順は\ :secref:`点群と空間群<point-and-space-groups>`\ で扱う。

格子系と結晶系は多くの場合に一対一に対応するが、三方晶系には二つの格子系が現れる。
菱面体格子（R）をもつ結晶はすべて三方晶系に属する。六方格子（P）をもつ三方晶系の例がα石英である。
その格子点は主軸のまわりに60°回すと重なる。SiとOの配列は、主軸のまわりの120°の回転に軸に沿う並進を組み合わせると重なる。並進成分を除くと、結晶の点群でこの主軸は3回軸である（\ `Sutterら（2022） <https://doi.org/10.1107/S1600576722005945>`__）。
六方晶系の結晶がもつ格子は六方格子（P）に限られる。

------------------------------
三斜晶系
------------------------------

三斜格子（P）を含む。

.. raw:: html

    <div id="triclinic" style="width: 100%; height: 500px; margin-bottom: 20px;"></div>
    <script type="module">
        "use strict"
        import triclinic from '../../_static/js/triclinic.js';
        triclinic();
    </script>

------------------------------
単斜晶系
------------------------------

単純単斜格子（P）、底心単斜格子（C）を含む。

.. raw:: html

    <div id="monoclinic" style="width: 100%; height: 500px; margin-bottom: 20px;"></div>
    <script type="module">
        "use strict"
        import monoclinic from '../../_static/js/monoclinic.js';
        monoclinic();
    </script>

------------------------------
直方晶系
------------------------------

斜方晶系と呼ばれることもある。単純直方格子（P）、底心直方格子（C）、体心直方格子（I）、面心直方格子（F）を含む。

.. raw:: html

    <div id="orthorhombic" style="width: 100%; height: 500px; margin-bottom: 20px;"></div>
    <script type="module">
        "use strict"
        import orthorhombic from '../../_static/js/orthorhombic.js';
        orthorhombic();
    </script>

------------------------------
正方晶系
------------------------------

単純正方格子（P）、体心正方格子（I）を含む。

.. raw:: html

    <div id="tetragonal" style="width: 100%; height: 500px; margin-bottom: 20px;"></div>
    <script type="module">
        "use strict"
        import tetragonal from '../../_static/js/tetragonal.js';
        tetragonal();
    </script>

------------------------------
三方晶系
------------------------------

菱面体格子（rhombohedral lattice、R）を含む。三方晶系の結晶には、六方格子（P）を持つものもある。

.. raw:: html

    <div id="trigonal" style="width: 100%; height: 500px; margin-bottom: 20px;"></div>
    <script type="module">
        "use strict"
        import trigonal from '../../_static/js/trigonal.js';
        trigonal();
    </script>

------------------------------
六方晶系
------------------------------

六方格子（P）を含む。

.. raw:: html

    <div id="hexagonal" style="width: 100%; height: 500px; margin-bottom: 20px;"></div>
    <script type="module">
        "use strict"
        import hexagonal from '../../_static/js/hexagonal.js';
        hexagonal();
    </script>

------------------------------------------------
立方晶系
------------------------------------------------

単純立方格子（P）、体心立方格子（I）、面心立方格子（F）を含む。

.. raw:: html

    <div id="tetrahedral" style="width: 100%; height: 500px; margin-bottom: 20px;"></div>
    <script type="module">
        "use strict"
        import tetrahedral from '../../_static/js/tetrahedral.js';
        tetrahedral();
    </script>

.. |unitcell-references| replace:: 参考文献

|unitcell-references|
---------------------

* Th. Hahn, “Printed symbols for conventional centring types,” *International Tables for Crystallography*, Vol. A (2006), §1.2.1, p. 4. `doi:10.1107/97809553602060000501 <https://doi.org/10.1107/97809553602060000501>`__.
* B\. Souvignier, “A general introduction to space groups,” *International Tables for Crystallography*, Vol. A (2016), §§1.3.1, 1.3.2.4, 1.3.4.4.2–4, Tables 1.3.4.1–3, pp. 22–41. `doi:10.1107/97809553602060000921 <https://doi.org/10.1107/97809553602060000921>`__.
* J\. P. Sutter, J. Pittard, J. Filik, and A. Q. R. Baron, “Calculating temperature-dependent X-ray structure factors of α-quartz with an extensible Python 3 package,” *Journal of Applied Crystallography* **55**, 1011–1028 (2022), §2. `doi:10.1107/S1600576722005945 <https://doi.org/10.1107/S1600576722005945>`__.
