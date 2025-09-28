import React from 'react';
import { createRoot } from 'react-dom/client';
import { BrowserRouter, Routes, Route, Link } from 'react-router-dom';
import './styles.css';
import Landing from './components/Landing';
import Affiliate from './components/Affiliate';
import Checkout from './components/Checkout';
import Privacy from './components/Privacy';
import Terms from './components/Terms';
import About from './components/About';
import Contact from './components/Contact';
import Signup from './components/Signup';
import Login from './components/Login';

function App() {
  return (
    <BrowserRouter>
      <div id="app-root">
        <h2>Trade Journal (React) - Demo</h2>
        <nav>
          <Link to='/'>Home</Link> | <Link to='/affiliate'>Affiliate</Link> | <Link to='/checkout'>Checkout</Link>
        </nav>
        <nav> | <Link to='/privacy'>Privacy</Link> | <Link to='/terms'>Terms</Link> | <Link to='/about'>About</Link> | <Link to='/contact'>Contact</Link> | <Link to='/signup'>Signup</Link> | <Link to='/login'>Login</Link></nav>
        <Routes>
          <Route path='/' element={<Landing/>} />
          <Route path='/privacy' element={<Privacy/>} />
          <Route path='/terms' element={<Terms/>} />
          <Route path='/about' element={<About/>} />
          <Route path='/contact' element={<Contact/>} />
          <Route path='/signup' element={<Signup/>} />
          <Route path='/login' element={<Login/>} />
          <Route path='/affiliate' element={<Affiliate/>} />
          <Route path='/checkout' element={<Checkout/>} />
        </Routes>
      </div>
    </BrowserRouter>
  )
}

const root = createRoot(document.getElementById('root'));
root.render(<App />);
