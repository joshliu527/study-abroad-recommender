import { createContext, useContext, useState, useCallback } from 'react'

const CompareContext = createContext()
const MAX_COMPARE = 5

export function CompareProvider({ children }) {
  const [compareList, setCompareList] = useState(() => {
    try {
      const saved = sessionStorage.getItem('compareList')
      return saved ? JSON.parse(saved) : []
    } catch {
      return []
    }
  })

  const sync = (list) => {
    setCompareList(list)
    sessionStorage.setItem('compareList', JSON.stringify(list))
  }

  const addToCompare = useCallback((program) => {
    setCompareList((prev) => {
      if (prev.length >= MAX_COMPARE) return prev
      if (prev.find((p) => p.program_id === program.program_id)) return prev
      const next = [...prev, program]
      sessionStorage.setItem('compareList', JSON.stringify(next))
      return next
    })
  }, [])

  const removeFromCompare = useCallback((programId) => {
    setCompareList((prev) => {
      const next = prev.filter((p) => p.program_id !== programId)
      sessionStorage.setItem('compareList', JSON.stringify(next))
      return next
    })
  }, [])

  const isInCompare = useCallback(
    (programId) => compareList.some((p) => p.program_id === programId),
    [compareList]
  )

  const clearCompare = useCallback(() => {
    sync([])
  }, [])

  return (
    <CompareContext.Provider
      value={{ compareList, addToCompare, removeFromCompare, isInCompare, clearCompare }}
    >
      {children}
    </CompareContext.Provider>
  )
}

export function useCompare() {
  return useContext(CompareContext)
}
