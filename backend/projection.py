"""
投影与视图模块 — 三视图生成与空间思维训练
支持：正方体、圆柱、圆锥、球、三棱锥
"""
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from io import BytesIO
from typing import Dict

plt.rcParams['font.sans-serif'] = ['SimHei', 'WenQuanYi Micro Hei', 'Noto Sans CJK JP', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False


class ProjectionModule:
    def __init__(self):
        pass

    def _format_value_smart(self, val) -> str:
        if val == int(val):
            return str(int(val))
        return f"{round(val, 2)}"

    def _draw_cube_views(self, fig):
        """绘制正方体的三视图"""
        ax_front = fig.add_subplot(2, 3, 1)
        ax_front.set_title("主视图", fontsize=12, weight='bold')
        ax_front.set_xlim(-0.5, 2.5)
        ax_front.set_ylim(-0.5, 2.5)
        # 主视图：正方形
        square = plt.Rectangle((0, 0), 2, 2, fill=True, facecolor='#4299e1', 
                                edgecolor='#2b6cb0', lw=2, alpha=0.7)
        ax_front.add_patch(square)
        ax_front.text(1, 1, '正方形', ha='center', va='center', fontsize=10, color='white', weight='bold')
        ax_front.set_aspect('equal')
        ax_front.axis('off')

        ax_top = fig.add_subplot(2, 3, 2)
        ax_top.set_title("俯视图", fontsize=12, weight='bold')
        ax_top.set_xlim(-0.5, 2.5)
        ax_top.set_ylim(-0.5, 2.5)
        # 俯视图：正方形
        square2 = plt.Rectangle((0, 0), 2, 2, fill=True, facecolor='#48bb78',
                                 edgecolor='#276749', lw=2, alpha=0.7)
        ax_top.add_patch(square2)
        # 添加对角线表示正方形
        ax_top.plot([0, 2], [0, 2], 'w-', lw=1, alpha=0.5)
        ax_top.plot([2, 0], [0, 2], 'w-', lw=1, alpha=0.5)
        ax_top.text(1, 1, '正方形', ha='center', va='center', fontsize=10, color='white', weight='bold')
        ax_top.set_aspect('equal')
        ax_top.axis('off')

        ax_left = fig.add_subplot(2, 3, 3)
        ax_left.set_title("左视图", fontsize=12, weight='bold')
        ax_left.set_xlim(-0.5, 2.5)
        ax_left.set_ylim(-0.5, 2.5)
        # 左视图：正方形
        square3 = plt.Rectangle((0, 0), 2, 2, fill=True, facecolor='#ed8936',
                                 edgecolor='#c05621', lw=2, alpha=0.7)
        ax_left.add_patch(square3)
        ax_left.text(1, 1, '正方形', ha='center', va='center', fontsize=10, color='white', weight='bold')
        ax_left.set_aspect('equal')
        ax_left.axis('off')

        # 右下角放立体示意图
        ax_3d = fig.add_subplot(2, 3, (4, 6))
        ax_3d.set_title("立体示意图", fontsize=12, weight='bold')
        ax_3d.set_xlim(-0.5, 3.5)
        ax_3d.set_ylim(-0.5, 3.5)
        
        # 绘制正方体透视图（斜二测画法）
        # 前面正方形
        front = plt.Rectangle((0.5, 0.5), 2, 2, fill=True, facecolor='#4299e1',
                               edgecolor='#2b6cb0', lw=2, alpha=0.5)
        ax_3d.add_patch(front)
        # 后面正方形（偏移）
        back = plt.Rectangle((1.2, 0.8), 2, 2, fill=True, facecolor='#48bb78',
                              edgecolor='#276749', lw=2, alpha=0.3)
        ax_3d.add_patch(back)
        # 连接线
        for (x1, y1), (x2, y2) in [((0.5, 0.5), (1.2, 0.8)), ((2.5, 0.5), (3.2, 0.8)),
                                     ((0.5, 2.5), (1.2, 2.8)), ((2.5, 2.5), (3.2, 2.8))]:
            ax_3d.plot([x1, x2], [y1, y2], 'gray', lw=1.5, alpha=0.7)
        
        ax_3d.text(1.5, 1.5, '正方体', ha='center', va='center', fontsize=12, weight='bold')
        ax_3d.set_aspect('equal')
        ax_3d.axis('off')

    def _draw_cylinder_views(self, fig):
        """绘制圆柱的三视图"""
        ax_front = fig.add_subplot(2, 3, 1)
        ax_front.set_title("主视图", fontsize=12, weight='bold')
        ax_front.set_xlim(-0.5, 2.5)
        ax_front.set_ylim(-0.5, 3.5)
        rect = plt.Rectangle((0, 0), 2, 3, fill=True, facecolor='#4299e1',
                              edgecolor='#2b6cb0', lw=2, alpha=0.7)
        ax_front.add_patch(rect)
        ax_front.text(1, 1.5, '矩形', ha='center', va='center', fontsize=10, color='white', weight='bold')
        ax_front.set_aspect('equal')
        ax_front.axis('off')

        ax_top = fig.add_subplot(2, 3, 2)
        ax_top.set_title("俯视图", fontsize=12, weight='bold')
        ax_top.set_xlim(-0.5, 2.5)
        ax_top.set_ylim(-0.5, 2.5)
        circle = plt.Circle((1, 1), 1, fill=True, facecolor='#48bb78',
                            edgecolor='#276749', lw=2, alpha=0.7)
        ax_top.add_patch(circle)
        ax_top.text(1, 1, '圆', ha='center', va='center', fontsize=10, color='white', weight='bold')
        ax_top.set_aspect('equal')
        ax_top.axis('off')

        ax_left = fig.add_subplot(2, 3, 3)
        ax_left.set_title("左视图", fontsize=12, weight='bold')
        ax_left.set_xlim(-0.5, 2.5)
        ax_left.set_ylim(-0.5, 3.5)
        rect2 = plt.Rectangle((0, 0), 2, 3, fill=True, facecolor='#ed8936',
                               edgecolor='#c05621', lw=2, alpha=0.7)
        ax_left.add_patch(rect2)
        ax_left.text(1, 1.5, '矩形', ha='center', va='center', fontsize=10, color='white', weight='bold')
        ax_left.set_aspect('equal')
        ax_left.axis('off')

        ax_3d = fig.add_subplot(2, 3, (4, 6))
        ax_3d.set_title("立体示意图", fontsize=12, weight='bold')
        ax_3d.set_xlim(-0.5, 3.5)
        ax_3d.set_ylim(-0.5, 3.5)
        
        # 绘制圆柱透视图
        # 上底面椭圆
        ellipse_top = plt.matplotlib.patches.Ellipse((1.5, 2.5), 2.5, 0.8, 
                                                      fill=True, facecolor='#48bb78',
                                                      edgecolor='#276749', lw=2, alpha=0.4)
        ax_3d.add_patch(ellipse_top)
        # 下底面椭圆
        ellipse_bottom = plt.matplotlib.patches.Ellipse((1.5, 0.8), 2.5, 0.8,
                                                         fill=True, facecolor='#4299e1',
                                                         edgecolor='#2b6cb0', lw=2, alpha=0.5)
        ax_3d.add_patch(ellipse_bottom)
        # 两侧的母线
        ax_3d.plot([0.25, 0.25], [0.8, 2.5], 'gray', lw=1.5)
        ax_3d.plot([2.75, 2.75], [0.8, 2.5], 'gray', lw=1.5)
        
        ax_3d.text(1.5, 1.6, '圆柱', ha='center', va='center', fontsize=12, weight='bold')
        ax_3d.set_aspect('equal')
        ax_3d.axis('off')

    def _draw_cone_views(self, fig):
        """绘制圆锥的三视图"""
        ax_front = fig.add_subplot(2, 3, 1)
        ax_front.set_title("主视图", fontsize=12, weight='bold')
        ax_front.set_xlim(-0.5, 2.5)
        ax_front.set_ylim(-0.5, 3.5)
        # 等腰三角形
        triangle = plt.Polygon([[0, 0], [2, 0], [1, 3]], 
                                fill=True, facecolor='#4299e1',
                                edgecolor='#2b6cb0', lw=2, alpha=0.7)
        ax_front.add_patch(triangle)
        ax_front.text(1, 1.2, '三角形', ha='center', va='center', fontsize=10, color='white', weight='bold')
        ax_front.set_aspect('equal')
        ax_front.axis('off')

        ax_top = fig.add_subplot(2, 3, 2)
        ax_top.set_title("俯视图", fontsize=12, weight='bold')
        ax_top.set_xlim(-0.5, 2.5)
        ax_top.set_ylim(-0.5, 2.5)
        # 圆 + 圆心
        circle = plt.Circle((1, 1), 1, fill=True, facecolor='#48bb78',
                            edgecolor='#276749', lw=2, alpha=0.7)
        ax_top.add_patch(circle)
        ax_top.plot(1, 1, 'ro', markersize=5)
        ax_top.text(1, 1, '圆+圆心', ha='center', va='center', fontsize=9, color='white', weight='bold')
        ax_top.set_aspect('equal')
        ax_top.axis('off')

        ax_left = fig.add_subplot(2, 3, 3)
        ax_left.set_title("左视图", fontsize=12, weight='bold')
        ax_left.set_xlim(-0.5, 2.5)
        ax_left.set_ylim(-0.5, 3.5)
        triangle2 = plt.Polygon([[0, 0], [2, 0], [1, 3]],
                                 fill=True, facecolor='#ed8936',
                                 edgecolor='#c05621', lw=2, alpha=0.7)
        ax_left.add_patch(triangle2)
        ax_left.text(1, 1.2, '三角形', ha='center', va='center', fontsize=10, color='white', weight='bold')
        ax_left.set_aspect('equal')
        ax_left.axis('off')

        ax_3d = fig.add_subplot(2, 3, (4, 6))
        ax_3d.set_title("立体示意图", fontsize=12, weight='bold')
        ax_3d.set_xlim(-0.5, 3.5)
        ax_3d.set_ylim(-0.5, 3.5)
        
        # 圆锥透视图
        # 底面椭圆
        ellipse_base = plt.matplotlib.patches.Ellipse((1.5, 0.8), 2.5, 0.8,
                                                       fill=True, facecolor='#4299e1',
                                                       edgecolor='#2b6cb0', lw=2, alpha=0.5)
        ax_3d.add_patch(ellipse_base)
        # 顶点到两侧的连线
        ax_3d.plot([0.25, 1.5], [0.8, 3.0], 'gray', lw=1.5)
        ax_3d.plot([2.75, 1.5], [0.8, 3.0], 'gray', lw=1.5)
        ax_3d.plot(1.5, 3.0, 'ro', markersize=6)
        
        ax_3d.text(1.5, 1.8, '圆锥', ha='center', va='center', fontsize=12, weight='bold')
        ax_3d.set_aspect('equal')
        ax_3d.axis('off')

    def _draw_sphere_views(self, fig):
        """绘制球的三视图"""
        for idx, (pos, title, color, edge) in enumerate([
            (1, '主视图', '#4299e1', '#2b6cb0'),
            (2, '俯视图', '#48bb78', '#276749'),
            (3, '左视图', '#ed8936', '#c05621')
        ]):
            ax = fig.add_subplot(2, 3, pos)
            ax.set_title(title, fontsize=12, weight='bold')
            ax.set_xlim(-0.5, 2.5)
            ax.set_ylim(-0.5, 2.5)
            circle = plt.Circle((1, 1), 1, fill=True, facecolor=color,
                                edgecolor=edge, lw=2, alpha=0.7)
            ax.add_patch(circle)
            ax.text(1, 1, '圆', ha='center', va='center', fontsize=10, color='white', weight='bold')
            ax.set_aspect('equal')
            ax.axis('off')

        ax_3d = fig.add_subplot(2, 3, (4, 6))
        ax_3d.set_title("立体示意图", fontsize=12, weight='bold')
        ax_3d.set_xlim(-0.5, 3.5)
        ax_3d.set_ylim(-0.5, 3.5)
        
        # 球体（用圆表示）
        sphere = plt.Circle((1.5, 1.5), 1.2, fill=True, facecolor='#4299e1',
                            edgecolor='#2b6cb0', lw=2, alpha=0.5)
        ax_3d.add_patch(sphere)
        # 经纬线示意
        theta = np.linspace(0, 2*np.pi, 100)
        # 水平经线
        for r_ratio in [0.4, 0.7]:
            ax_3d.plot(1.5 + r_ratio*1.2*np.cos(theta), 
                      1.5 + r_ratio*1.2*np.sin(theta), 'gray', lw=0.8, alpha=0.3)
        # 垂直纬线
        for angle in [0, np.pi/3, 2*np.pi/3]:
            ax_3d.plot(1.5 + 1.2*np.cos(theta)*np.cos(angle),
                      1.5 + 1.2*np.sin(theta), 'gray', lw=0.8, alpha=0.3)
        
        ax_3d.text(1.5, 1.5, '球', ha='center', va='center', fontsize=12, weight='bold')
        ax_3d.set_aspect('equal')
        ax_3d.axis('off')

    def _draw_tetrahedron_views(self, fig):
        """绘制三棱锥（正四面体）的三视图"""
        ax_front = fig.add_subplot(2, 3, 1)
        ax_front.set_title("主视图", fontsize=12, weight='bold')
        ax_front.set_xlim(-0.5, 2.5)
        ax_front.set_ylim(-0.5, 3.5)
        # 三角形
        tri = plt.Polygon([[0, 0], [2, 0], [1, 2.8]],
                          fill=True, facecolor='#4299e1',
                          edgecolor='#2b6cb0', lw=2, alpha=0.7)
        ax_front.add_patch(tri)
        # 内部虚线（表示棱锥内部的棱）
        ax_front.plot([1, 1], [0, 2.8], 'gray', lw=1, ls='--', alpha=0.5)
        ax_front.text(1, 1.2, '三角形', ha='center', va='center', fontsize=10, color='white', weight='bold')
        ax_front.set_aspect('equal')
        ax_front.axis('off')

        ax_top = fig.add_subplot(2, 3, 2)
        ax_top.set_title("俯视图", fontsize=12, weight='bold')
        ax_top.set_xlim(-0.5, 2.5)
        ax_top.set_ylim(-0.5, 2.5)
        # 三角形 + 中心点
        tri2 = plt.Polygon([[1, 0.2], [0.2, 1.8], [1.8, 1.8]],
                           fill=True, facecolor='#48bb78',
                           edgecolor='#276749', lw=2, alpha=0.7)
        ax_top.add_patch(tri2)
        ax_top.plot(1, 1.3, 'ro', markersize=5)
        # 从中心到顶点的连线
        for (x, y) in [(1, 0.2), (0.2, 1.8), (1.8, 1.8)]:
            ax_top.plot([1, x], [1.3, y], 'gray', lw=0.8, ls=':', alpha=0.5)
        ax_top.text(1, 1.3, '三角形\n+内心', ha='center', va='center', fontsize=9, color='white', weight='bold')
        ax_top.set_aspect('equal')
        ax_top.axis('off')

        ax_left = fig.add_subplot(2, 3, 3)
        ax_left.set_title("左视图", fontsize=12, weight='bold')
        ax_left.set_xlim(-0.5, 2.5)
        ax_left.set_ylim(-0.5, 3.5)
        tri3 = plt.Polygon([[0, 0], [2, 0], [1, 2.8]],
                           fill=True, facecolor='#ed8936',
                           edgecolor='#c05621', lw=2, alpha=0.7)
        ax_left.add_patch(tri3)
        ax_left.plot([1, 1], [0, 2.8], 'gray', lw=1, ls='--', alpha=0.5)
        ax_left.text(1, 1.2, '三角形', ha='center', va='center', fontsize=10, color='white', weight='bold')
        ax_left.set_aspect('equal')
        ax_left.axis('off')

        ax_3d = fig.add_subplot(2, 3, (4, 6))
        ax_3d.set_title("立体示意图", fontsize=12, weight='bold')
        ax_3d.set_xlim(-0.5, 3.5)
        ax_3d.set_ylim(-0.5, 3.5)
        
        # 正四面体透视图
        # 底面三角形
        base_tri = plt.Polygon([[0.5, 0.5], [2.5, 0.5], [1.5, 1.5]],
                               fill=True, facecolor='#4299e1',
                               edgecolor='#2b6cb0', lw=2, alpha=0.3)
        ax_3d.add_patch(base_tri)
        # 顶点
        apex = (1.5, 2.8)
        ax_3d.plot(apex[0], apex[1], 'ro', markersize=6)
        # 从顶点到底面三个顶点的连线
        for (x, y) in [(0.5, 0.5), (2.5, 0.5), (1.5, 1.5)]:
            ax_3d.plot([apex[0], x], [apex[1], y], 'gray', lw=1.5)
        
        ax_3d.text(1.5, 1.7, '三棱锥', ha='center', va='center', fontsize=12, weight='bold')
        ax_3d.set_aspect('equal')
        ax_3d.axis('off')

    def calculate_and_plot(self, shape: str) -> Dict:
        """根据立体图形类型生成三视图"""
        fig = None
        try:
            shape = shape.strip().lower()
            valid_shapes = {
                'cube': ('正方体', '六个面都是全等的正方形'),
                'cylinder': ('圆柱', '两个底面是等圆，侧面是曲面'),
                'cone': ('圆锥', '底面是圆，侧面是曲面，顶点在圆心正上方'),
                'sphere': ('球', '从任何方向看都是等大的圆'),
                'tetrahedron': ('三棱锥', '四个面都是三角形，也叫四面体')
            }

            if shape not in valid_shapes:
                return {"error": f"不支持的图形类型，可选: {', '.join(valid_shapes.keys())}"}

            shape_name, shape_desc = valid_shapes[shape]

            # 定义每种图形的三视图特征说明
            view_features = {
                'cube': {
                    'front': '正方形（正视图为正方形）',
                    'top': '正方形（俯视图为正方形）',
                    'left': '正方形（左视图为正方形）',
                    'summary': '正方体的三视图都是全等的正方形',
                    'rule': '长对正、高平齐、宽相等'
                },
                'cylinder': {
                    'front': '矩形（主视图为长方形）',
                    'top': '圆（俯视图为圆形）',
                    'left': '矩形（左视图为长方形）',
                    'summary': '圆柱的主视图和左视图是等大的矩形，俯视图是圆',
                    'rule': '主视和左视高平齐，主视和俯视长对正'
                },
                'cone': {
                    'front': '等腰三角形（主视图为三角形）',
                    'top': '圆（俯视图为圆，圆心为顶点投影）',
                    'left': '等腰三角形（左视图为三角形）',
                    'summary': '圆锥的主视图和左视图是等大的等腰三角形，俯视图是带圆心的圆',
                    'rule': '三角形的高反映圆锥的高，三角形的底反映底面直径'
                },
                'sphere': {
                    'front': '圆（主视图为圆）',
                    'top': '圆（俯视图为圆）',
                    'left': '圆（左视图为圆）',
                    'summary': '球的三视图都是等大的圆',
                    'rule': '三视图完全相同，直径相等'
                },
                'tetrahedron': {
                    'front': '三角形（主视图为三角形）',
                    'top': '三角形（俯视图为三角形+内心）',
                    'left': '三角形（左视图为三角形）',
                    'summary': '正三棱锥的三视图都是三角形，但形状不完全相同',
                    'rule': '俯视图中要画出顶点到底面顶点的投影连线'
                }
            }

            features = view_features[shape]

            # 绘图
            fig = plt.figure(figsize=(14, 7))

            # 根据图形类型调用对应的绘图函数
            draw_func = {
                'cube': self._draw_cube_views,
                'cylinder': self._draw_cylinder_views,
                'cone': self._draw_cone_views,
                'sphere': self._draw_sphere_views,
                'tetrahedron': self._draw_tetrahedron_views
            }
            draw_func[shape](fig)

            plt.tight_layout(pad=3.0)

            buf = BytesIO()
            plt.savefig(buf, format='svg', bbox_inches='tight', dpi=120)
            buf.seek(0)
            svg_string = buf.read().decode('utf-8')
            plt.close(fig)

            # 生成解题步骤
            steps = [
                f"立体图形：{shape_name}",
                f"图形特征：{shape_desc}",
                f"",
                f"【三视图分析】",
                f"① 主视图：{features['front']}",
                f"② 俯视图：{features['top']}",
                f"③ 左视图：{features['left']}",
                f"",
                f"【三视图规律】",
                f"• {features['rule']}",
                f"• {features['summary']}",
                f"",
                f"【解题口诀】",
                f"主视俯视长对正，主视左视高平齐，俯视左视宽相等。",
                f"三视图的位置关系：俯视图在主视图的正下方，左视图在主视图的正右方。"
            ]

            # 核心信息
            projection_types = {
                'cube': '平行投影（三视图均为矩形投影）',
                'cylinder': '平行投影（曲面转化为矩形投影）',
                'cone': '平行投影（曲面转化为三角形投影）',
                'sphere': '平行投影（曲面投影为圆）',
                'tetrahedron': '平行投影（棱的投影为线段）'
            }

            return {
                "shape": shape_name,
                "shape_key": shape,
                "description": shape_desc,
                "projection_type": projection_types[shape],
                "view_front": features['front'],
                "view_top": features['top'],
                "view_left": features['left'],
                "view_rule": features['rule'],
                "view_summary": features['summary'],
                "steps": steps,
                "plot_svg": svg_string
            }

        except Exception as e:
            import traceback
            print(traceback.format_exc())
            return {"error": f"投影模块内部错误: {str(e)}"}
        finally:
            # 成功与异常路径都必须释放 figure：pyplot 全局管理器会一直持有未关闭的 Figure
            if fig is not None:
                plt.close(fig)
