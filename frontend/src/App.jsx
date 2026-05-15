import './App.css'
import { BrowserRouter, Routes, Route } from "react-router";
import Layout from './layout/Layout';
import Home from './pages/Home/Home';
import Planner from './pages/Planner/Planner';
import About from './pages/About/About';

function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="" element={<Layout />}>
          <Route index element={<Planner />} />
          <Route path="about" element={<About />} />
          <Route path="/:planId" element={<Planner />} />
        </Route>
      </Routes>
    </BrowserRouter>
  )
}

export default App
