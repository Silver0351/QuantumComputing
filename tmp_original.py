            # Generate response from AI
            response, metadata = self.ai_expert.generate_response(question)
            
            # Extract validation scores
            validation_scores = metadata["validation_scores"]
            mathematical_score = validation_scores["mathematical_validation"]
            theoretical_score = validation_scores["theoretical_validation"]
            notational_score = validation_scores["notational_validation"]
            overall_score = validation_scores["overall_score"]
            
