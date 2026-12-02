export const PACKAGES = {
  STARTER: { name: "Starter", price: 250000, displayPrice: "R2,500" },
  PRO: { name: "Pro", price: 750000, displayPrice: "R7,500" },
  ENTERPRISE: { name: "Enterprise", price: 2500000, displayPrice: "R25,000" },
} as const

export type PackageKey = keyof typeof PACKAGES