import { BrowserRouter as Router, Routes, Route } from 'react-router-dom'
import Layout from './components/Layout'
import Home from './pages/Home'
import Lectures from './pages/Lectures'
import LectureDetail from './pages/LectureDetail'
import Tests from './pages/Tests'
import TestDetail from './pages/TestDetail'
import Videos from './pages/Videos'
import Compiler from './pages/Compiler'

function App() {
  return (
    <Router
      future={{
        v7_startTransition: true,
        v7_relativeSplatPath: true,
      }}
    >
      <Layout>
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/lectures" element={<Lectures />} />
          <Route path="/lectures/:id" element={<LectureDetail />} />
          <Route path="/tests" element={<Tests />} />
          <Route path="/tests/:id" element={<TestDetail />} />
          <Route path="/videos" element={<Videos />} />
          <Route path="/compiler" element={<Compiler />} />
        </Routes>
      </Layout>
    </Router>
  )
}

export default App

