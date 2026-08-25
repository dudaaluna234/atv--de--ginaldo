import random
import sys
import math
import pygame

pygame.init()

# ============================================================
# TELA CHEIA
# ============================================================

tela = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)

LARGURA_TELA = tela.get_width()
ALTURA_TELA = tela.get_height()

pygame.display.set_caption("GALAXY ROCKET")

FPS = 60
relogio = pygame.time.Clock()

# ============================================================
# CORES
# ============================================================

PRETO = (3, 5, 18)
AZUL_NEON = (50, 220, 255)
ROXO = (150, 40, 255)
ROXO_NEON = (220, 50, 255)
ROXO_ESCURO = (70, 15, 130)

BRANCO = (245, 250, 255)
CINZA = (125, 130, 150)
CINZA_CLARO = (180, 185, 200)
CINZA_ESCURO = (55, 60, 75)

VERDE = (50, 255, 180)
VERMELHO = (255, 60, 100)
LARANJA = (255, 120, 30)

# ============================================================
# FONTES
# ============================================================

fonte_hud = pygame.font.SysFont(
    "consolas",
    26,
    bold=True
)

fonte_pequena = pygame.font.SysFont(
    "consolas",
    18
)

fonte_game_over = pygame.font.SysFont(
    "consolas",
    70,
    bold=True
)

# ============================================================
# ESTRELAS
# ============================================================

def criar_estrelas(quantidade):

    estrelas = []

    for _ in range(quantidade):

        estrelas.append({
            "x": random.randint(0, LARGURA_TELA),
            "y": random.randint(0, ALTURA_TELA),
            "tamanho": random.randint(1, 3),
            "brilho": random.randint(100, 255),
            "velocidade": random.uniform(0.2, 1.2)
        })

    return estrelas


estrelas = criar_estrelas(300)


def mover_estrelas():

    for estrela in estrelas:

        estrela["y"] += estrela["velocidade"]

        if estrela["y"] > ALTURA_TELA:

            estrela["y"] = 0
            estrela["x"] = random.randint(
                0,
                LARGURA_TELA
            )


def desenhar_estrelas(superficie):

    for estrela in estrelas:

        brilho = estrela["brilho"]

        cor = (
            brilho,
            brilho,
            min(255, brilho + 35)
        )

        pygame.draw.circle(
            superficie,
            cor,
            (
                int(estrela["x"]),
                int(estrela["y"])
            ),
            estrela["tamanho"]
        )

        # Algumas estrelas brilham
        if estrela["tamanho"] == 3:

            pygame.draw.line(
                superficie,
                cor,
                (
                    int(estrela["x"] - 5),
                    int(estrela["y"])
                ),
                (
                    int(estrela["x"] + 5),
                    int(estrela["y"])
                ),
                1
            )

            pygame.draw.line(
                superficie,
                cor,
                (
                    int(estrela["x"]),
                    int(estrela["y"] - 5)
                ),
                (
                    int(estrela["x"]),
                    int(estrela["y"] + 5)
                ),
                1
            )


# ============================================================
# PLANETAS
# ============================================================

class Planeta:

    def __init__(self):

        self.raio = random.randint(35, 90)

        self.x = random.randint(
            self.raio,
            LARGURA_TELA - self.raio
        )

        self.y = random.randint(
            0,
            ALTURA_TELA
        )

        self.velocidade = random.uniform(
            0.1,
            0.4
        )

        self.cor = random.choice([
            (60, 40, 180),
            (30, 110, 210),
            (150, 40, 180),
            (30, 150, 140),
            (100, 40, 170),
            (180, 70, 100)
        ])

        self.tem_anel = random.choice([
            True,
            True,
            False
        ])

    def mover(self):

        self.y += self.velocidade

        if self.y - self.raio > ALTURA_TELA:

            self.y = -self.raio

            self.x = random.randint(
                self.raio,
                LARGURA_TELA - self.raio
            )

    def desenhar(self, superficie):

        # Brilho
        brilho = pygame.Surface(
            (
                self.raio * 4,
                self.raio * 4
            ),
            pygame.SRCALPHA
        )

        pygame.draw.circle(
            brilho,
            (*self.cor, 30),
            (
                self.raio * 2,
                self.raio * 2
            ),
            self.raio + 18
        )

        superficie.blit(
            brilho,
            (
                self.x - self.raio * 2,
                self.y - self.raio * 2
            )
        )

        # Anel
        if self.tem_anel:

            pygame.draw.ellipse(
                superficie,
                CINZA,
                (
                    self.x - self.raio - 25,
                    self.y - self.raio // 3,
                    self.raio * 2 + 50,
                    self.raio // 2
                ),
                5
            )

        # Planeta
        pygame.draw.circle(
            superficie,
            self.cor,
            (
                int(self.x),
                int(self.y)
            ),
            self.raio
        )

        # Detalhes do planeta
        pygame.draw.circle(
            superficie,
            tuple(
                min(255, c + 35)
                for c in self.cor
            ),
            (
                int(self.x - self.raio * 0.3),
                int(self.y - self.raio * 0.25)
            ),
            max(5, self.raio // 5)
        )


planetas = [
    Planeta(),
    Planeta(),
    Planeta(),
    Planeta(),
    Planeta()
]

# ============================================================
# LUAS
# ============================================================

class Lua:

    def __init__(self):

        self.raio = random.randint(12, 30)

        self.x = random.randint(
            0,
            LARGURA_TELA
        )

        self.y = random.randint(
            0,
            ALTURA_TELA
        )

        self.velocidade = random.uniform(
            0.3,
            0.8
        )

    def mover(self):

        self.y += self.velocidade

        if self.y - self.raio > ALTURA_TELA:

            self.y = -self.raio

            self.x = random.randint(
                0,
                LARGURA_TELA
            )

    def desenhar(self, superficie):

        pygame.draw.circle(
            superficie,
            CINZA_CLARO,
            (
                int(self.x),
                int(self.y)
            ),
            self.raio
        )

        # Crateras
        pygame.draw.circle(
            superficie,
            CINZA,
            (
                int(self.x - self.raio * 0.3),
                int(self.y - self.raio * 0.2)
            ),
            max(2, self.raio // 5)
        )

        pygame.draw.circle(
            superficie,
            CINZA,
            (
                int(self.x + self.raio * 0.25),
                int(self.y + self.raio * 0.25)
            ),
            max(2, self.raio // 6)
        )


luas = [
    Lua(),
    Lua(),
    Lua(),
    Lua(),
    Lua(),
    Lua(),
    Lua()
]

# ============================================================
# METEORO
# ============================================================

class Meteoro:

    def __init__(self, velocidade_extra=0):

        self.raio = random.randint(20, 42)

        self.x = random.randint(
            self.raio,
            LARGURA_TELA - self.raio
        )

        self.y = -self.raio - random.randint(
            0,
            150
        )

        self.velocidade = random.uniform(
            4,
            7
        ) + velocidade_extra

        self.angulo = random.randint(
            0,
            360
        )

        self.rotacao = random.uniform(
            -3,
            3
        )

        # Formato irregular do meteoro
        self.pontos = []

        quantidade = random.randint(
            8,
            11
        )

        for i in range(quantidade):

            angulo = (
                math.pi * 2 * i
                / quantidade
            )

            distancia = self.raio * random.uniform(
                0.75,
                1.15
            )

            self.pontos.append(
                (
                    angulo,
                    distancia
                )
            )

        # Crateras
        self.crateras = []

        for _ in range(
            random.randint(2, 5)
        ):

            angulo = random.uniform(
                0,
                math.pi * 2
            )

            distancia = random.uniform(
                0,
                self.raio * 0.55
            )

            self.crateras.append(
                (
                    angulo,
                    distancia,
                    random.randint(3, 8)
                )
            )

    def mover(self):

        self.y += self.velocidade

        self.angulo += self.rotacao

    def get_pontos(self):

        pontos = []

        for angulo, distancia in self.pontos:

            a = (
                angulo
                + math.radians(self.angulo)
            )

            x = (
                self.x
                + math.cos(a) * distancia
            )

            y = (
                self.y
                + math.sin(a) * distancia
            )

            pontos.append(
                (
                    int(x),
                    int(y)
                )
            )

        return pontos

    def desenhar(self, superficie):

        # Brilho do meteoro
        brilho = pygame.Surface(
            (
                self.raio * 5,
                self.raio * 5
            ),
            pygame.SRCALPHA
        )

        pygame.draw.circle(
            brilho,
            (255, 80, 50, 25),
            (
                self.raio * 2.5,
                self.raio * 2.5
            ),
            self.raio * 1.5
        )

        superficie.blit(
            brilho,
            (
                self.x - self.raio * 2.5,
                self.y - self.raio * 2.5
            )
        )

        # Corpo
        pygame.draw.polygon(
            superficie,
            CINZA_ESCURO,
            self.get_pontos()
        )

        # Borda
        pygame.draw.lines(
            superficie,
            CINZA_CLARO,
            True,
            self.get_pontos(),
            2
        )

        # Crateras
        for angulo, distancia, tamanho in self.crateras:

            a = (
                angulo
                + math.radians(self.angulo)
            )

            cx = (
                self.x
                + math.cos(a) * distancia
            )

            cy = (
                self.y
                + math.sin(a) * distancia
            )

            pygame.draw.circle(
                superficie,
                CINZA,
                (
                    int(cx),
                    int(cy)
                ),
                tamanho
            )

            pygame.draw.circle(
                superficie,
                CINZA_ESCURO,
                (
                    int(cx),
                    int(cy)
                ),
                max(1, tamanho - 2)
            )

    def get_hitbox(self):

        return pygame.Rect(
            int(self.x - self.raio),
            int(self.y - self.raio),
            self.raio * 2,
            self.raio * 2
        )

    def saiu_da_tela(self):

        return self.y - self.raio > ALTURA_TELA


# ============================================================
# NAVE TECNOLÓGICA
# ============================================================

class Jogador:

    def __init__(self):

        self.largura = 65
        self.altura = 100

        self.velocidade = 11

        self.rect = pygame.Rect(
            LARGURA_TELA // 2
            - self.largura // 2,
            ALTURA_TELA - 150,
            self.largura,
            self.altura
        )

    def mover(self, teclas):

        if teclas[pygame.K_LEFT]:
            self.rect.x -= self.velocidade

        if teclas[pygame.K_RIGHT]:
            self.rect.x += self.velocidade

        if teclas[pygame.K_UP]:
            self.rect.y -= self.velocidade

        if teclas[pygame.K_DOWN]:
            self.rect.y += self.velocidade

        self.rect.clamp_ip(
            pygame.Rect(
                0,
                0,
                LARGURA_TELA,
                ALTURA_TELA
            )
        )

    def desenhar(self, superficie):

        x = self.rect.centerx

        # ====================================================
        # PROPULSOR
        # ====================================================

        tamanho_chama = random.randint(
            25,
            42
        )

        chama = [
            (x - 20, self.rect.bottom - 5),
            (
                x,
                self.rect.bottom + tamanho_chama
            ),
            (x + 20, self.rect.bottom - 5)
        ]

        pygame.draw.polygon(
            superficie,
            ROXO_NEON,
            chama
        )

        chama_interna = [
            (x - 10, self.rect.bottom),
            (
                x,
                self.rect.bottom
                + tamanho_chama // 2
            ),
            (x + 10, self.rect.bottom)
        ]

        pygame.draw.polygon(
            superficie,
            AZUL_NEON,
            chama_interna
        )

        # ====================================================
        # BRILHO
        # ====================================================

        brilho = pygame.Surface(
            (180, 180),
            pygame.SRCALPHA
        )

        pygame.draw.circle(
            brilho,
            (150, 40, 255, 40),
            (90, 90),
            70
        )

        superficie.blit(
            brilho,
            (
                x - 90,
                self.rect.centery - 90
            )
        )

        # ====================================================
        # CORPO DO FOGUETE
        # ====================================================

        corpo = [
            (x, self.rect.top),
            (x - 28, self.rect.top + 35),
            (x - 23, self.rect.bottom - 15),
            (x + 23, self.rect.bottom - 15),
            (x + 28, self.rect.top + 35)
        ]

        pygame.draw.polygon(
            superficie,
            ROXO,
            corpo
        )

        # ====================================================
        # ASAS
        # ====================================================

        asa_esquerda = [
            (x - 22, self.rect.top + 45),
            (x - 45, self.rect.bottom - 20),
            (x - 20, self.rect.bottom - 28)
        ]

        asa_direita = [
            (x + 22, self.rect.top + 45),
            (x + 45, self.rect.bottom - 20),
            (x + 20, self.rect.bottom - 28)
        ]

        pygame.draw.polygon(
            superficie,
            ROXO_ESCURO,
            asa_esquerda
        )

        pygame.draw.polygon(
            superficie,
            ROXO_ESCURO,
            asa_direita
        )

        # ====================================================
        # CABINE
        # ====================================================

        pygame.draw.ellipse(
            superficie,
            AZUL_NEON,
            (
                x - 15,
                self.rect.top + 22,
                30,
                35
            )
        )

        pygame.draw.ellipse(
            superficie,
            (10, 25, 70),
            (
                x - 11,
                self.rect.top + 26,
                22,
                27
            )
        )

        # ====================================================
        # DETALHES TECNOLÓGICOS
        # ====================================================

        pygame.draw.line(
            superficie,
            AZUL_NEON,
            (
                x - 20,
                self.rect.top + 60
            ),
            (
                x - 20,
                self.rect.bottom - 20
            ),
            3
        )

        pygame.draw.line(
            superficie,
            AZUL_NEON,
            (
                x + 20,
                self.rect.top + 60
            ),
            (
                x + 20,
                self.rect.bottom - 20
            ),
            3
        )

        # Reator
        pygame.draw.circle(
            superficie,
            VERDE,
            (
                x,
                self.rect.top + 70
            ),
            5
        )


# ============================================================
# TIRO
# ============================================================

class Tiro:

    def __init__(self, x, y):

        self.rect = pygame.Rect(
            x - 4,
            y,
            8,
            24
        )

        self.velocidade = 18

    def mover(self):

        self.rect.y -= self.velocidade

    def desenhar(self, superficie):

        # Brilho
        brilho = pygame.Surface(
            (40, 60),
            pygame.SRCALPHA
        )

        pygame.draw.ellipse(
            brilho,
            (220, 50, 255, 80),
            (0, 0, 40, 60)
        )

        superficie.blit(
            brilho,
            (
                self.rect.centerx - 20,
                self.rect.centery - 30
            )
        )

        pygame.draw.rect(
            superficie,
            ROXO_NEON,
            self.rect
        )

        pygame.draw.rect(
            superficie,
            BRANCO,
            (
                self.rect.x + 2,
                self.rect.y,
                4,
                self.rect.height
            )
        )

    def saiu_da_tela(self):

        return self.rect.bottom < 0


# ============================================================
# NOVO JOGO
# ============================================================

def novo_jogo():

    jogador = Jogador()

    meteoros = []

    tiros = []

    pontuacao = 0

    vidas = 3

    tiros_disparados = 0

    tempo_ultimo_tiro = 0

    tempo_ultimo_meteoro = 0

    jogo_ativo = True

    return (
        jogador,
        meteoros,
        tiros,
        pontuacao,
        vidas,
        tiros_disparados,
        tempo_ultimo_tiro,
        tempo_ultimo_meteoro,
        jogo_ativo
    )


(
    jogador,
    meteoros,
    tiros,
    pontuacao,
    vidas,
    tiros_disparados,
    tempo_ultimo_tiro,
    tempo_ultimo_meteoro,
    jogo_ativo
) = novo_jogo()


rodando = True

# ============================================================
# LOOP PRINCIPAL
# ============================================================

while rodando:

    # ========================================================
    # EVENTOS
    # ========================================================

    for evento in pygame.event.get():

        if evento.type == pygame.QUIT:

            rodando = False

        if evento.type == pygame.KEYDOWN:

            if evento.key == pygame.K_ESCAPE:

                rodando = False

            if (
                evento.key == pygame.K_r
                and not jogo_ativo
            ):

                (
                    jogador,
                    meteoros,
                    tiros,
                    pontuacao,
                    vidas,
                    tiros_disparados,
                    tempo_ultimo_tiro,
                    tempo_ultimo_meteoro,
                    jogo_ativo
                ) = novo_jogo()

    # ========================================================
    # ATUALIZAÇÃO
    # ========================================================

    if jogo_ativo:

        teclas = pygame.key.get_pressed()

        jogador.mover(teclas)

        mover_estrelas()

        for planeta in planetas:
            planeta.mover()

        for lua in luas:
            lua.mover()

        tempo_atual = pygame.time.get_ticks()

        # ====================================================
        # CRIAR METEOROS
        # ====================================================

        # A cada 650 ms aparece um meteoro
        if tempo_atual - tempo_ultimo_meteoro > 650:

            # Aumenta a dificuldade conforme a pontuação
            velocidade_extra = min(
                pontuacao * 0.03,
                5
            )

            meteoros.append(
                Meteoro(
                    velocidade_extra
                )
            )

            tempo_ultimo_meteoro = tempo_atual

        # ====================================================
        # ATIRAR
        # ====================================================

        if teclas[pygame.K_SPACE]:

            if tempo_atual - tempo_ultimo_tiro > 150:

                tiros.append(
                    Tiro(
                        jogador.rect.centerx,
                        jogador.rect.top
                    )
                )

                tiros_disparados += 1

                tempo_ultimo_tiro = tempo_atual

        # ====================================================
        # MOVER METEOROS
        # ====================================================

        for meteoro in meteoros[:]:

            meteoro.mover()

            # Meteoro bateu na nave
            if meteoro.get_hitbox().colliderect(
                jogador.rect
            ):

                vidas -= 1

                meteoros.remove(
                    meteoro
                )

                if vidas <= 0:

                    jogo_ativo = False

            elif meteoro.saiu_da_tela():

                meteoros.remove(
                    meteoro
                )

                # Perde pontos se deixar escapar
                pontuacao = max(
                    0,
                    pontuacao - 1
                )

        # ====================================================
        # MOVER TIROS
        # ====================================================

        for tiro in tiros[:]:

            tiro.mover()

            if tiro.saiu_da_tela():

                tiros.remove(
                    tiro
                )

                continue

            # =================================================
            # COLISÃO TIRO X METEORO
            # =================================================

            for meteoro in meteoros[:]:

                if tiro.rect.colliderect(
                    meteoro.get_hitbox()
                ):

                    if tiro in tiros:

                        tiros.remove(
                            tiro
                        )

                    if meteoro in meteoros:

                        meteoros.remove(
                            meteoro
                        )

                    # Destruiu meteoro
                    pontuacao += 10

                    break

    # ========================================================
    # FUNDO
    # ========================================================

    tela.fill(PRETO)

    # Gradiente
    for y in range(ALTURA_TELA):

        proporcao = y / ALTURA_TELA

        cor = (
            int(3 + 8 * proporcao),
            int(5 + 10 * proporcao),
            int(18 + 35 * proporcao)
        )

        pygame.draw.line(
            tela,
            cor,
            (0, y),
            (LARGURA_TELA, y)
        )

    # ========================================================
    # CENÁRIO
    # ========================================================

    desenhar_estrelas(tela)

    for planeta in planetas:

        planeta.desenhar(tela)

    for lua in luas:

        lua.desenhar(tela)

    # ========================================================
    # METEOROS
    # ========================================================

    for meteoro in meteoros:

        meteoro.desenhar(tela)

    # ========================================================
    # TIROS
    # ========================================================

    for tiro in tiros:

        tiro.desenhar(tela)

    # ========================================================
    # NAVE
    # ========================================================

    jogador.desenhar(tela)

    # ========================================================
    # HUD FUTURISTA
    # ========================================================

    pygame.draw.rect(
        tela,
        (15, 15, 40),
        (15, 15, 300, 145),
        border_radius=12
    )

    pygame.draw.rect(
        tela,
        ROXO,
        (15, 15, 300, 145),
        2,
        border_radius=12
    )

    texto = fonte_hud.render(
        f"◈ SCORE  {pontuacao}",
        True,
        BRANCO
    )

    tela.blit(
        texto,
        (30, 30)
    )

    texto = fonte_hud.render(
        f"♥ VIDA   {vidas}",
        True,
        ROXO_NEON
    )

    tela.blit(
        texto,
        (30, 65)
    )

    texto = fonte_pequena.render(
        f"LASER: {tiros_disparados}",
        True,
        AZUL_NEON
    )

    tela.blit(
        texto,
        (30, 105)
    )

    texto = fonte_pequena.render(
        "SPACE // FIRE",
        True,
        CINZA_CLARO
    )

    tela.blit(
        texto,
        (30, 128)
    )

    # ========================================================
    # GAME OVER
    # ========================================================

    if not jogo_ativo:

        overlay = pygame.Surface(
            (
                LARGURA_TELA,
                ALTURA_TELA
            ),
            pygame.SRCALPHA
        )

        overlay.fill(
            (0, 0, 20, 220)
        )

        tela.blit(
            overlay,
            (0, 0)
        )

        texto = fonte_game_over.render(
            "SYSTEM FAILURE",
            True,
            ROXO_NEON
        )

        tela.blit(
            texto,
            (
                (LARGURA_TELA - texto.get_width()) // 2,
                ALTURA_TELA // 2 - 110
            )
        )

        texto = fonte_hud.render(
            f"SCORE: {pontuacao}",
            True,
            BRANCO
        )

        tela.blit(
            texto,
            (
                (LARGURA_TELA - texto.get_width()) // 2,
                ALTURA_TELA // 2 - 10
            )
        )

        texto = fonte_hud.render(
            "PRESSIONE R PARA REINICIAR",
            True,
            AZUL_NEON
        )

        tela.blit(
            texto,
            (
                (LARGURA_TELA - texto.get_width()) // 2,
                ALTURA_TELA // 2 + 45
            )
        )

    # ========================================================
    # ATUALIZAR
    # ========================================================

    pygame.display.flip()

    relogio.tick(FPS)


pygame.quit()
sys.exit()
