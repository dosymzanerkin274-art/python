import { useState, useEffect, useRef } from 'react'
import axios from 'axios'
import { EditorView, keymap, lineNumbers, highlightActiveLine } from '@codemirror/view'
import { EditorState } from '@codemirror/state'
import { python } from '@codemirror/lang-python'
import { oneDark } from '@codemirror/theme-one-dark'
import { defaultKeymap, history, historyKeymap } from '@codemirror/commands'
import { closeBrackets, autocompletion, closeBracketsKeymap, completionKeymap } from '@codemirror/autocomplete'
import { searchKeymap, highlightSelectionMatches } from '@codemirror/search'
import { bracketMatching, foldGutter, indentOnInput, syntaxHighlighting, defaultHighlightStyle } from '@codemirror/language'
import './Compiler.css'

const API_URL = 'http://localhost:8000'

function Compiler() {
  const [code, setCode] = useState(`# Пример: Работа с числами и строками
x = 10
y = 20
print(f"Сумма: {x + y}")
print(f"Произведение: {x * y}")

# Пример: Работа со списками
numbers = [1, 2, 3, 4, 5]
print(f"Список: {numbers}")
print(f"Сумма: {sum(numbers)}")
print(f"Максимум: {max(numbers)}")

# Пример: Работа с математикой
import math
print(f"Квадратный корень из 16: {math.sqrt(16)}")
print(f"Пи: {math.pi}")

# Напишите свой код здесь!`)
  const [output, setOutput] = useState('')
  const [error, setError] = useState('')
  const [loading, setLoading] = useState(false)
  const editorRef = useRef(null)
  const viewRef = useRef(null)

  useEffect(() => {
    if (!editorRef.current) return

    const extensions = [
      lineNumbers(),
      highlightActiveLine(),
      highlightSelectionMatches(),
      history(),
      foldGutter(),
      indentOnInput(),
      bracketMatching(),
      closeBrackets(),
      autocompletion(),
      keymap.of([
        ...closeBracketsKeymap,
        ...defaultKeymap,
        ...searchKeymap,
        ...historyKeymap,
        ...completionKeymap,
      ]),
      syntaxHighlighting(defaultHighlightStyle, { fallback: true }),
      python(),
      oneDark,
      EditorView.updateListener.of((update) => {
        if (update.docChanged) {
          setCode(update.state.doc.toString())
        }
      }),
      EditorView.theme({
        '&': {
          fontSize: '14px',
        },
        '.cm-content': {
          minHeight: '300px',
          padding: '1rem',
        },
        '.cm-editor': {
          height: '100%',
        },
        '.cm-scroller': {
          overflow: 'auto',
        },
      }),
    ]

    const startState = EditorState.create({
      doc: code,
      extensions: extensions,
    })

    const view = new EditorView({
      state: startState,
      parent: editorRef.current,
    })

    viewRef.current = view

    return () => {
      view.destroy()
    }
  }, [])

  useEffect(() => {
    if (viewRef.current && viewRef.current.state.doc.toString() !== code) {
      viewRef.current.dispatch({
        changes: {
          from: 0,
          to: viewRef.current.state.doc.length,
          insert: code,
        },
      })
    }
  }, [code])

  const handleRun = async () => {
    if (!code.trim()) {
      setError('Код не может быть пустым')
      setOutput('')
      return
    }

    setLoading(true)
    setError('')
    setOutput('')

    try {
      const response = await axios.post(`${API_URL}/compiler/run`, {
        code: code
      })
      
      if (response.data.error) {
        setError(response.data.error)
        setOutput('')
      } else {
        setOutput(response.data.output || '')
        setError('')
      }
    } catch (err) {
      setError(err.response?.data?.detail || 'Ошибка выполнения кода')
      setOutput('')
    } finally {
      setLoading(false)
    }
  }

  const handleClear = () => {
    setCode('')
    setOutput('')
    setError('')
  }

  return (
    <div className="compiler-page">
      <h1 className="page-title">Онлайн-компилятор Python</h1>
      <p className="page-description">
        Напишите и выполните Python код прямо в браузере. 
        Некоторые опасные модули и функции заблокированы для безопасности.
      </p>

      <div className="compiler-container">
        <div className="editor-section">
          <div className="editor-header">
            <h2>Редактор кода</h2>
            <div className="editor-actions">
              <button onClick={handleClear} className="btn-clear">
                Очистить
              </button>
              <button 
                onClick={handleRun} 
                className="btn-run"
                disabled={loading}
              >
                {loading ? 'Выполнение...' : '▶ Запустить'}
              </button>
            </div>
          </div>
          <div 
            ref={editorRef}
            className="code-editor"
          ></div>
        </div>

        <div className="output-section">
          <div className="output-header">
            <h2>Результат выполнения</h2>
          </div>
          <div className="output-content">
            {error && (
              <div className="output-error">
                <strong>Ошибка:</strong> {error}
              </div>
            )}
            {output && (
              <div className="output-text">
                <pre>{output}</pre>
              </div>
            )}
            {!error && !output && !loading && (
              <div className="output-placeholder">
                Результат выполнения кода появится здесь
              </div>
            )}
            {loading && (
              <div className="output-loading">
                Выполнение кода...
              </div>
            )}
          </div>
        </div>
      </div>

      <div className="compiler-info">
        <h3>Доступные возможности</h3>
        <div className="info-grid">
          <div>
            <h4>✅ Доступные модули:</h4>
            <ul>
              <li><code>math</code> - математические функции</li>
              <li><code>random</code> - генерация случайных чисел</li>
              <li><code>json</code> - работа с JSON</li>
              <li><code>datetime</code> - работа с датами и временем</li>
              <li><code>collections</code> - дополнительные коллекции</li>
            </ul>
          </div>
          <div>
            <h4>✅ Доступные функции:</h4>
            <ul>
              <li>Все базовые типы (int, float, str, list, dict, tuple, set)</li>
              <li>Функции: len, max, min, sum, sorted, range, enumerate, zip, map, filter</li>
              <li>Математические: abs, round, pow, bin, oct, hex</li>
              <li>Строковые операции и форматирование</li>
              <li>Классы и объекты</li>
            </ul>
          </div>
          <div>
            <h4>❌ Заблокировано:</h4>
            <ul>
              <li>os, subprocess, socket, sys, pathlib</li>
              <li>eval, exec, open, input</li>
              <li>Другие опасные модули</li>
            </ul>
          </div>
        </div>
      </div>
    </div>
  )
}

export default Compiler
