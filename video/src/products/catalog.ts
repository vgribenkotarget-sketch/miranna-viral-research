// One entry per product: where the sticker sits on the page, where it lands
// inside the cart, and the price badge shown while it is still "for sale".
// Prices are roubles; the ₽ sign is drawn as SVG because the vendored font
// subsets do not carry U+20BD.
//
// PHOTO SLOT: drop a cut-out PNG into public/products/ and set `photo` to its
// filename. The sticker renders the photo instead of the vector art, with no
// other change needed.

export type Product = {
  readonly id: string;
  readonly art: string;
  readonly photo?: string;
  readonly label: string;
  readonly price: string;
  // resting position on the page (center point, px)
  readonly x: number;
  readonly y: number;
  readonly w: number;
  readonly h: number;
  readonly rot: number;
  // landing position inside the basket
  readonly cartX: number;
  readonly cartY: number;
  readonly cartScale: number;
  readonly cartRot: number;
};

export const PRODUCTS: readonly Product[] = [
  {
    id: "fatBurner",
    art: "fatBurner",
    label: "ЖИРОСЖИГАТЕЛЬ",
    price: "4 490",
    x: 190,
    y: 500,
    w: 230,
    h: 288,
    rot: -7,
    cartX: 390,
    cartY: 1130,
    cartScale: 0.78,
    cartRot: -16,
  },
  {
    id: "metabolism",
    art: "metabolism",
    label: "МЕТАБОЛИЗМ",
    price: "3 290",
    x: 890,
    y: 490,
    w: 190,
    h: 330,
    rot: 6,
    cartX: 560,
    cartY: 1075,
    cartScale: 0.74,
    cartRot: 10,
  },
  {
    id: "rope",
    art: "rope",
    label: "СКАКАЛКА",
    price: "1 590",
    x: 205,
    y: 900,
    w: 250,
    h: 196,
    rot: 8,
    cartX: 430,
    cartY: 930,
    cartScale: 0.8,
    cartRot: -10,
  },
  {
    id: "lamp",
    art: "lamp",
    label: "ИК-ЛАМПА",
    price: "21 900",
    x: 905,
    y: 1000,
    w: 180,
    h: 350,
    rot: -4,
    cartX: 660,
    cartY: 1000,
    cartScale: 0.62,
    cartRot: 68,
  },
  {
    id: "bars",
    art: "bars",
    label: "ПП-БАТОНЧИКИ",
    price: "2 890",
    x: 270,
    y: 1490,
    w: 300,
    h: 216,
    rot: -5,
    cartX: 560,
    cartY: 1215,
    cartScale: 0.8,
    cartRot: 14,
  },
  {
    id: "tea",
    art: "tea",
    label: "ДЕТОКС-ЧАЙ",
    price: "2 390",
    x: 850,
    y: 1470,
    w: 220,
    h: 264,
    rot: 7,
    cartX: 720,
    cartY: 1140,
    cartScale: 0.7,
    cartRot: -12,
  },
];

// Cart geometry, shared by the basket art and the landing maths.
export const CART = {
  cx: 540,
  cy: 1010,
  w: 680,
  h: 610,
} as const;
