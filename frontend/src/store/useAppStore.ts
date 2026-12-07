import { create } from 'zustand'

import type { ThemeMode } from '../types'

interface AppStore {
  theme: ThemeMode
  mobileMenuOpen: boolean
  toggleTheme: () => void
  setMobileMenuOpen: (open: boolean) => void
}

export const useAppStore = create<AppStore>((set) => ({
  theme: 'dark',
  mobileMenuOpen: false,
  toggleTheme: () => set((state) => ({ theme: state.theme === 'dark' ? 'light' : 'dark' })),
  setMobileMenuOpen: (open) => set({ mobileMenuOpen: open }),
}))
