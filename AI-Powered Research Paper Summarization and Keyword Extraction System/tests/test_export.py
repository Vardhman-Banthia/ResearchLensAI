from utils.export_utils import ExportData, export_to_txt

def test_export_to_txt():
    data = ExportData(filename="test.pdf", summary_short="Short summary.")
    buffer = export_to_txt(data)
    content = buffer.getvalue().decode('utf-8')
    assert "test.pdf" in content
    assert "Short summary." in content
