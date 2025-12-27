import torch
import sys

def test_cuda():
    print("=== CUDA Test Results ===")
    print(f"PyTorch version: {torch.__version__}")
    print(f"CUDA available: {torch.cuda.is_available()}")
    
    if torch.cuda.is_available():
        print(f"CUDA version: {torch.version.cuda}")
        print(f"Number of GPUs: {torch.cuda.device_count()}")
        print(f"Current GPU: {torch.cuda.current_device()}")
        print(f"GPU Name: {torch.cuda.get_device_name(0)}")
        print(f"GPU Memory: {torch.cuda.get_device_properties(0).total_memory / 1024**3:.1f} GB")
        
        # Test tensor operations on GPU
        print("\n=== Testing GPU Operations ===")
        x = torch.randn(1000, 1000).cuda()
        y = torch.randn(1000, 1000).cuda()
        z = torch.mm(x, y)
        print(f"Matrix multiplication on GPU: {z.shape}")
        print("✅ GPU operations working correctly!")
        
        return True
    else:
        print("❌ CUDA is not available!")
        return False

def test_model_loading():
    print("\n=== Testing Model Loading ===")
    try:
        from ultralytics import YOLO
        
        # Test loading the model
        model_path = "runs/detect/fire_smoke_detection2/weights/best.pt"
        print(f"Loading model from: {model_path}")
        
        model = YOLO(model_path)
        print("✅ Model loaded successfully!")
        
        # Test model on GPU
        if torch.cuda.is_available():
            model.to('cuda')
            print("✅ Model moved to GPU successfully!")
        else:
            print("⚠️ Model running on CPU")
            
        return True
    except Exception as e:
        print(f"❌ Error loading model: {str(e)}")
        return False

if __name__ == "__main__":
    cuda_ok = test_cuda()
    model_ok = test_model_loading()
    
    if cuda_ok and model_ok:
        print("\n🎉 Everything is working correctly! You can now run your Streamlit app with CUDA acceleration.")
    else:
        print("\n⚠️ Some issues detected. Please check the errors above.") 