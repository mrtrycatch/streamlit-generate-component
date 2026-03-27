from pathlib import Path
import textwrap

TEMPLATE_HTML = textwrap.dedent("""\
<p>{name} works!</p>
""")

TEMPLATE_CSS = ""

TEMPLATE_JS = textwrap.dedent("""\
export default function(component) {
  const { setTriggerValue, parentElement } = component;
}
""")

TEMPLATE_PY = textwrap.dedent("""\
import streamlit as st
import pathlib

ROOT = pathlib.Path(__file__).parent

HTML = (ROOT / "{name}.html").read_text(encoding="utf-8")
CSS = (ROOT / "{name}.css").read_text(encoding="utf-8")
JS = (ROOT / "{name}.js").read_text(encoding="utf-8")

_component = st.components.v2.component(
    name="{name}",
    html=HTML,
    css=CSS,
    js=JS,
)

def {name}(on_clicked_change=None):
    return _component(on_clicked_change=on_clicked_change or (lambda: None))
""")

def generate_component(name: str):
    root = Path(name)
    root.mkdir(parents=True, exist_ok=True)

    (root / f"{name}.html").write_text(TEMPLATE_HTML.format(name=name), encoding="utf-8")
    (root / f"{name}.css").write_text(TEMPLATE_CSS, encoding="utf-8")
    (root / f"{name}.js").write_text(TEMPLATE_JS, encoding="utf-8")
    (root / f"{name}.py").write_text(TEMPLATE_PY.format(name=name), encoding="utf-8")
    (root / "__init__.py").write_text(f"from .{name} import {name}\n", encoding="utf-8")

    print("Done!")
    print(f"Your new component lives in {root.resolve()}")