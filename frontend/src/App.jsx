import './App.css'
import { BrowserRouter, Routes, Route } from "react-router";
import Layout from './layout/Layout';
import Home from './pages/Home/Home';
import Planner from './pages/Planner/Planner';

function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="" element={<Layout />}>
          <Route index element={<Home />} />
          <Route path="planner" element={<Planner />} />
        </Route>
      </Routes>
    </BrowserRouter>
  )
}

export default App
