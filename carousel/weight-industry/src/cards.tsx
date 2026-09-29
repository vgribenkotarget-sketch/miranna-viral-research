import { ArtCalendar, ArtCompare, ArtFinal, ArtFine, ArtForecast, ArtHundred, ArtRising, ArtRisk, ArtTape, ArtYoyo } from "./art";
import { CardData, Hl } from "./Card";
import { C, sans, serif } from "./theme";

export const CARDS: CardData[] = [
  {
    theme: "wine",
    Art: ArtRising,
    pre: "$",
    big: "388",
    unit: "млрд",
    bigSize: 320,
    body: (
      <>
        Столько зарабатывает индустрия похудения <Hl>в год</Hl>
      </>
    ),
    source: "The Business Research Company, 2026",
  },
  {
    theme: "blush",
    Art: ArtForecast,
    pre: "$",
    big: "556",
    unit: "млрд",
    bigSize: 280,
    body: (
      <>
        К 2030 году мировой рынок товаров и услуг для похудения дойдёт до этой суммы. Растёт <Hl>почти на 10% в год</Hl>
      </>
    ),
    source: "The Business Research Company, 2026",
  },
  {
    theme: "pink",
    Art: ArtTape,
    big: "69–84%",
    bigSize: 215,
    body: (
      <>
        женщин недовольны своим телом и <Hl>хотят весить меньше</Hl>
      </>
    ),
    source: "National Eating Disorders Association, 2025",
  },
  {
    theme: "cream",
    Art: ArtCalendar,
    big: "39%",
    bigSize: 300,
    body: (
      <>
        девочек <Hl>к 14 годам</Hl> уже сидели на диете за последний год.
      </>
    ),
    source: "British Journal of Psychiatry, ~6 000 детей",
  },
  {
    theme: "wine",
    Art: ArtCompare,
    big: "62%",
    bigSize: 280,
    body: (
      <>
        девочек-подростков пытаются похудеть, 59% активно сидят на диете. <Hl>Среди мальчиков — вдвое меньше</Hl>
      </>
    ),
    source: "National Eating Disorders Association, 2025",
  },
  {
    theme: "blush",
    Art: ArtFine,
    pre: "$",
    big: "1,5",
    unit: "млн штрафа",
    bigSize: 230,
    body: (
      <>
        Ещё недавно существовали программы для похудения для детей. Приложение Kurbo от Weight Watchers принимало{" "}
        <Hl>детей с 8 лет</Hl> — пока в 2022 году регулятор США не оштрафовал компанию и не обязал удалить все собранные данные детей
      </>
    ),
    source: "FTC, 2022",
  },
  {
    theme: "wine",
    Art: ArtRisk,
    pre: "в",
    big: "18",
    unit: "раз выше",
    bigSize: 290,
    body: (
      <>
        риск расстройства пищевого поведения у девочек, практикующих <Hl>жёсткие ограничения в еде</Hl>, чем у тех, кто не сидит на диете
      </>
    ),
    source: "NEDA / когортное исследование, 2025",
  },
  {
    theme: "pink",
    Art: ArtHundred,
    big: "91%",
    bigSize: 300,
    body: (
      <>
        женщин <Hl>хотя бы раз</Hl> пытались контролировать вес с помощью диеты
      </>
    ),
    source: "Eating Disorder Statistics, 2026",
  },
  {
    theme: "cream",
    Art: ArtYoyo,
    big: "80%",
    unit: "возвращают вес",
    bigSize: 260,
    body: (
      <>
        Более 80% людей, севших на низкокалорийные диеты, возвращают всё сброшенное за 5 лет.{" "}
        <Hl>Чем чаще диета не срабатывает — тем больше человек платит снова</Hl>
      </>
    ),
    source: "Root & Branch Nutrition",
  },
  {
    theme: "wine",
    Art: ArtFinal,
    big: "",
    bigSize: 0,
    source: "",
    body: (
      <div style={{ fontFamily: sans, color: C.cream }}>
        <div style={{ fontFamily: serif, fontStyle: "italic", fontWeight: 700, fontSize: 86, lineHeight: 1.05, color: C.berryLight }}>
          Забота о теле — это прекрасно.
        </div>
        <div style={{ fontWeight: 600, fontSize: 42, lineHeight: 1.28, marginTop: 28, textWrap: "pretty" }}>
          Но мы против того, чтобы женщин с детства приучали чувствовать себя недостаточно хорошими — и продавали им это как «здоровье».
        </div>
        <div
          style={{
            marginTop: 40,
            background: C.cream,
            color: C.wine,
            borderRadius: 28,
            padding: "30px 34px",
            display: "flex",
            gap: 28,
            alignItems: "center",
          }}
        >
          <div
            style={{
              flexShrink: 0,
              width: 120,
              borderRadius: 18,
              overflow: "hidden",
              textAlign: "center",
              background: C.white,
              boxShadow: "0 6px 16px rgba(42,6,22,0.18)",
            }}
          >
            <div style={{ background: C.berry, color: C.white, fontWeight: 800, fontSize: 22, padding: "6px 0", letterSpacing: "0.1em" }}>
              ОКТ
            </div>
            <div style={{ fontWeight: 900, fontSize: 64, lineHeight: 1.15 }}>8</div>
          </div>
          <div style={{ fontWeight: 700, fontSize: 36, lineHeight: 1.25, textWrap: "pretty" }}>
            8 октября проводим онлайн-встречу с врачом-эндокринологом о снижении веса здоровым способом.
          </div>
        </div>
      </div>
    ),
  },
];
