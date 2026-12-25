import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from PyQt6.QtWidgets import (QMainWindow, QTextEdit, QFileDialog, QMessageBox, QDialog,
 QComboBox, QPushButton, QVBoxLayout, QLabel, QWidget, QTableWidget, QTableWidgetItem,
 QSplitter, QHeaderView)
from PyQt6.QtCore import Qt

from PyQt6.QtGui import QPalette

def _hex(color): return color.name()

def modern_qss(widget):
    """QSS derivado da paleta do sistema (claro ou escuro) — nunca cores fixas."""
    p = widget.palette()
    bg = _hex(p.color(QPalette.ColorRole.Window))
    base = _hex(p.color(QPalette.ColorRole.Base))
    alt = _hex(p.color(QPalette.ColorRole.AlternateBase))
    text = _hex(p.color(QPalette.ColorRole.WindowText))
    border = alt
    accent = _hex(p.color(QPalette.ColorRole.Highlight))
    on_accent = _hex(p.color(QPalette.ColorRole.HighlightedText))
    return f"""
QMainWindow {{ background: {bg}; color: {text}; }}
QWidget {{ color: {text}; }}
QMenuBar {{ background: {bg}; border-bottom: 1px solid {border}; padding: 4px 8px; }}
QMenuBar::item:selected {{ background: {accent}; color: {on_accent}; border-radius: 6px; }}
QMenu {{ background: {base}; color: {text}; border: 1px solid {border}; border-radius: 8px; padding: 6px; }}
QMenu::item:selected {{ background: {accent}; color: {on_accent}; border-radius: 5px; }}
QTableWidget {{ background: {base}; color: {text}; gridline-color: {border}; border: 1px solid {border}; border-radius: 8px; font-size: 13px; }}
QTableWidget::item:selected {{ background: {accent}; color: {on_accent}; }}
QHeaderView::section {{ background: {alt}; color: {text}; border: none; border-right: 1px solid {border}; padding: 6px; font-weight: 600; }}
QPushButton {{ background: {accent}; color: {on_accent}; border-radius: 8px; padding: 8px 14px; font-weight: 600; }}
QComboBox {{ padding: 6px; border: 1px solid {border}; border-radius: 8px; background: {base}; color: {text}; }}
QComboBox QAbstractItemView {{ background: {base}; color: {text}; selection-background-color: {accent}; selection-color: {on_accent}; }}
QDialog {{ background: {bg}; color: {text}; }}
QLabel {{ color: {text}; background: transparent; }}
QStatusBar {{ background: {bg}; color: {text}; border-top: 1px solid {border}; }}
"""
from PyQt6.QtGui import QAction
import matplotlib
matplotlib.use("QtAgg")
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
from matplotlib.figure import Figure

CHART_TYPES = ['cumsum','bar','bar-stacked','barh-stacked','hist','box','scatter','kde']

class GraphDialog(QDialog):
    def __init__(self, vm, parent=None):
        super().__init__(parent); self.vm=vm; self.setWindowTitle("Gráficos"); self.setStyleSheet(modern_qss(self))
        layout=QVBoxLayout(self)
        self.type_box=QComboBox(); self.type_box.addItems(CHART_TYPES); layout.addWidget(QLabel("Tipo de Gráfico")); layout.addWidget(self.type_box)
        self.var_box=QComboBox(); self.var_box.addItems(['Todas']+vm.columns()); layout.addWidget(QLabel("Variáveis")); layout.addWidget(self.var_box)
        self.x_box=QComboBox(); self.x_box.addItems(vm.columns()); layout.addWidget(QLabel("Eixo X")); layout.addWidget(self.x_box)
        self.y_box=QComboBox(); self.y_box.addItems(vm.columns()); layout.addWidget(QLabel("Eixo Y")); layout.addWidget(self.y_box)
        self.figure=Figure(); self.canvas=FigureCanvasQTAgg(self.figure); layout.addWidget(self.canvas)
        btn=QPushButton("Plotar"); btn.clicked.connect(self.plot); layout.addWidget(btn)
        self.save_btn=QPushButton("Salvar gráfico"); self.save_btn.clicked.connect(lambda _checked=False: self.save_graph()); layout.addWidget(self.save_btn)
        self.resize(850, 650)
    def save_graph(self, path=None):
        """Salva a figura atual (PNG/SVG/PDF conforme a extensão escolhida)."""
        if not self.figure.axes:
            QMessageBox.warning(self,"Erro","Plote um gráfico antes de salvar"); return False
        if path is None:
            path, chosen_filter = QFileDialog.getSaveFileName(self,"Salvar gráfico","","PNG (*.png);;SVG (*.svg);;PDF (*.pdf)")
            if path and not os.path.splitext(path)[1]:
                ext = ".svg" if "svg" in chosen_filter.lower() else ".pdf" if "pdf" in chosen_filter.lower() else ".png"
                path += ext
        if not path: return False
        try:
            self.figure.savefig(path); return True
        except Exception as e:
            QMessageBox.warning(self,"Erro",str(e)); return False
    def plot(self):
        df=self.vm.dataframe
        if df is None: QMessageBox.warning(self,"Erro","Carregue um CSV"); return
        self.figure.clear(); ax=self.figure.add_subplot(111); kind=self.type_box.currentText(); var=self.var_box.currentText()
        try:
            if kind=='cumsum': (df.cumsum() if var=='Todas' else df[[var]].cumsum()).plot(ax=ax)
            elif kind in ('bar','bar-stacked','barh-stacked'):
                d=df if var=='Todas' else df[[var]]
                d.plot(kind='barh' if 'barh' in kind else 'bar', stacked='stacked' in kind, ax=ax)
            elif kind=='hist': (df if var=='Todas' else df[[var]]).plot(kind='hist', ax=ax)
            elif kind=='box': (df if var=='Todas' else df[[var]]).plot(kind='box', ax=ax)
            elif kind=='scatter': df.plot(kind='scatter', x=self.x_box.currentText(), y=self.y_box.currentText(), ax=ax)
            elif kind=='kde': (df if var=='Todas' else df[[var]]).plot(kind='kde', ax=ax)
        except Exception as e: QMessageBox.warning(self,"Erro",str(e)); return
        self.canvas.draw()

class RegressionDialog(QDialog):
    def __init__(self, vm, parent=None):
        super().__init__(parent); self.vm=vm; self.setWindowTitle("Regressão Linear"); self.setStyleSheet(modern_qss(self))
        layout=QVBoxLayout(self)
        self.x_box=QComboBox(); self.x_box.addItems(vm.columns()); layout.addWidget(QLabel("Eixo X")); layout.addWidget(self.x_box)
        self.y_box=QComboBox(); self.y_box.addItems(vm.columns()); layout.addWidget(QLabel("Eixo Y")); layout.addWidget(self.y_box)
        btn=QPushButton("Gerar Análise"); btn.clicked.connect(lambda: vm.perform_linear_regression(self.x_box.currentText(), self.y_box.currentText())); layout.addWidget(btn)

def _make_table():
    t=QTableWidget(); t.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
    t.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.ResizeToContents); return t

class MainWindow(QMainWindow):
    def __init__(self, vm):
        super().__init__(); self.vm=vm; self.setWindowTitle("PyEst"); self.setStyleSheet(modern_qss(self))
        self.output=QTextEdit(); self.output.setReadOnly(True)  # acumulador para Salvar (compat)
        self.data_table=_make_table(); self.data_table.verticalHeader().setVisible(True)
        self.result_title=QLabel("Resultados"); self.result_title.setStyleSheet("font-size:15px;font-weight:600;")
        self.result_table=_make_table()
        results=QWidget(); rl=QVBoxLayout(results); rl.addWidget(self.result_title); rl.addWidget(self.result_table)
        splitter=QSplitter(Qt.Orientation.Vertical); splitter.addWidget(self.data_table); splitter.addWidget(results); splitter.setSizes([400,300])
        self.setCentralWidget(splitter); self.statusBar().showMessage("Nenhum arquivo carregado")
        vm.computation_completed.connect(lambda t: self.output.append(t))
        vm.result_table_ready.connect(self._show_result_table)
        vm.error_occurred.connect(lambda e: QMessageBox.warning(self,"Erro",e))
        vm.data_changed.connect(self._show_data)
        vm.csv_path_changed.connect(lambda p: self.statusBar().showMessage(f"{os.path.basename(p)}" if p else "Nenhum arquivo carregado"))
        self._build_menus()
    def _show_data(self, df):
        self.data_table.setRowCount(len(df)); self.data_table.setColumnCount(len(df.columns))
        self.data_table.setHorizontalHeaderLabels([str(c) for c in df.columns])
        self.data_table.setVerticalHeaderLabels([str(i) for i in df.index])
        self.data_table.setUpdatesEnabled(False)
        for r,row in enumerate(df.itertuples(index=False)):
            for c,v in enumerate(row): self.data_table.setItem(r,c,QTableWidgetItem(str(v)))
        self.data_table.setUpdatesEnabled(True)
        self.statusBar().showMessage(f"{os.path.basename(self.vm.csv_path)} — {len(df)} linhas × {len(df.columns)} colunas")
    def _show_result_table(self, title, columns, rows):
        self.result_title.setText(title)
        self.result_table.setColumnCount(len(columns)); self.result_table.setRowCount(len(rows))
        self.result_table.setHorizontalHeaderLabels(columns)
        for r,row in enumerate(rows):
            for c,v in enumerate(row): self.result_table.setItem(r,c,QTableWidgetItem(str(v)))
    def _menu(self, title): return self.menuBar().addMenu(title)
    def _add(self, menu, label, fn):
        a=QAction(label,self); a.triggered.connect(fn); menu.addAction(a); return a
    def _build_menus(self):
        fm=self._menu("Arquivo")
        self._add(fm,"Carregar Arquivo",self.load_file); self._add(fm,"Salvar",self.save_file); self._add(fm,"Sair",self.close)
        ct=self._menu("Medidas de Tendência Central")
        for label,fn in [("Média",self.vm.compute_mean),("Mediana",self.vm.compute_median),("Quantil",lambda: self.vm.compute_quantile(q=0.25)),("Moda",self.vm.compute_mode)]:
            self._add(ct,label,lambda _,f=fn: f())
        d=self._menu("Medidas de Dispersão")
        for label,fn in [("Amplitude",self.vm.compute_amplitude),("Variância",self.vm.compute_variance),("Desvio Padrão",self.vm.compute_std_dev),("Desvio Absoluto",self.vm.compute_mean_absolute_deviation),("Covariância",self.vm.compute_covariance),("Correlação",self.vm.compute_correlation)]:
            self._add(d,label,lambda _,f=fn: f())
        inf=self._menu("Inferência Estatística"); self._add(inf,"Regressão Linear",lambda: RegressionDialog(self.vm,self).exec())
        g=self._menu("Gráficos"); self._add(g,"Gráficos",lambda: GraphDialog(self.vm,self).exec())
    def load_file(self):
        path,_=QFileDialog.getOpenFileName(self,"Carregar Arquivo","","CSV (*.csv)")
        if path: self.vm.csv_path=path
    def save_file(self):
        path,_=QFileDialog.getSaveFileName(self,"Salvar","","Text (*.txt)")
        if path:
            with open(path,"w") as f: f.write(self.output.toPlainText())
