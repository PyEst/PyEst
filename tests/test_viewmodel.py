import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "source"))
import pytest
@pytest.fixture(scope="module")
def qapp():
    from PyQt6.QtWidgets import QApplication
    return QApplication.instance() or QApplication([])
def test_viewmodel_signals(qapp, tmp_path):
    from core.viewmodel import StatisticViewModel
    p=tmp_path/"a.csv"; p.write_text("x\n1\n2\n3\n")
    vm=StatisticViewModel(); seen=[]; vm.computation_completed.connect(seen.append)
    vm.csv_path=str(p); assert vm.csv_path==str(p) and vm.dataframe is not None
    vm.compute_mean(); assert len(seen)==1 and "2.0" in seen[0]
def test_main_window(qapp):
    from core.viewmodel import StatisticViewModel
    from ui.main_window import MainWindow
    w=MainWindow(StatisticViewModel()); assert w.output is not None
    assert [a.text() for a in w.menuBar().actions()]
    w.vm.csv_path=""; w.output.append("ok"); assert "ok" in w.output.toPlainText()

def test_dark_theme_visible(qapp):
    from PyQt6.QtGui import QPalette, QColor
    from PyQt6.QtWidgets import QApplication
    from core.viewmodel import StatisticViewModel
    from ui.main_window import MainWindow
    pal=QPalette(); pal.setColor(QPalette.ColorRole.Window, QColor("#1e1e1e")); pal.setColor(QPalette.ColorRole.Base, QColor("#252526")); pal.setColor(QPalette.ColorRole.AlternateBase, QColor("#2d2d30")); pal.setColor(QPalette.ColorRole.WindowText, QColor("#f0f0f0")); pal.setColor(QPalette.ColorRole.Text, QColor("#f0f0f0")); pal.setColor(QPalette.ColorRole.Highlight, QColor("#007acc")); pal.setColor(QPalette.ColorRole.HighlightedText, QColor("#ffffff"))
    qapp.setPalette(pal)
    try:
        w=MainWindow(StatisticViewModel()); qss=w.styleSheet()
        assert "#1e1e1e" in qss and "#f0f0f0" in qss  # fundo escuro + texto claro
        assert "#ffffff" not in qss.split("QTableWidget")[1].split("}")[0]  # tabela não fica branca
    finally:
        qapp.setPalette(QPalette())

def test_graph_save(qapp, tmp_path, monkeypatch):
    from PyQt6.QtWidgets import QMessageBox
    monkeypatch.setattr(QMessageBox, "warning", staticmethod(lambda *a, **k: None))
    from core.viewmodel import StatisticViewModel
    from ui.main_window import GraphDialog
    p=tmp_path/"d.csv"; p.write_text("x,y\n1,2\n2,4\n3,6\n")
    vm=StatisticViewModel(); vm.csv_path=str(p); d=GraphDialog(vm)
    assert hasattr(d,"save_btn")
    assert d.save_graph(str(tmp_path/"sem_plot.png")) is False  # nada plotado ainda
    d.plot()
    for ext in ("png","svg","pdf"):
        out=tmp_path/f"grafico.{ext}"; assert d.save_graph(str(out)) is True and out.stat().st_size>0
    # clique real no botão (checked=False não pode ser confundido com caminho)
    import ui.main_window as mw
    monkeypatch.setattr(mw.QFileDialog, "getSaveFileName", staticmethod(lambda *a, **k: (str(tmp_path/"clicado"), "PNG (*.png)")))
    d.save_btn.click()
    assert (tmp_path/"clicado.png").exists()

def test_spss_tables_and_status(qapp, tmp_path):
    from core.viewmodel import StatisticViewModel
    from ui.main_window import MainWindow
    p=tmp_path/"dados.csv"; p.write_text("x,y\n1,2\n2,4\n3,6\n")
    vm=StatisticViewModel(); w=MainWindow(vm); vm.csv_path=str(p)
    assert w.data_table.rowCount()==3 and w.data_table.columnCount()==2
    assert w.data_table.horizontalHeaderItem(0).text()=="x"
    assert "3 linhas" in w.statusBar().currentMessage()
    tables=[]; vm.result_table_ready.connect(lambda t,c,r: tables.append((t,c,r)))
    vm.compute_mean(); assert len(tables)==1 and tables[0][0]=="Média"
    assert w.result_title.text()=="Média" and w.result_table.rowCount()==2
    assert w.result_table.item(0,1).text()=="2"  # mean of x formatted
