import React from 'react';
import CryptoBackground from '../assets/CryptoBackground.svg';

const OnboardingBackground = ({ children }) => {
  return (
    <div className="w-full min-h-screen relative overflow-hidden">
      {/* Crypto Background SVG */}
      <div 
        className="absolute inset-0 w-full h-full bg-cover bg-center bg-no-repeat"
        style={{
          backgroundImage: `url(${CryptoBackground})`,
          backgroundSize: 'cover',
          backgroundPosition: 'center'
        }}
      />
      
      {/* Content container - centered on screen */}
      <div className="absolute inset-0 flex items-center justify-center p-4">
        {children}
      </div>
    </div>
  );
};

export default OnboardingBackground;
