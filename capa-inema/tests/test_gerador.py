#!/usr/bin/env python3
"""O Codex falhou: entra só a reserva escolhida no painel; sem reserva, para. O gerador local nunca entra sozinho (22/12/2026).

Rodar: python3 -m unittest capa-inema/tests/test_gerador.py   (a capa precisa do Playwright; sem ele, os testes dela são pulados)
"""
import base64, http.server, io, json, os, subprocess, sys, tempfile, threading, unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
CAPA, CENA = RAIZ / "capa-inema/assets/gerar-capa.cjs", RAIZ / "formato-curso-v6/scripts/gerar-cena.py"
PNG = base64.b64decode("iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAIAAACQd1PeAAAADElEQVR4nGP4z8AAAAMBAQDJ/pLvAAAAAElFTkSuQmCC")


class Gerador(unittest.TestCase):
    def setUp(self):
        t = tempfile.TemporaryDirectory(); self.addCleanup(t.cleanup); self.t = Path(t.name)
        self.script("codex", "exit 1")
        self.script("reserva", f'cat > "{self.t}/pedido"; printf %s "{base64.b64encode(PNG).decode()}" | base64 -d > "$2"; echo "inema-imagem: arte.png pela reserva agnes:teste"')
        self.script("vazia", 'echo "inema-imagem: nenhuma reserva definida em INEMA_IMAGEM_RESERVA" >&2; exit 4')
        self.local = []
        fora = self
        class Local(http.server.BaseHTTPRequestHandler):
            def do_POST(self):
                fora.local.append(self.path); corpo = json.dumps({"image": base64.b64encode(PNG).decode()}).encode()
                self.send_response(200); self.send_header("content-type", "application/json"); self.end_headers(); self.wfile.write(corpo)
            def log_message(self, *a): pass
        s = http.server.HTTPServer(("127.0.0.1", 0), Local); threading.Thread(target=s.serve_forever, daemon=True).start()
        self.addCleanup(s.server_close); self.addCleanup(s.shutdown); self.url = f"http://127.0.0.1:{s.server_port}/generate"
        (self.t / "repo").mkdir(); (self.t / "repo/index.html").write_text("<title>Teste</title>")

    def script(self, nome, corpo):
        p = self.t / "bin" / nome; p.parent.mkdir(exist_ok=True); p.write_text("#!/bin/bash\n" + corpo + "\n"); p.chmod(0o755)

    def roda(self, cmd, reserva):
        env = {**os.environ, "PATH": f"{self.t}/bin:{os.environ['PATH']}", "IMG_API": self.url, "INEMA_IMAGEM_CMD": str(self.t / "bin" / reserva)}
        r = subprocess.run([str(c) for c in cmd], capture_output=True, text=True, env=env, timeout=90)
        if "Cannot find module" in r.stderr or "laywright" in r.stderr and r.returncode: self.skipTest("sem Playwright")
        return r.returncode, r.stdout + r.stderr

    def capa(self, reserva, *extra):
        return self.roda(["node", CAPA, "--repo", self.t / "repo", "--title", "Teste", "--cat", "IA", *extra], reserva)

    def cena(self, reserva, *extra):
        return self.roda([sys.executable, CENA, self.t / "cena.webp", "professora na sala", "--url", self.url, *extra], reserva)

    def test_capa_usa_a_reserva_escolhida(self):
        rc, s = self.capa("reserva")
        self.assertEqual((rc, self.local), (0, []), s)
        self.assertIn("arte: reserva agnes:teste", s)
        self.assertTrue((self.t / "repo/capa/capa.png").exists())

    def test_sem_reserva_para_e_nao_chama_o_local(self):
        for f, saida in ((self.capa, "repo/capa/capa.png"), (self.cena, "cena.webp")):
            rc, s = f("vazia")
            self.assertEqual((rc, self.local), (1, []), s)
            self.assertIn("nenhuma reserva definida", s)
            self.assertFalse((self.t / saida).exists())
        for f in (self.capa, self.cena):                                  # quem pede só Codex não recebe outra coisa
            rc, s = f("reserva", "--gerador", "codex")
            self.assertEqual((rc, self.local, (self.t / "pedido").exists()), (1, [], False), s)

    def test_arte_pronta_nao_chama_ninguem(self):
        (self.t / "arte.png").write_bytes(PNG)
        rc, s = self.capa("vazia", "--raw-in", self.t / "arte.png")
        self.assertEqual((rc, self.local), (0, []), s)
        self.assertIn("arte: raw-in", s)

    def test_cena_usa_a_reserva_e_o_local_so_a_pedido(self):
        rc, s = self.cena("reserva")
        self.assertEqual((rc, self.local), (0, []), s)
        self.assertIn("fonte=reserva agnes:teste", s)
        self.assertIn("professora na sala", (self.t / "pedido").read_text())
        rc, s = self.cena("vazia", "--gerador", "flux")
        self.assertEqual((rc, len(self.local)), (0, 1), s)
        self.assertEqual(self.capa("vazia", "--gerador", "flux")[0], 0)
        self.assertEqual(len(self.local), 2)


if __name__ == "__main__":
    unittest.main()
