package com.working.demo.aspect;

import com.working.demo.annotation.GlobalInterceptor;
import com.working.demo.entity.dto.TokenUserDTO;
import com.working.demo.entity.enums.ResponseCodeEnum;
import com.working.demo.exception.BusinessException;
import com.working.demo.utils.StringTools;
import com.working.demo.utils.UserContext;
import jakarta.servlet.http.HttpServletRequest;
import org.aspectj.lang.ProceedingJoinPoint;
import org.aspectj.lang.annotation.Around;
import org.aspectj.lang.annotation.Aspect;
import org.aspectj.lang.reflect.MethodSignature;
import org.springframework.stereotype.Component;
import org.springframework.web.context.request.RequestContextHolder;
import org.springframework.web.context.request.ServletRequestAttributes;

import java.lang.reflect.Method;

@Aspect
@Component
public class TokenInterceptor {

    @Around("@annotation(com.working.demo.annotation.GlobalInterceptor) || @within(com.working.demo.annotation.GlobalInterceptor)")
    public Object checkToken(ProceedingJoinPoint point) throws Throwable {
        GlobalInterceptor interceptor = getInterceptor(point);
        if (interceptor == null || !interceptor.checkLogin()) {
            return point.proceed();
        }

        String token = getToken();
        Integer userId = Integer.valueOf(TokenUserDTO.parseToken(token));
        if (interceptor.checkAdmin() && !TokenUserDTO.parseTokenPermission(token)) {
            throw new BusinessException("无管理员权限");
        }

        try {
            UserContext.setUserId(userId);
            return point.proceed();
        } finally {
            UserContext.clear();
        }
    }

    private GlobalInterceptor getInterceptor(ProceedingJoinPoint point) {
        Method method = ((MethodSignature) point.getSignature()).getMethod();
        GlobalInterceptor interceptor = method.getAnnotation(GlobalInterceptor.class);
        if (interceptor != null) {
            return interceptor;
        }
        return point.getTarget().getClass().getAnnotation(GlobalInterceptor.class);
    }

    private String getToken() {
        ServletRequestAttributes attributes = (ServletRequestAttributes) RequestContextHolder.getRequestAttributes();
        if (attributes == null) {
            throw new BusinessException(ResponseCodeEnum.CODE_901);
        }

        HttpServletRequest request = attributes.getRequest();
        String token = request.getHeader("Authorization");
        if (StringTools.isEmpty(token)) {
            throw new BusinessException(ResponseCodeEnum.CODE_901);
        }
        if (token.startsWith("Bearer ")) {
            token = token.substring(7);
        }
        return token;
    }
}
