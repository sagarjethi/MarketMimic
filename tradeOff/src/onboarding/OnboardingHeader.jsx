import React from 'react';
import MarketMimicLogo from '../assets/MarketMimicAlt.svg';

const OnboardingHeader = () => {
  return (
    <div className="self-stretch inline-flex flex-col justify-start items-center gap-6">
      {/* MarketMimic Logo */}
      <div className="w-20 h-20 relative overflow-hidden">
        <img 
          src={MarketMimicLogo} 
          alt="MarketMimic Logo" 
          className="w-full h-full object-contain"
        />
      </div>
      
      {/* Title and Subtitle */}
      <div className="self-stretch flex flex-col justify-start items-center gap-1">
        <div className="text-center justify-start text-900 text-5xl font-bold font-['Lato']">
          MarketMimic
        </div>
        <div className="self-stretch text-center justify-start text-800 text-3xl font-light font-['Lato']">
          Crypto Trading Simulator
        </div>
      </div>
    </div>
  );
};

export default OnboardingHeader;
